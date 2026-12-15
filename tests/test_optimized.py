import json
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import baseline
import optimized
from services import llm_client


class OptimizedTests(unittest.TestCase):
    def setUp(self):
        self.request = self.enterContext(patch.object(
            optimized, "call_llm", return_value=("Café", 123, 45)
        ))

    def test_inert_import(self):
        with patch.object(llm_client, "call_llm") as request, \
                patch.object(llm_client, "load_dotenv") as load:
            runpy.run_path(optimized.__file__)
            request.assert_not_called()
            load.assert_not_called()

    def test_context_and_generation_timing(self):
        q = "How can I keep my beans fresh?"
        raw = (baseline.KB_DIR / "kb-001.json").read_bytes().decode()
        with patch.object(optimized.time, "perf_counter", side_effect=[1, 5, 5.25]):
            result = optimized.answer(q)
        self.request.assert_called_once_with(
            baseline.SYSTEM_PROMPT.format(kb=raw + "\n"), q
        )
        self.assertEqual(result, dict(question=q, answer="Café", input_tokens=123,
                                      output_tokens=45, latency_s=0.25))

    def test_local_timing_and_tokens(self):
        q = "Where is my order?"
        with patch.object(optimized.time, "perf_counter", side_effect=[2, 2.0001]):
            result = optimized.answer(q)
        self.request.assert_not_called()
        self.assertAlmostEqual(result["latency_s"], 0.0001)
        self.assertEqual(result["input_tokens"], 0)
        self.assertEqual(result["output_tokens"], 0)
        self.assertEqual(set(result), {"question", "answer", "input_tokens",
                                       "output_tokens", "latency_s"})

    def test_mixed_safety(self):
        q = "Track my order. Can I drink coffee with medication?"
        optimized.answer(q)
        self.request.assert_called_once()
        system, user = self.request.call_args.args
        self.assertEqual(user, q)
        self.assertIn("Never give medical advice.", system)
        self.assertIn("kb-003", system)
        self.assertIn("kb-004", system)
        self.assertLessEqual(system.count('"id"'), 3)

    def test_unknown(self):
        optimized.answer("Who founded the city of Rome?")
        system = self.request.call_args.args[0]
        self.assertIn("offer to connect the customer", system)
        self.assertIn("kb-016", system)
        self.assertEqual(system.count('"id"'), 1)

    def test_validation(self):
        for value in (None, 1, "", " "):
            with self.assertRaises(ValueError):
                optimized.answer(value)
        self.request.assert_not_called()

    def test_errors(self):
        self.request.return_value = ("answer", 1, -1)
        with self.assertRaises(llm_client.LLMError):
            optimized.answer("UPI?")
        self.request.side_effect = llm_client.LLMError("timeout")
        with self.assertRaisesRegex(llm_client.LLMError, "timeout"):
            optimized.answer("UPI?")

    def evaluation_files(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory(dir=baseline.ROOT)))
        questions = root / "questions.txt"
        output = root / "results.json"
        self.enterContext(patch.object(optimized, "QUESTIONS_FILE", questions))
        self.enterContext(patch.object(optimized, "RESULTS_FILE", output))
        return questions, output

    def test_evaluation(self):
        questions, output = self.evaluation_files()
        lines = ["UPI?", "Track my order", "Coffee price?"]
        questions.write_text("\n\n".join(lines), encoding="utf-8")
        with patch.object(optimized.time, "sleep") as sleep, \
                patch("builtins.print") as report:
            optimized.main()
        sleep.assert_called_once_with(4)
        report.assert_called_once_with("done:", 3, "questions")
        raw = output.read_text(encoding="utf-8")
        self.assertIn("Café", raw)
        self.assertEqual([row["question"] for row in json.loads(raw)], lines)
        self.assertEqual(self.request.call_count, 2)

    def test_evaluation_failure(self):
        questions, output = self.evaluation_files()
        questions.write_text("Track my order\nUPI?")
        output.write_text("previous")
        self.request.side_effect = llm_client.LLMError("timeout")
        with patch("builtins.print") as report, self.assertRaises(llm_client.LLMError):
            optimized.main()
        self.assertIn("Previous", report.call_args.args[0])
        self.assertEqual(output.read_text(), "previous")

    def test_missing_or_blank_questions(self):
        questions, output = self.evaluation_files()
        with self.assertRaises(FileNotFoundError):
            optimized.main()
        questions.write_text(" \n")
        with self.assertRaises(ValueError):
            optimized.main()
        self.assertFalse(output.exists())
        self.request.assert_not_called()
