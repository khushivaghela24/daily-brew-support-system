"""Run manually from the repository root with python -m scripts.test_llm_connection."""


def main() -> int:
    from services.llm_client import LLMError, configured_model, generate

    try:
        print("Model:", configured_model())
        result = generate(
            "You are a concise coffee customer-support assistant. "
            "Answer only using the supplied information.",
            "Daily Brew cold brew should be consumed within 7 days after opening. "
            "How long does it last after opening?",
        )
    except LLMError as exc:
        print("Connection failed:", exc)
        return 1

    print("Answer:", result.answer)
    print("Input tokens:", result.input_tokens)
    print("Visible output tokens:", result.visible_tokens)
    if result.thinking_tokens is not None:
        print("Thinking tokens:", result.thinking_tokens)
    print("Total billable output tokens:", result.billable_tokens)
    print(f"Response latency: {result.seconds:.3f} s")
    print("Connection successful")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
