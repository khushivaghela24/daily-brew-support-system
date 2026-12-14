"""Offline tests using the installed SDK's response models."""

import importlib
import os
import unittest
from unittest.mock import patch

import httpx2
from google.genai import errors, types

from services import llm_client as llm


class ClientTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, {"GEMINI_API_KEY": "dummy"}, clear=True))
        self.enterContext(patch.object(llm, "load_dotenv"))
        self.client = self.enterContext(patch.object(llm.genai, "Client"))
        self.request = self.client.return_value.__enter__.return_value.models.generate_content
        self.response = types.GenerateContentResponse(
            candidates=[types.Candidate(
                finish_reason="STOP",
                content=types.Content(parts=[types.Part(text="Seven days.")]),
            )],
            usage_metadata=types.GenerateContentResponseUsageMetadata(
                prompt_token_count=20, candidates_token_count=3,
                cached_content_token_count=5, thoughts_token_count=4,
                total_token_count=27,
            ),
        )
        self.request.return_value = self.response

    def test_success(self):
        with patch.object(llm, "perf_counter", side_effect=[1, 1.5]):
            result = llm.generate("rules", "question")
        self.assertEqual(result, llm.Result("Seven days.", 20, 3, 4, 5, 7, 0.5))
        self.request.assert_called_once()
        args = self.request.call_args.kwargs
        self.assertEqual(args["model"], "gemini-3.1-flash-lite")
        self.assertEqual(args["config"].system_instruction, "rules")
        self.assertEqual(args["contents"], "question")
        options = self.client.call_args.kwargs["http_options"]
        self.assertEqual(options.retry_options.attempts, 1)

    def test_wrapper_and_model_override(self):
        os.environ["GEMINI_MODEL"] = "alternate"
        self.assertEqual(llm.call_llm("s", "q"), ("Seven days.", 20, 7))
        self.assertEqual(self.request.call_args.kwargs["model"], "alternate")

    def test_optional_counts(self):
        usage = self.response.usage_metadata
        usage.thoughts_token_count = usage.cached_content_token_count = None
        result = llm.generate("s", "q")
        self.assertIsNone(result.thinking_tokens)
        self.assertIsNone(result.cached_tokens)
        self.assertEqual(result.billable_tokens, 7)
        usage.total_token_count = None
        with self.assertRaisesRegex(llm.LLMError, "billable"):
            llm.generate("s", "q")

    def test_missing_key(self):
        del os.environ["GEMINI_API_KEY"]
        with self.assertRaisesRegex(llm.LLMError, "GEMINI_API_KEY"):
            llm.generate("s", "q")
        self.client.assert_not_called()

    def test_invalid_inputs(self):
        for args in [("", "q"), ("s", " "), ("s", None)]:
            with self.assertRaises(llm.LLMError):
                llm.generate(*args)
        self.client.assert_not_called()

    def test_empty_or_blocked(self):
        self.response.candidates[0].content.parts[0].text = " "
        with self.assertRaisesRegex(llm.LLMError, "empty"):
            llm.generate("s", "q")
        self.response.candidates = []
        with self.assertRaisesRegex(llm.LLMError, "blocked"):
            llm.generate("s", "q")

    def test_missing_usage(self):
        for usage in [None, types.GenerateContentResponseUsageMetadata()]:
            self.response.usage_metadata = usage
            with self.assertRaisesRegex(llm.LLMError, "usage"):
                llm.generate("s", "q")

    def test_failures_are_sanitized(self):
        for code, message in [(403, "authentication"), (404, "model"),
                              (429, "quota"), (503, "failed")]:
            self.request.side_effect = errors.APIError(code, {"message": "dummy"})
            with self.assertRaisesRegex(llm.LLMError, message) as caught:
                llm.generate("s", "q")
            self.assertNotIn("dummy", str(caught.exception))
        self.request.side_effect = httpx2.ReadTimeout("dummy")
        with self.assertRaisesRegex(llm.LLMError, "timeout"):
            llm.generate("s", "q")


class ImportTests(unittest.TestCase):
    def test_import_is_inert(self):
        with patch("google.genai.Client") as client, patch("dotenv.load_dotenv") as load:
            importlib.import_module("scripts.test_llm_connection")
            importlib.reload(llm)
            client.assert_not_called()
            load.assert_not_called()
        importlib.reload(llm)
