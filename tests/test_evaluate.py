"""Offline fixtures live only in temporary directories."""

import csv
import importlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import evaluate as ev


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "eval"
        self.folder.mkdir()
        self.csv = self.folder / "manual_scores.csv"
        self.report = self.folder / "report.md"
        questions = [f"Coffee sample {i}?" for i in range(14)] + ["Where is my order?"]
        (self.folder / "questions.txt").write_text("\n".join(questions), encoding="utf-8")
        criteria = [f"| Q{i:02} | {q} | Test | Criterion {i} | test |"
                    for i, q in enumerate(questions, 1)]
        (self.folder / "expected.md").write_text("\n".join(criteria), encoding="utf-8")
        self.base = [dict(question=q, answer="Sample", input_tokens=100,
                          output_tokens=10, latency_s=2) for q in questions]
        self.mine = [dict(r, input_tokens=50, output_tokens=15, latency_s=3)
                     for r in self.base]
        self.mine[-1].update(answer=ev.order_reply(questions[-1]), input_tokens=0,
                             output_tokens=0, latency_s=0.01)
        self.save(self.base, "baseline")
        self.save(self.mine)

    def save(self, rows, version="optimized"):
        (self.root / f"results_{version}.json").write_text(
            json.dumps(rows), encoding="utf-8")

    def score_rows(self):
        with self.csv.open(encoding="utf-8-sig", newline="") as source:
            return list(csv.reader(source))

    def write_scores(self, rows):
        with self.csv.open("w", encoding="utf-8", newline="") as out:
            csv.writer(out).writerows(rows)

    def test_import(self):
        with patch.object(Path, "open", side_effect=AssertionError):
            importlib.reload(ev)

    def test_metrics(self):
        result = ev.evaluate(self.root)
        m = result["optimized"]
        self.assertEqual(m["input_tokens"], 700)
        self.assertEqual(m["billable_output_tokens"], 210)
        self.assertEqual(m["avg_input_tokens"], 700 / 15)
        self.assertEqual(m["avg_billable_output_tokens"], 14)
        self.assertEqual(m["avg_latency_s"], 42.01 / 15)
        self.assertEqual(m["avg_api_latency_s"], 3)
        self.assertEqual(m["deterministic_responses"], 1)
        self.assertEqual(m["llm_requests"], 14)
        self.assertAlmostEqual(m["estimated_cost_inr"], 490 * 92.2 / 1e6)
        self.assertAlmostEqual(m["estimated_cost_per_1000_inr"],
                               ((700 / 15 * .25 + 14 * 1.5) / 1e6) * 1000 * 92.2)
        c = result["comparison"]
        self.assertAlmostEqual(c["input_reduction_pct"], 800 / 15)
        self.assertEqual(c["output_change_pct"], 40)
        self.assertAlmostEqual(c["cost_reduction_pct"], 110 / 6)
        self.assertAlmostEqual(c["latency_change_pct"], 12.01 / 30 * 100)
        self.assertEqual(c["avoided_llm_calls"], 1)
        self.assertAlmostEqual(c["llm_request_reduction_pct"], 100 / 15)

    def test_missing_and_malformed(self):
        path = self.root / "results_baseline.json"
        path.unlink()
        with self.assertRaises(FileNotFoundError):
            ev.evaluate(self.root)
        path.write_text("[", encoding="utf-8")
        with self.assertRaises(ValueError):
            ev.evaluate(self.root)
        self.assertFalse(self.csv.exists())

    def test_structure(self):
        for rows in ([], self.mine[:-1], self.mine[::-1], self.mine + self.mine,
                     [{}] + self.mine[1:], [None] * 15):
            self.save(rows)
            with self.assertRaises(ValueError):
                ev.evaluate(self.root)

    def test_values(self):
        for key, invalid in {
            "input_tokens": [0, -1, True, 1.5, "2"],
            "output_tokens": [-1, False, 2.0, None],
            "latency_s": [-1, True, float("inf"), float("nan"), "3"],
            "answer": [" ", None, "ERROR: failed", "Gemini rate limit or quota exceeded.",
                       "Missing usage metadata for billable output.", "LLMError: failed"],
            "error": ["failed"],
        }.items():
            for value in invalid:
                with self.subTest(key=key, value=value):
                    self.save([dict(self.mine[0], **{key: value})] + self.mine[1:])
                    with self.assertRaises(ValueError):
                        ev.evaluate(self.root)
        self.assertFalse(self.csv.exists())

    def test_routing(self):
        for change in (dict(answer="Incorrect"), dict(input_tokens=1), dict(output_tokens=1)):
            self.save(self.mine[:-1] + [dict(self.mine[-1], **change)])
            with self.assertRaises(ValueError):
                ev.evaluate(self.root)
        self.save(self.mine)
        self.base[-1] = self.mine[-1]
        self.save(self.base, "baseline")
        with self.assertRaises(ValueError):
            ev.evaluate(self.root)

    def test_manual_review(self):
        ev.evaluate(self.root)
        rows = self.score_rows()
        self.assertEqual(rows[0], ev.HEADER)
        self.assertTrue(all(r[5:] == [""] * 4 for r in rows[1:]))
        for row in rows[1:]:
            row[5:7] = ["0", "1"]
        rows[-1][6:] = ["", "Review, later", ""]
        self.write_scores(rows)
        before = self.csv.read_bytes()
        result = ev.evaluate(self.root)
        self.assertEqual(before, self.csv.read_bytes())
        self.assertIsNone(result["baseline"]["good_answers"])
        self.assertEqual(self.report.read_text(encoding="utf-8").count("Pending"), 2)
        rows[-1][6] = "1"
        self.write_scores(rows)
        ev.evaluate(self.root)
        final = json.loads((self.folder / "summary.json").read_bytes())
        self.assertEqual(final["baseline"]["good_answers"], 0)
        self.assertEqual(final["optimized"]["good_answers"], 15)
        text = self.report.read_text(encoding="utf-8")
        self.assertNotIn("Pending", text)
        self.assertRegex(text, r"Baseline \| .+ \| 0\n")
        self.assertRegex(text, r"Mine \| .+ \| 15\n")

    def test_invalid_or_stale_scores(self):
        ev.evaluate(self.root)
        rows = self.score_rows()
        for bad in ("2", "1.0", "yes", " "):
            rows[1][5] = bad
            self.write_scores(rows)
            with self.assertRaises(ValueError):
                ev.evaluate(self.root)
        rows[1][5] = "1"
        rows[1][4] = "Old answer"
        self.write_scores(rows)
        before = self.csv.read_bytes()
        with self.assertRaises(ValueError):
            ev.evaluate(self.root)
        self.assertEqual(before, self.csv.read_bytes())

    def test_changed_run_and_archive(self):
        ev.evaluate(self.root)
        before = self.report.read_bytes()
        self.mine[0]["answer"] = "New answer"
        self.save(self.mine)
        with self.assertRaises(ValueError):
            ev.evaluate(self.root)
        ev.prepare(self.root)
        archived = next((self.folder / "archive").iterdir())
        self.assertEqual((archived / "report.md").read_bytes(), before)
        self.assertEqual(len(list(archived.iterdir())), 5)
        with self.assertRaises(FileNotFoundError):
            ev.evaluate(self.root)
