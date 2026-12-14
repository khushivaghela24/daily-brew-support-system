"""Offline checks for the full-knowledge-base assistant."""

import json
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from services import llm_client

with patch.object(llm_client, "generate"):
    import baseline


class BaselineTests(unittest.TestCase):
    def setUp(self):
        self.request = self.enterContext(patch.object(baseline, "call_llm"))
        self.request.return_value = ("Café", 1234, 17)
        self.folder = Path(self.enterContext(TemporaryDirectory(dir=baseline.ROOT)))
        self.questions = self.folder / "input.txt"
        self.output = self.folder / "output.json"
        self.enterContext(patch.object(baseline, "QUESTIONS_FILE", self.questions))
        self.enterContext(patch.object(baseline, "RESULTS_FILE", self.output))
        self.sleep = self.enterContext(patch.object(baseline.time, "sleep"))

    def test_import_is_inert(self):
        with patch.object(llm_client, "call_llm") as request:
            runpy.run_path(str(baseline.ROOT / "baseline.py"))
            request.assert_not_called()

    def test_full_prompt_and_separate_question(self):
        paths = sorted((baseline.ROOT / "kb").glob("*.json"))
        self.assertEqual(len(paths), 16)
        kb = "".join(p.read_bytes().decode("utf-8") + "\n" for p in paths)
        self.assertEqual(baseline.load_kb(), kb)
        expected = """You are Brew Buddy, the friendly assistant for Daily Brew
coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
""" + kb + "\n"
        question = "Mera order kahaan hai?"
        baseline.answer(question)
        self.request.assert_called_once_with(expected, question)

    def test_reload_in_filename_order(self):
        self.enterContext(patch.object(baseline, "KB_DIR", self.folder))
        last = self.folder / "z.json"
        last.write_text('{"id":2}', encoding="utf-8")
        (self.folder / "a.json").write_text('{"id":1}', encoding="utf-8")
        for number in (2, 3):
            last.write_text(json.dumps({"id": number}), encoding="utf-8")
            baseline.answer("Storage?")
            kb = '{"id":1}\n{"id": ' + str(number) + '}\n'
            self.assertEqual(self.request.call_args.args[0],
                             baseline.SYSTEM_PROMPT.format(kb=kb))
        self.assertEqual(self.request.call_count, 2)

    def test_result_and_timing_scope(self):
        with patch.object(baseline, "load_kb") as load, patch.object(
            baseline.time, "perf_counter", side_effect=[10, 11.236]
        ) as timer:
            load.side_effect = lambda: self.assertFalse(timer.called) or "KB"
            result = baseline.answer("Coffee?")
        self.assertEqual(result, {
            "question": "Coffee?", "answer": "Café", "input_tokens": 1234,
            "output_tokens": 17, "latency_s": 1.24,
        })

    def test_invalid_questions(self):
        for value in ("", " \n", None, 42, []):
            with self.assertRaisesRegex(ValueError, "Question"):
                baseline.answer(value)
        self.request.assert_not_called()

    def test_unavailable_kb(self):
        with patch.object(baseline, "KB_DIR", self.folder / "missing"):
            with self.assertRaisesRegex(FileNotFoundError, "directory"):
                baseline.answer("Coffee?")
        with patch.object(baseline, "KB_DIR", self.folder):
            with self.assertRaisesRegex(ValueError, "No knowledge"):
                baseline.answer("Coffee?")
            (self.folder / "empty.json").touch()
            with self.assertRaisesRegex(ValueError, "Empty"):
                baseline.answer("Coffee?")
            with patch.object(Path, "open", side_effect=PermissionError):
                with self.assertRaises(PermissionError):
                    baseline.answer("Coffee?")
        self.request.assert_not_called()

    def test_service_errors_propagate(self):
        for reason in ("authentication", "quota", "timeout", "missing usage"):
            self.request.side_effect = baseline.LLMError(reason)
            with self.assertRaisesRegex(baseline.LLMError, reason):
                baseline.answer("Coffee?")

    def test_invalid_token_counts(self):
        for counts in [(None, 3), (10, -1), (True, 2)]:
            self.request.return_value = ("Coffee", *counts)
            with self.assertRaisesRegex(baseline.LLMError, "token"):
                baseline.answer("Coffee?")

    def test_evaluation(self):
        self.questions.write_text("  One? \n\n दो? \n", encoding="utf-8")
        with patch("builtins.print") as report:
            baseline.main()
        report.assert_called_once_with("done:", 2, "questions")
        self.sleep.assert_called_once_with(4)
        self.assertEqual([c.args[1] for c in self.request.call_args_list],
                         ["One?", "दो?"])
        raw = self.output.read_text(encoding="utf-8")
        self.assertIn("Café", raw)
        rows = json.loads(raw)
        self.assertEqual([row["question"] for row in rows], ["One?", "दो?"])
        self.assertEqual(rows[1]["output_tokens"], 17)

    def test_missing_or_blank_evaluation(self):
        with self.assertRaisesRegex(FileNotFoundError, "Missing evaluation"):
            baseline.main()
        self.questions.write_text(" \n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "No evaluation"):
            baseline.main()
        self.request.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_failed_evaluation_stops_before_writing(self):
        self.questions.write_text("A\nB\nC", encoding="utf-8")
        self.request.side_effect = [("OK", 10, 1), baseline.LLMError("quota")]
        with self.assertRaisesRegex(baseline.LLMError, "quota"):
            baseline.main()
        self.assertEqual(self.request.call_count, 2)
        self.assertFalse(self.output.exists())
