"""Brew Buddy baseline. Send the entire knowledge base on every request."""

import json
import time
from pathlib import Path

from services.llm_client import LLMError, call_llm

ROOT = Path(__file__).resolve().parent
KB_DIR = ROOT / "kb"
QUESTIONS_FILE = ROOT / "eval" / "questions.txt"
RESULTS_FILE = ROOT / "results_baseline.json"
REQUEST_INTERVAL_S = 60 / 15


def load_kb() -> str:
    """Read the original JSON text in filename order without reserializing it."""
    if not KB_DIR.is_dir():
        raise FileNotFoundError(f"Knowledge base directory missing: {KB_DIR}")
    entries = []
    for path in sorted(KB_DIR.glob("*.json")):
        with path.open(encoding="utf-8", newline="") as source:
            entry = source.read()
        if not entry.strip():
            raise ValueError(f"Empty knowledge base file: {path}")
        entries.append(entry + "\n")
    if not entries:
        raise ValueError(f"No knowledge base JSON files in {KB_DIR}")
    return "".join(entries)


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew
coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""


def answer(question: str) -> dict[str, str | int | float]:
    """Time prompt formatting and one service call after loading the full KB."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question must be non-empty text.")
    kb = load_kb()
    start = time.perf_counter()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    elapsed = time.perf_counter() - start
    if any(type(count) is not int or count < 0 for count in (tok_in, tok_out)):
        raise LLMError("Invalid Gemini token counts.")
    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(elapsed, 2),
    }


def main() -> None:
    """Run sequentially and write results only after every question succeeds."""
    if not QUESTIONS_FILE.is_file():
        raise FileNotFoundError(f"Missing evaluation questions: {QUESTIONS_FILE}")
    with QUESTIONS_FILE.open(encoding="utf-8") as source:
        questions = [line.strip() for line in source if line.strip()]
    if not questions:
        raise ValueError(f"No evaluation questions in {QUESTIONS_FILE}")

    results = []
    for question in questions:
        if results:
            time.sleep(REQUEST_INTERVAL_S)
        results.append(answer(question))

    with RESULTS_FILE.open("w", encoding="utf-8") as output:
        json.dump(results, output, indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, LLMError) as error:
        raise SystemExit(f"Baseline failed: {error}") from None
