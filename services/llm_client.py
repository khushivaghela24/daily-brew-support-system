"""Shared synchronous Gemini generation for Brew Buddy."""

import os
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter

import httpx2
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types


class LLMError(Exception):
    """Safe message for callers, without provider exception details."""


@dataclass(frozen=True)
class Result:
    answer: str
    input_tokens: int
    visible_tokens: int
    thinking_tokens: int | None
    cached_tokens: int | None
    billable_tokens: int
    seconds: float


def configured_model() -> str:
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
    return os.getenv("GEMINI_MODEL", "").strip() or "gemini-3.1-flash-lite"


def _parse(response: types.GenerateContentResponse, seconds: float) -> Result:
    candidates = response.candidates
    if not candidates or candidates[0].finish_reason != types.FinishReason.STOP:
        raise LLMError("Gemini returned no complete answer (blocked or truncated).")
    answer = (response.text or "").strip()
    if not answer:
        raise LLMError("Gemini returned an empty answer.")

    usage = response.usage_metadata
    if usage is None or usage.prompt_token_count is None or (
        usage.candidates_token_count is None
    ):
        raise LLMError("Missing Gemini input or output usage metadata.")

    prompt = usage.prompt_token_count
    visible = usage.candidates_token_count
    thinking = usage.thoughts_token_count
    # For text-only requests without tools, total includes prompt and all output.
    if thinking is not None:
        billable = visible + thinking
    elif usage.total_token_count is not None:
        billable = usage.total_token_count - prompt
    else:
        raise LLMError("Missing usage metadata for billable output.")
    if billable < visible or (
        usage.total_token_count is not None
        and usage.total_token_count != prompt + billable
    ):
        raise LLMError("Inconsistent Gemini usage metadata.")
    return Result(answer, prompt, visible, thinking,
                  usage.cached_content_token_count, billable, seconds)


def _api_message(error: errors.APIError) -> str:
    if error.code in (401, 403) or "API_KEY_INVALID" in str(error.details):
        return "Gemini authentication failed. Check API key and permissions."
    if error.code == 404:
        return "Gemini model unavailable. Check GEMINI_MODEL."
    if error.code == 429:
        return "Gemini rate limit or quota exceeded."
    if error.code == 400:
        return "Gemini rejected the request. Check API key and model settings."
    return "Gemini request failed. Check service availability."


def generate(system: str, user: str) -> Result:
    """Make one request and time only the synchronous generation call."""
    for label, value in (("System instruction", system), ("Question", user)):
        if not isinstance(value, str) or not value.strip():
            raise LLMError(f"{label} must be non-empty text.")

    model = configured_model()
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key or key == "your_gemini_api_key_here":
        raise LLMError("Set GEMINI_API_KEY before calling Gemini.")

    options = types.HttpOptions(
        timeout=30000, retry_options=types.HttpRetryOptions(attempts=1)
    )
    config = types.GenerateContentConfig(
        system_instruction=system, temperature=1.0, max_output_tokens=512,
        candidate_count=1,
    )
    try:
        with genai.Client(api_key=key, vertexai=False, http_options=options) as client:
            start = perf_counter()
            response = client.models.generate_content(
                model=model, contents=user, config=config
            )
            seconds = perf_counter() - start
    except errors.APIError as exc:
        raise LLMError(_api_message(exc)) from None
    except (httpx2.HTTPError, OSError):
        raise LLMError("Gemini network failure or timeout.") from None
    except ValueError:
        raise LLMError("Invalid Gemini configuration or response.") from None

    return _parse(response, seconds)


def call_llm(system: str, user: str) -> tuple[str, int, int]:
    """Return answer, prompt tokens (including cached), and billable output
    tokens (visible answer plus thinking, counted once).
    """
    result = generate(system, user)
    return result.answer, result.input_tokens, result.billable_tokens
