"""Brew Buddy with selective KB context and local order-status replies."""

import json
import time

from baseline import QUESTIONS_FILE, REQUEST_INTERVAL_S, ROOT, SYSTEM_PROMPT
from services.intent_router import order_reply
from services import llm_client
from services.llm_client import call_llm
from services.retrieval import retrieve

RESULTS_FILE = ROOT / "results_optimized.json"


def answer(question: str) -> dict[str, str | int | float]:
    """Measure local routing or baseline-compatible generation, excluding retrieval."""
    start = time.perf_counter()
    reply = order_reply(question)  # Normalization also validates the input.
    if reply is not None:
        elapsed = time.perf_counter() - start
        tok_in = tok_out = 0
    else:
        kb = "".join(match.raw + "\n" for match in retrieve(question))
        start = time.perf_counter()
        reply, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
        elapsed = round(time.perf_counter() - start, 2)
        if any(type(n) is not int or n < 0 for n in (tok_in, tok_out)):
            raise llm_client.LLMError("Invalid Gemini token counts.")
    return {
        "question": question,
        "answer": reply,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": elapsed,
    }


def main() -> None:
    """Pace API calls outside answer timing and publish only a complete run."""
    if RESULTS_FILE.exists():
        print(f"Previous results at {RESULTS_FILE} remain until this run succeeds.")
    lines = QUESTIONS_FILE.read_text(encoding="utf-8").splitlines()
    questions = [line.strip() for line in lines if line.strip()]
    if not questions:
        raise ValueError("No evaluation questions.")

    results = []
    called_api = False
    for question in questions:
        if order_reply(question) is None:
            if called_api:
                time.sleep(REQUEST_INTERVAL_S)
            called_api = True
        results.append(answer(question))

    pending = RESULTS_FILE.with_suffix(".json.pending")
    pending.write_text(json.dumps(results, indent=2, ensure_ascii=False),
                       encoding="utf-8")
    pending.replace(RESULTS_FILE)
    print("done:", len(results), "questions")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, llm_client.LLMError) as error:
        raise SystemExit(
            f"Optimized evaluation failed. No new results published. {error}"
        ) from None
