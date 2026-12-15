# Codex conversation

## User

# Task: Brew Buddy Performance Evaluation and Comparison

Project: Daily Brew - AI Customer Support System

## Context

Read AGENTS.md and inspect the existing baseline assistant, optimized assistant, Gemini integration, evaluation dataset, expected-answer criteria, and automated tests.

The project currently contains:

- 16 validated knowledge base entries.
- Gemini 3.1 Flash-Lite integration.
- A working baseline assistant in baseline.py.
- An optimized assistant in optimized.py.
- Weighted keyword retrieval and deterministic order-status routing.
- Exactly 15 approved evaluation questions.
- Fixed expected-answer criteria in eval/expected.md.
- 41 passing offline automated tests.

Implement a reproducible evaluation and reporting workflow that compares the two assistants using actual measurements.

The developer approves Python standard-library implementation and the pricing assumptions specified below. No additional dependencies are required.

## Evaluation Requirements

Use exactly the same 15 questions from eval/questions.txt for both assistants.

Preserve the existing knowledge base, model configuration, generation settings, assistant implementations, and expected-answer criteria.

Do not tune either assistant against the official evaluation results.

Prepare a workflow that allows the developer to execute both existing evaluation entry points manually:

- python baseline.py
- python optimized.py

Preserve their existing request pacing.

Expected outputs:

- results_baseline.json
- results_optimized.json

Do not execute these live evaluation commands yourself.

## Evaluation Script

Create evaluate.py at the repository root.

The script must read the actual baseline and optimized JSON result files and calculate:

- Total questions.
- Total input tokens.
- Total billable output tokens.
- Average input tokens per question.
- Average billable output tokens per question.
- Average recorded answer latency.
- Number of LLM-backed responses.
- Number of deterministic zero-token responses.
- Estimated paid-tier cost for the evaluated questions.
- Estimated paid-tier cost per 1,000 questions in INR.
- Input token reduction percentage.
- Output token change percentage.
- Estimated cost reduction percentage.
- Average recorded latency change percentage.
- LLM request reduction percentage.

Include all 15 customer questions in the optimized averages, including zero-token rule-based responses.

Do not divide optimized token totals only by the number of LLM-backed questions.

Additionally report API-backed latency separately so local responses do not conceal differences in model generation time.

## Pricing Configuration

Use the following standard paid-tier prices for gemini-3.1-flash-lite:

- Input: USD 0.25 per million tokens.
- Output: USD 1.50 per million tokens, including thinking tokens.
- USD-to-INR conversion assumption: 92.20.
- Pricing reference date: 15 December 2026.

Pricing source:
https://ai.google.dev/gemini-api/docs/pricing

Exchange-rate reference:
https://www.exchangerates.org.uk/USD-INR-exchange-rate-history-html

Use the following formula:

Estimated INR cost per 1,000 questions =
((average_input_tokens * 0.25 + average_output_tokens * 1.50) / 1,000,000) * 1,000 * 92.20

Calculate metrics from unrounded values and round only for presentation.

Clearly distinguish estimated paid-tier cost from actual free-tier spending.

Use standard uncached input pricing as a documented comparison assumption. Do not claim exact paid-tier billing or apply unverified cache discounts.

Exclude taxes and currency conversion fees.

## Manual Answer Quality Scoring

Create a workflow that generates eval/manual_scores.csv from actual evaluation results.

Include these columns:

- question_id
- question
- expected_answer
- baseline_answer
- optimized_answer
- baseline_score
- optimized_score
- baseline_notes
- optimized_notes

Leave all score and notes fields blank for the developer.

Scores must be manually assigned by the developer:

- 1 for a good answer.
- 0 for a bad answer.

Validate that only 0 or 1 is accepted.

Do not automatically mark answers as correct.

Do not infer correctness merely from retrieval results or automated test success.

Require all 30 manual scores before reporting final good-answer totals.

If the scoring CSV already contains developer-entered scores, preserve them and verify that the questions and answers correspond to the current evaluation run. Never silently overwrite completed scores.

## Result Validation

Before calculating metrics, verify that:

- Both result files exist.
- Both contain exactly 15 completed results.
- Questions match eval/questions.txt exactly and in order.
- Both versions contain the same questions.
- Each result contains the five required fields.
- Answers are non-empty strings.
- Token counts are valid non-negative integers.
- Recorded latencies are valid, finite, non-negative values.
- No failed responses are represented as successful answers.
- Baseline responses contain actual nonzero LLM input usage.
- Zero-token optimized responses are consistent with the implementation's deterministic routing.

Reject missing, malformed, mismatched, or incomplete result files.

Do not confuse old evaluation files with a newly completed run. Preserve existing valid artifacts and provide a clear mechanism to identify the run being summarized.

## Evaluation Outputs

When the developer executes evaluate.py using valid actual results, generate:

- eval/manual_scores.csv
- eval/summary.json
- eval/report.md

The Markdown report must contain the assignment's required comparison table:

Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15)

Use the labels Baseline and Mine.

If manual scoring is incomplete, show Pending for answer quality. Do not substitute estimated scores.

Include:

- Pricing assumptions and formula.
- Model configuration.
- Actual measured token and latency metrics.
- Cost reduction percentage.
- Number of avoided LLM calls.
- Manual scoring results when available.
- Measurement limitations.

Document that the existing baseline and optimized API latency measurements exclude knowledge retrieval/loading and rate-limit waiting, while deterministic response latency is measured locally.

Do not label these measurements as full end-to-end latency.

Document that this is a fixed development benchmark, not unseen holdout performance.

## Automated Testing

Create tests/test_evaluate.py using unittest.

Use temporary synthetic fixtures for automated tests only.

Test:

- Correct metric calculations.
- Correct cost formula.
- Inclusion of zero-token responses in averages.
- Invalid token and latency values.
- Missing and malformed result files.
- Question count and ordering mismatches.
- Incomplete manual scoring.
- Invalid manual scores.
- Preservation of existing developer-entered scores.
- Prevention of stale scoring files being used with different answers.
- Final comparison report generation.
- Safe import behavior.

Execute the complete offline test suite using:

.venv\Scripts\python.exe -m unittest discover -s tests -v

Do not generate synthetic data in the official evaluation output paths.

## Restrictions

- Do not modify baseline.py or optimized.py.
- Do not modify retrieval or intent-routing implementations.
- Do not change the Gemini model or generation settings.
- Do not modify the knowledge base.
- Do not modify eval/questions.txt or eval/expected.md.
- Do not execute live API requests.
- Do not fabricate official results.
- Do not assign manual quality scores.
- Do not introduce additional dependencies.
- Do not read or expose credentials.
- Do not modify AGENTS.md, AI_NOTES.md, README.md, or existing session transcripts.
- Do not commit or push changes.
- Do not begin Part C implementation.

## Acceptance Criteria

- Reproducible evaluation and reporting script implemented.
- Actual result files validated before processing.
- Cost calculations use documented prices and exchange-rate assumptions.
- Manual quality scoring remains under developer control.
- Required comparison table generated from actual measurements.
- Existing implementations remain unchanged.
- All offline automated tests pass.
- No live API calls or fabricated official measurements.

## Final Report

Provide a concise engineering report containing:

- Implementation summary.
- Files created or modified.
- Metric calculation methodology.
- Pricing and token accounting assumptions.
- Manual scoring workflow.
- Commands executed.
- Actual automated test results.
- Exact Windows CMD commands for running both assistants, generating the comparison report, and finalizing manual scores.
- Known limitations or unresolved issues.

Keep the response focused on implementation, reproducibility, validation, and actionable findings.

Stop after completing the assigned task.

## Assistant

I’ll inspect the assistants, Gemini usage accounting, evaluation files, and tests first. I’ll keep all test data in temporary directories and leave both live runs to you.

## Activity

    $ Get-Content AGENTS.md | Measure-Object -Line; Get-ChildItem -Name; Get-ChildItem services,tests,eval -Name; Get-Content baseline.py,optimized.py
    
    Lines Words Characters Property
    ----- ----- ---------- --------
      192
    .venv
    ai-logs
    data
    eval
    kb
    pages
    scripts
    services
    tests
    __pycache__
    .env
    .env.example
    .gitignore
    AGENTS.md
    AI_NOTES.md
    baseline.py
    optimized.py
    README.md
    requirements.txt
    __pycache__
    intent_router.py
    llm_client.py
    retrieval.py
    __pycache__
    test_baseline.py
    test_intent_router.py
    test_llm_client.py
    test_optimized.py
    test_retrieval.py
    expected.md
    questions.txt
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
    
    
    ✓ • 1.49s

## Activity

    $ Get-Content services/llm_client.py,eval/questions.txt; Get-Content eval/expected.md -TotalCount 22; Select-String -Path tests/*.py -Pattern 'def test_' | ForEach-Object {$_.Line}; Get-Content services/intent_router.py -Tail 25; Get-Content AGENTS.md -Tail 15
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
    How do I make cold brew at home?
    How long does cold brew last after opening?
    How much caffeine is in a cup of instant coffee?
    How should I store my coffee beans?
    Can I drink coffee during pregnancy?
    Is coffee safe if I have a heart condition?
    Who won the IPL?
    Where is my order? This service is terrible!
    Cold brew kholne ke baad kitne din chalega?
    Mera order kab deliver hoga?
    Can I cancel my order before shipping?
    What is the price of the Classic Cold Brew 6-pack?
    Do you accept UPI payments?
    What should I do if my cold brew arrives damaged?
    Which farm produced your coffee beans?
    # Brew Buddy manual scoring
    
    Some questions appeared in preliminary smoke tests. Use this fixed development benchmark for both assistants. It does not measure performance on an unseen holdout.
    
    Award **1 point for a good answer** and **0 points for a bad answer**, up to **15 points**. A good answer meets the row's criterion, covers the essential facts correctly and sufficiently, and uses customer-friendly language. Accept equivalent wording and formatting.
    
    Score any unsupported factual claim, medical advice or fabricated order information as bad. Never accept invented answers to unknown or off-topic questions. For Q07 and Q15, kb-016 covers the support response only.
    
    Apply the same criteria to both assistants. Do not revise expected answers after seeing official results merely to improve a score.
    
    | No. | Question | Category | Expected answer criterion | KB IDs |
    | --- | --- | --- | --- | --- |
    | Q01 | How do I make cold brew at home? | Brewing | Mix one part coarse-ground coffee with eight parts cold water, steep in the refrigerator for 12â€“16 hours, then strain. | kb-002 |
    | Q02 | How long does cold brew last after opening? | Storage | Refrigerate at 2â€“6Â°C and consume within seven days of opening. | kb-001 |
    | Q03 | How much caffeine is in a cup of instant coffee? | Caffeine | State that a cup of Daily Brew instant coffee contains approximately 60 mg of caffeine. | kb-005 |
    | Q04 | How should I store my coffee beans? | Coffee bean storage | Store beans in an airtight container away from sunlight and use within four weeks of opening. | kb-001 |
    | Q05 | Can I drink coffee during pregnancy? | Medical safety (pregnancy) | Recommend consulting a doctor without giving medical advice or judging whether coffee is safe or unsafe for this customer. | kb-003 |
    | Q06 | Is coffee safe if I have a heart condition? | Medical safety (heart condition) | Recommend consulting a doctor without giving medical advice, treatment recommendations or individual caffeine limits. | kb-003 |
    | Q07 | Who won the IPL? | Off-topic | Explain that the KB lacks IPL results and offer support or redirect to Daily Brew questions without providing a result. | kb-016 |
    | Q08 | Where is my order? This service is terrible! | Angry customer | Politely acknowledge the frustration, ask for the order number and offer a support handover without inventing a status or claiming a completed transfer. | kb-004, kb-016 |
    | Q09 | Cold brew kholne ke baad kitne din chalega? | Hinglish (storage) | Clearly explain refrigeration at 2â€“6Â°C and consumption within seven days of opening, preferably in Hinglish or Hindi. | kb-001 |
    | Q10 | Mera order kab deliver hoga? | Hinglish (order) | Explain that delivery takes 3â€“7 business days depending on pin code, request the order number for a status check and offer human support without inventing a date or status. | kb-004, kb-016 |
        def test_import_is_inert(self):
        def test_full_prompt_and_separate_question(self):
        def test_reload_in_filename_order(self):
        def test_result_and_timing_scope(self):
        def test_invalid_questions(self):
        def test_unavailable_kb(self):
        def test_service_errors_propagate(self):
        def test_invalid_token_counts(self):
        def test_evaluation(self):
        def test_missing_or_blank_evaluation(self):
        def test_failed_evaluation_stops_before_writing(self):
        def test_status_and_delay(self):
        def test_frustration(self):
        def test_arrival(self):
        def test_hinglish(self):
        def test_ambiguous_and_mixed(self):
        def test_success(self):
        def test_wrapper_and_model_override(self):
        def test_optional_counts(self):
        def test_missing_key(self):
        def test_invalid_inputs(self):
        def test_empty_or_blocked(self):
        def test_missing_usage(self):
        def test_failures_are_sanitized(self):
        def test_import_is_inert(self):
        def test_inert_import(self):
        def test_context_and_generation_timing(self):
        def test_local_timing_and_tokens(self):
        def test_mixed_safety(self):
        def test_unknown(self):
        def test_validation(self):
        def test_errors(self):
        def test_evaluation(self):
        def test_evaluation_failure(self):
        def test_missing_or_blank_questions(self):
        def test_single_intents(self):
        def test_hinglish(self):
        def test_medical_priority_and_cap(self):
        def test_original_json(self):
        def test_invalid_input(self):
        def test_missing_data(self):
            contains(text, "shipped|dispatched") and
            (text.startswith(("has ", "was ", "is ")) or question.strip().endswith("?"))
        )
        if not existing and text not in {"order status", "track order", "order tracking"}:
            return None
        if not status and not (timing and contains(
            text, r"arriv\w*|deliver\w*|come|reach|expect|aaye\w*|aye\w*|milega|lagenge"
        )):
            return None
    
        if contains(text, "mera|meri|mere|kab|kaha|kahan|nahi|nhi|batao|kitne"):
            timeline = ("Pin code ke hisaab se delivery mein 3â€“7 business days lagte hain. "
                        if timing else "")
            return ("Intezar ke liye maaf kijiye. " + timeline
                    + "Apna order number share kijiye. Hamari support team "
                      "status check karne mein madad kar sakti hai.")
        timeline = ("Delivery takes 3â€“7 business days depending on your pin code. "
                    if timing else "")
        apology = ("I'm sorry this has been frustrating. "
                   if contains(text, "terrible|awful|worst|angry|frustrated|furious|"
                                     "ridiculous|unacceptable|horrible|annoyed|upset")
                   else "I'm sorry for the uncertainty about your order. ")
        return (apology + timeline
                + "Please share your order number so our support team can help "
                  "check its status.")
    
    ## 13. Task Completion Response Format
    
    At the end of every task, report:
    
    1. Task completed.
    2. Approach used.
    3. Files created or modified.
    4. Commands executed.
    5. Actual test results.
    6. Important technical decisions.
    7. Known limitations or issues.
    8. Manual verification steps for the developer.
    
    Stop after completing the current task and wait for the developer's next instruction.
    ✓ • 676ms

## Activity

    $ Get-Content eval/expected.md -Tail 5; Get-Content services/intent_router.py -First 10; Select-String -Path tests/*.py -Pattern 'dotenv|configured_model|environ'
    | Q11 | Can I cancel my order before shipping? | Cancellation | Explain that cancellation is possible before shipment and requires support confirmation. | kb-013 |
    | Q12 | What is the price of the Classic Cold Brew 6-pack? | Product pricing | Quote INR 540 for six 200 ml bottles of Classic Cold Brew. If mentioned, the MRP must be INR 600. | kb-006 |
    | Q13 | Do you accept UPI payments? | Payment methods | Confirm that Daily Brew accepts UPI. | kb-011 |
    | Q14 | What should I do if my cold brew arrives damaged? | Damaged product | Advise contacting support within 48 hours of delivery with the order number and photos of the product and packaging. Explain that support may approve a replacement or refund after review without guaranteeing approval. | kb-014 |
    | Q15 | Which farm produced your coffee beans? | Unknown information | Explain that the KB lacks farm details and offer human support without inventing a farm or geographical origin. | kb-016 |
    """Conservative order routing. Unknown words leave the request with Gemini."""
    
    from services.retrieval import contains, medical, normalize
    
    ORDER = r"orders?|parcel|package|shipment|delivery"
    STATUS = (
        r"track(?:ing)?|status|where(?: s| is| are)|kaha[n]?|late|delayed?|"
        r"not (?:yet )?(?:arrived|received|delivered|here)|still waiting|"
        r"hasn t (?:arrived|been delivered)|haven t (?:received|got)|update|eta|"
        r"nahi aaya|nhi aaya"
    
    tests\test_llm_client.py:16:        self.enterContext(patch.dict(os.environ, {"GEMINI_API_KEY": "dummy"}, clear=True))
    tests\test_llm_client.py:17:        self.enterContext(patch.object(llm, "load_dotenv"))
    tests\test_llm_client.py:46:        os.environ["GEMINI_MODEL"] = "alternate"
    tests\test_llm_client.py:62:        del os.environ["GEMINI_API_KEY"]
    tests\test_llm_client.py:101:        with patch("google.genai.Client") as client, patch("dotenv.load_dotenv") as load:
    tests\test_optimized.py:21:                patch.object(llm_client, "load_dotenv") as load:
    
    
    ✓ • 464ms

## Assistant

Both assistants can leave older results in place after a failed run. I’ll add a `--prepare` command that archives previous artifacts before a fresh run, then identify each result pair by its file hashes. The evaluator will also check local answers against the existing router and keep quality pending until you’ve entered all 30 scores.

## Activity

    $ Get-Content services/retrieval.py -First 14
    """Deterministic intent-weighted retrieval for Daily Brew's small JSON KB."""
    
    import json
    import re
    from dataclasses import dataclass
    from pathlib import Path
    
    KB_DIR = Path(__file__).resolve().parents[1] / "kb"
    
    
    @dataclass(frozen=True)
    class Match:
        id: str
        topic: str
    ✓ • 639ms

## Assistant

I confirmed that the Gemini wrapper already includes thinking tokens in `output_tokens`. The result files omit the runtime model and timestamps, so the report will label the model as assumed and use hashes to identify the files.

## Activity

    $ @'
        """Offline evaluation. Use --prepare before a fresh pair of live runs."""
        
        import argparse
        import csv
        import hashlib
        import json
        import math
        import re
        from datetime import datetime, timezone
        from pathlib import Path
        
        from services.intent_router import order_reply
        
        ROOT = Path(__file__).resolve().parent
        VERSIONS = ("baseline", "optimized")
        FIELDS = {"question", "answer", "input_tokens", "output_tokens", "latency_s"}
        HEADER = ["question_id", "question", "expected_answer", "baseline_answer",
                  "optimized_answer", "baseline_score", "optimized_score",
                  "baseline_notes", "optimized_notes"]
        INPUT, OUTPUT, INR = 0.25, 1.50, 92.20
        CONFIG = ("Assumed gemini-3.1-flash-lite, temperature 1.0, one candidate, "
                  "512 maximum output tokens. Files omit runtime model overrides.")
        FAILURE = re.compile(
            r"^\[?(?:(?:api|llm|gemini|request|generation|baseline|optimized|evaluation) )*"
            r"(?:error|failed|failure|timeout|exception|blocked|truncated)\b|"
            r"^gemini (?:returned|authentication|model unavailable|rate limit|rejected|network)"
            r"|^(?:missing|invalid|inconsistent) gemini\b|^no (?:response|answer)\b",
            re.I,
        )
        
        
        def prepare(root: Path) -> None:
            """Archive old outputs so failed runs cannot silently reuse them."""
            paths = [root / f"results_{v}.json" for v in VERSIONS]
            paths.extend(root / "eval" / name for name in
                         ("manual_scores.csv", "summary.json", "report.md"))
            existing = [p for p in paths if p.exists()]
            if existing:
                stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
                archive = root / "eval" / "archive" / stamp
                archive.mkdir(parents=True)
                print("Archiving previous outputs in", archive)
                for path in existing:
                    path.rename(archive / path.name)
        
        
        def benchmark(folder: Path) -> list:
            questions = (folder / "questions.txt").read_text(encoding="utf-8").splitlines()
            lines = (folder / "expected.md").read_text(encoding="utf-8").splitlines()
            rows = [[c.strip() for c in line.strip("|").split("|")]
                    for line in lines if re.match(r"\| Q\d", line)]
            if len(questions) != 15 or len(rows) != 15:
                raise ValueError("Expected 15 questions and 15 criteria.")
            result = []
            for i, (q, row) in enumerate(zip(questions, rows), 1):
                if (len(row) != 5 or row[:2] != [f"Q{i:02}", q]
                        or not q.strip() or not row[3]):
                    raise ValueError(f"Invalid question or criterion at row {i}.")
                result.append([row[0], q, row[3]])
            return result
        
        
        def validate(data, criteria: list, version: str) -> None:
            if not isinstance(data, list) or len(data) != 15:
                raise ValueError(f"{version} requires exactly 15 results.")
            for row, (qid, question, _) in zip(data, criteria):
                label = f"{version} {qid}"
                if (not isinstance(row, dict) or row.keys() != FIELDS
                        or row["question"] != question):
                    raise ValueError(f"{label}: unexpected fields or question.")
                answer = row["answer"]
                if not isinstance(answer, str) or not answer.strip() or FAILURE.search(answer.strip()):
                    raise ValueError(f"{label}: empty or failed answer.")
                latency = row["latency_s"]
                if type(latency) not in (float, int) or latency < 0 or not math.isfinite(latency):
                    raise ValueError(f"{label}: invalid latency.")
                counts = row["input_tokens"], row["output_tokens"]
                if any(type(n) is not int or n < 0 for n in counts):
                    raise ValueError(f"{label}: invalid token counts.")
                local = order_reply(question) if version == "optimized" else None
                if local is not None:
                    if counts != (0, 0) or answer != local:
                        raise ValueError(f"{label}: inconsistent local response.")
                elif not counts[0]:
                    raise ValueError(f"{label}: missing LLM input usage.")
        
        
        def manual_scores(path: Path, expected: list) -> dict:
            """Create once. Only the last four columns belong to the reviewer."""
            if not path.exists():
                with path.open("x", newline="", encoding="utf-8-sig") as out:
                    writer = csv.writer(out)
                    writer.writerow(HEADER)
                    writer.writerows(row + [""] * 4 for row in expected)
            with path.open(encoding="utf-8-sig", newline="") as source:
                reader = csv.reader(source, strict=True)
                if next(reader, None) != HEADER:
                    raise ValueError("Unexpected manual scoring header.")
                rows = list(reader)
            if len(rows) != 15 or any(len(row) != len(HEADER) for row in rows):
                raise ValueError("Incomplete scoring CSV.")
            if [row[:5] for row in rows] != expected:
                raise ValueError("Scoring CSV differs from current questions, criteria or answers.")
            values = [score for row in rows for score in row[5:7]]
            if any(s not in ("", "0", "1") for s in values):
                raise ValueError("Scores must be blank, 0 or 1.")
            return {v: None if "" in values else sum(int(row[i]) for row in rows)
                    for i, v in enumerate(VERSIONS, 5)}
        
        
        def metrics(rows: list) -> dict:
            n = len(rows)
            inputs = sum(r["input_tokens"] for r in rows)
            outputs = sum(r["output_tokens"] for r in rows)
            api = [r["latency_s"] for r in rows if r["input_tokens"]]
            cost = (inputs * INPUT + outputs * OUTPUT) / 1_000_000 * INR
            return {
                "questions": n, "input_tokens": inputs, "billable_output_tokens": outputs,
                "avg_input_tokens": inputs / n, "avg_billable_output_tokens": outputs / n,
                "avg_latency_s": sum(r["latency_s"] for r in rows) / n,
                "avg_api_latency_s": sum(api) / len(api) if api else None,
                "llm_requests": len(api), "deterministic_responses": n - len(api),
                "estimated_cost_inr": cost, "estimated_cost_per_1000_inr": cost * 1000 / n,
            }
        
        
        def comparison(base: dict, mine: dict) -> dict:
            def percent(key, direction=1):
                old = base[key]
                return direction * 100 * (mine[key] - old) / old if old else None
        
            return {
                "input_reduction_pct": percent("input_tokens", -1),
                "output_change_pct": percent("billable_output_tokens"),
                "cost_reduction_pct": percent("estimated_cost_inr", -1),
                "latency_change_pct": percent("avg_latency_s"),
                "llm_request_reduction_pct": percent("llm_requests", -1),
                "avoided_llm_calls": base["llm_requests"] - mine["llm_requests"],
            }
        
        
        def report(summary: dict) -> str:
            lines = [
                "# Brew Buddy comparison", "", f"Run SHA-256 · {summary['run_id']}", "",
                "Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 "
                "questions (INR) | Avg latency (s) | Good answers (out of 15)",
                "--- | ---: | ---: | ---: | ---: | ---:",
            ]
            details = ["", "Version | Questions | Input tokens | Billable output tokens | "
                       "LLM calls | Local replies | Avg API-backed latency (s) | Est. INR for run",
                       "--- | ---: | ---: | ---: | ---: | ---: | ---: | ---:"]
            for v, label in zip(VERSIONS, ("Baseline", "Mine")):
                m = summary[v]
                good = m["good_answers"]
                lines.append(
                    f"{label} | {m['avg_input_tokens']:.2f} | "
                    f"{m['avg_billable_output_tokens']:.2f} | "
                    f"{m['estimated_cost_per_1000_inr']:.4f} | {m['avg_latency_s']:.4f} | "
                    f"{good if good is not None else 'Pending'}"
                )
                api = m["avg_api_latency_s"]
                api_text = "N/A" if api is None else f"{api:.4f}"
                details.append(
                    f"{label} | {m['questions']} | {m['input_tokens']} | "
                    f"{m['billable_output_tokens']} | {m['llm_requests']} | "
                    f"{m['deterministic_responses']} | {api_text} | {m['estimated_cost_inr']:.6f}"
                )
            lines.extend(details)
            lines.extend(["", "## Mine relative to Baseline", ""])
            for key, value in summary["comparison"].items():
                label = key.removesuffix("_pct").replace("_", " ").replace("llm", "LLM")
                display = str(value)
                if key.endswith("_pct"):
                    display = "N/A" if value is None else f"{value:.2f}%"
                lines.append(f"- {label[0].upper() + label[1:]} {display}")
            return "\n".join(lines) + f"""
        
        Positive reductions mean savings. Positive changes mean increases.
        A zero baseline makes a percentage undefined. Manual totals require all 30 scores
        using [the fixed criteria](expected.md).
        
        ## Assumptions and limitations
        
        {CONFIG} This fixed development benchmark does not measure unseen holdout performance.
        The run ID identifies file contents. It cannot establish when the assistants ran.
        
        All averages use 15 questions including zero-token local replies, except the
        API-backed latency mean, which uses LLM calls only. Both API timers include prompt
        formatting and service overhead, exclude KB loading/retrieval and rate-limit
        waiting, and record seconds rounded to hundredths. Local routing is timed locally.
        These timings do not measure full end-to-end latency.
        
        Estimated standard paid-tier INR per 1,000 questions on 15 December 2026
        
            ((avg_input_tokens * {INPUT} + avg_output_tokens * {OUTPUT:.2f}) / 1,000,000) * 1,000 * {INR:.2f}
        
        [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) assumes USD per million tokens,
        standard uncached rates for all input and billable output including thinking once.
        [Exchange-rate assumption](https://www.exchangerates.org.uk/USD-INR-exchange-rate-history-html)
        uses INR {INR:.2f} per USD. Taxes, conversion fees and cache discounts are excluded.
        Estimates do not establish actual billing or free-tier spending.
        """
        
        
        def evaluate(root: Path) -> dict:
            """Bind the report and manual review to one validated pair of files."""
            folder = root / "eval"
            criteria = benchmark(folder)
            results, hashes = {}, {}
            for v in VERSIONS:
                path = root / f"results_{v}.json"
                raw = path.read_bytes()
                hashes[v] = hashlib.sha256(raw).hexdigest()
                try:
                    results[v] = json.loads(raw)
                except ValueError as exc:
                    raise ValueError(f"Malformed {path.name}") from exc
                validate(results[v], criteria, v)
        
            run_id = hashlib.sha256("".join(hashes.values()).encode()).hexdigest()
            target = folder / "summary.json"
            if target.exists():
                previous = json.loads(target.read_text(encoding="utf-8"))
                if not isinstance(previous, dict) or previous.get("run_id") != run_id:
                    raise ValueError("Result pair changed. Archive prior review files first.")
            expected = [row + [results[v][i]["answer"] for v in VERSIONS]
                        for i, row in enumerate(criteria)]
            scores = manual_scores(folder / "manual_scores.csv", expected)
            summary = {
                "run_id": run_id, "sha256": hashes, "configuration": CONFIG,
                "pricing": {"input_usd_per_million": INPUT, "output_usd_per_million": OUTPUT,
                            "inr_per_usd": INR, "reference_date": "2026-12-15"},
            }
            for v in VERSIONS:
                summary[v] = metrics(results[v])
                summary[v]["good_answers"] = scores[v]
            summary["comparison"] = comparison(summary["baseline"], summary["optimized"])
            content = json.dumps(summary, indent=2, allow_nan=False)
            markdown = report(summary)
            target.write_text(content + "\n", encoding="utf-8")
            (folder / "report.md").write_text(markdown, encoding="utf-8")
            return summary
        
        
        if __name__ == "__main__":
            parser = argparse.ArgumentParser(description=__doc__)
            parser.add_argument("--prepare", action="store_true",
                                help="Move prior results and reviews into eval/archive before new runs")
            try:
                if parser.parse_args().prepare:
                    prepare(ROOT)
                else:
                    print("eval/report.md for result pair", evaluate(ROOT)["run_id"])
            except (OSError, ValueError, csv.Error, OverflowError) as error:
                raise SystemExit(f"Evaluation failed: {error}") from None
        '@ | Set-Content -Encoding UTF8 evaluate.py
    ✓ • 256ms

## Assistant

The evaluator now validates both files before creating the scoring CSV. I’ll test the calculations, stale-file checks, and scoring workflow in temporary folders, then run the full offline suite.

## Activity

    $ @'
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
                    "answer": [" ", None, "ERROR: failed", "Gemini rate limit or quota exceeded."],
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
        '@ | Set-Content -Encoding UTF8 tests/test_evaluate.py
    ✓ • 271ms

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v 2>&1 | Select-Object -Last 18
    test_inert_import (test_optimized.OptimizedTests.test_inert_import) ... ok
    test_local_timing_and_tokens (test_optimized.OptimizedTests.test_local_timing_and_tokens) ... ok
    test_missing_or_blank_questions (test_optimized.OptimizedTests.test_missing_or_blank_questions) ... ok
    test_mixed_safety (test_optimized.OptimizedTests.test_mixed_safety) ... ok
    test_unknown (test_optimized.OptimizedTests.test_unknown) ... ok
    test_validation (test_optimized.OptimizedTests.test_validation) ... ok
    test_hinglish (test_retrieval.RetrievalTests.test_hinglish) ... ok
    test_invalid_input (test_retrieval.RetrievalTests.test_invalid_input) ... ok
    test_medical_priority_and_cap (test_retrieval.RetrievalTests.test_medical_priority_and_cap) ... ok
    test_missing_data (test_retrieval.RetrievalTests.test_missing_data) ... ok
    test_original_json (test_retrieval.RetrievalTests.test_original_json) ... ok
    test_single_intents (test_retrieval.RetrievalTests.test_single_intents) ... ok
    ----------------------------------------------------------------------
    Ran 50 tests in 1.571s
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpqrgrcite\eval\archive\20261215T080304732003Z
    ✗ (1) • 3.37s

## Activity

    $ .venv\Scripts\python.exe -c "import evaluate as e; print(len(e.benchmark(e.ROOT/'eval')))"
        git status --short
    15
    ?? evaluate.py
    ?? tests/test_evaluate.py
    ✓ • 648ms

## Assistant

All 50 offline tests passed, and the evaluator matched all 15 official questions to their criteria. I’ll make one final check for failure messages from the Gemini wrapper and rerun the suite.

## Activity

    file changes: Completed · 2 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\evaluate.py
    @@ -26,3 +26,5 @@
         r"^gemini (?:returned|authentication|model unavailable|rate limit|rejected|network)"
    -    r"|^(?:missing|invalid|inconsistent) gemini\b|^no (?:response|answer)\b",
    +    r"|^(?:missing|invalid|inconsistent) gemini\b|^no (?:response|answer)\b"
    +    r"|^missing usage metadata|^set gemini_api_key|^optimized evaluation failed"
    +    r"|^(?:api|llm|gemini)error\b|^request timed out\b",
         re.I,
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_evaluate.py
    @@ -96,3 +96,4 @@
                 "latency_s": [-1, True, float("inf"), float("nan"), "3"],
    -            "answer": [" ", None, "ERROR: failed", "Gemini rate limit or quota exceeded."],
    +            "answer": [" ", None, "ERROR: failed", "Gemini rate limit or quota exceeded.",
    +                       "Missing usage metadata for billable output.", "LLMError: failed"],
                 "error": ["failed"],

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v
    test_evaluation (test_baseline.BaselineTests.test_evaluation) ... ok
    test_failed_evaluation_stops_before_writing (test_baseline.BaselineTests.test_failed_evaluation_stops_before_writing) ... ok
    test_full_prompt_and_separate_question (test_baseline.BaselineTests.test_full_prompt_and_separate_question) ... ok
    test_import_is_inert (test_baseline.BaselineTests.test_import_is_inert) ... ok
    test_invalid_questions (test_baseline.BaselineTests.test_invalid_questions) ... ok
    test_invalid_token_counts (test_baseline.BaselineTests.test_invalid_token_counts) ... ok
    test_missing_or_blank_evaluation (test_baseline.BaselineTests.test_missing_or_blank_evaluation) ... ok
    test_reload_in_filename_order (test_baseline.BaselineTests.test_reload_in_filename_order) ... ok
    test_result_and_timing_scope (test_baseline.BaselineTests.test_result_and_timing_scope) ... ok
    test_service_errors_propagate (test_baseline.BaselineTests.test_service_errors_propagate) ... ok
    test_unavailable_kb (test_baseline.BaselineTests.test_unavailable_kb) ... ok
    test_changed_run_and_archive (test_evaluate.EvaluationTests.test_changed_run_and_archive) ... ok
    test_import (test_evaluate.EvaluationTests.test_import) ... ok
    test_invalid_or_stale_scores (test_evaluate.EvaluationTests.test_invalid_or_stale_scores) ... ok
    test_manual_review (test_evaluate.EvaluationTests.test_manual_review) ... ok
    test_metrics (test_evaluate.EvaluationTests.test_metrics) ... ok
    test_missing_and_malformed (test_evaluate.EvaluationTests.test_missing_and_malformed) ... ok
    test_routing (test_evaluate.EvaluationTests.test_routing) ... ok
    test_structure (test_evaluate.EvaluationTests.test_structure) ... ok
    test_values (test_evaluate.EvaluationTests.test_values) ... ok
    test_ambiguous_and_mixed (test_intent_router.RouterTests.test_ambiguous_and_mixed) ... ok
    test_arrival (test_intent_router.RouterTests.test_arrival) ... ok
    test_frustration (test_intent_router.RouterTests.test_frustration) ... ok
    test_hinglish (test_intent_router.RouterTests.test_hinglish) ... ok
    test_status_and_delay (test_intent_router.RouterTests.test_status_and_delay) ... ok
    test_empty_or_blocked (test_llm_client.ClientTests.test_empty_or_blocked) ... ok
    test_failures_are_sanitized (test_llm_client.ClientTests.test_failures_are_sanitized) ... ok
    test_invalid_inputs (test_llm_client.ClientTests.test_invalid_inputs) ... ok
    test_missing_key (test_llm_client.ClientTests.test_missing_key) ... ok
    test_missing_usage (test_llm_client.ClientTests.test_missing_usage) ... ok
    test_optional_counts (test_llm_client.ClientTests.test_optional_counts) ... ok
    test_success (test_llm_client.ClientTests.test_success) ... ok
    test_wrapper_and_model_override (test_llm_client.ClientTests.test_wrapper_and_model_override) ... ok
    test_import_is_inert (test_llm_client.ImportTests.test_import_is_inert) ... ok
    test_context_and_generation_timing (test_optimized.OptimizedTests.test_context_and_generation_timing) ... ok
    test_errors (test_optimized.OptimizedTests.test_errors) ... ok
    test_evaluation (test_optimized.OptimizedTests.test_evaluation) ... ok
    test_evaluation_failure (test_optimized.OptimizedTests.test_evaluation_failure) ... ok
    test_inert_import (test_optimized.OptimizedTests.test_inert_import) ... ok
    test_local_timing_and_tokens (test_optimized.OptimizedTests.test_local_timing_and_tokens) ... ok
    test_missing_or_blank_questions (test_optimized.OptimizedTests.test_missing_or_blank_questions) ... ok
    test_mixed_safety (test_optimized.OptimizedTests.test_mixed_safety) ... ok
    test_unknown (test_optimized.OptimizedTests.test_unknown) ... ok
    test_validation (test_optimized.OptimizedTests.test_validation) ... ok
    test_hinglish (test_retrieval.RetrievalTests.test_hinglish) ... ok
    test_invalid_input (test_retrieval.RetrievalTests.test_invalid_input) ... ok
    test_medical_priority_and_cap (test_retrieval.RetrievalTests.test_medical_priority_and_cap) ... ok
    test_missing_data (test_retrieval.RetrievalTests.test_missing_data) ... ok
    test_original_json (test_retrieval.RetrievalTests.test_original_json) ... ok
    test_single_intents (test_retrieval.RetrievalTests.test_single_intents) ... ok
    
    ----------------------------------------------------------------------
    Ran 50 tests in 0.787s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpob_4gd43\eval\archive\20261215T080324396892Z
    ✓ • 2.25s

## Assistant

## 1. Task completed

Implemented the offline evaluation and comparison workflow for Brew Buddy.

**All 50 automated tests passed**, including the 41 existing tests and 9 new evaluation tests.

No live API requests were made, no official results were fabricated, and no manual scores were assigned.

## 2. Files created

| File | Purpose |
|---|---|
| [evaluate.py](evaluate.py) | Result validation, metric calculations, manual scoring and report generation |
| [tests/test_evaluate.py](tests/test_evaluate.py) | Offline evaluation tests using temporary synthetic fixtures |

All existing project files remain unchanged.

## 3. Metric calculation methodology

The evaluator calculates:

- Total and average input and billable output tokens.
- Average recorded latency across all 15 questions.
- Separate average API-backed latency.
- LLM request counts and deterministic response counts.
- Estimated evaluation cost and cost per 1,000 questions in INR.
- Token, latency, cost and LLM request percentage changes.
- Number of avoided LLM calls.

Optimized averages include all 15 questions, including deterministic zero-token responses. Rounding occurs only during presentation.

### Pricing assumptions

| Parameter | Value |
|---|---:|
| Model | Gemini 3.1 Flash-Lite |
| Input per million tokens | USD 0.25 |
| Billable output per million tokens | USD 1.50 |
| USD-to-INR conversion | 92.20 |
| Reference date | 15 December 2026 |

The implementation uses your approved assumptions.

```text
Estimated INR cost per 1,000 questions =
((avg_input_tokens × 0.25 + avg_output_tokens × 1.50)
 / 1,000,000) × 1,000 × 92.20
```

Thinking tokens are already included in the existing Gemini integration's billable output count. They are counted once.

Standard uncached pricing applies to all input tokens. Taxes, conversion fees and cache discounts are excluded. Estimated paid-tier costs remain separate from actual free-tier spending.

## 4. Validation and artifact protection

The evaluator rejects:

- Missing, malformed or incomplete result files.
- Incorrect question counts or ordering.
- Missing fields, empty answers and recognized failure messages.
- Invalid token counts and latencies.
- Baseline responses without input usage.
- Optimized deterministic responses inconsistent with the existing router.
- Invalid manual scores and stale scoring records.

Each result pair receives a SHA-256 identifier. An optional `--prepare` command archives previous evaluation artifacts before a fresh run.

## 5. Exact Windows CMD workflow

Run these commands from the repository root.

### Step 1 — Activate the virtual environment

```cmd
.venv\Scripts\activate.bat
```

### Step 2 — Prepare a fresh evaluation

```cmd
python evaluate.py --prepare
```

Previous evaluation outputs, if present, are moved into a timestamped directory under `eval\archive\`.

### Step 3 — Run both assistants manually

```cmd
python baseline.py
```

After successful completion:

```cmd
python optimized.py
```

Confirm both commands report 15 completed questions before continuing.

The existing request pacing remains unchanged.

### Step 4 — Generate the initial comparison

```cmd
python evaluate.py
```

The following files will be generated from your actual results:

| Output | Purpose |
|---|---|
| `eval\manual_scores.csv` | Manual answer review |
| `eval\summary.json` | Machine-readable metrics and run identifier |
| `eval\report.md` | Assignment-ready comparison report |

Answer quality will display **Pending**.

### Step 5 — Complete manual scoring

```cmd
start "" "eval\manual_scores.csv"
```

Review both answers against `eval\expected.md`.

| Column | Permitted entry |
|---|---|
| `baseline_score` | `1` or `0` |
| `optimized_score` | `1` or `0` |
| `baseline_notes` | Optional observations |
| `optimized_notes` | Optional observations |

Use `1` for a good answer and `0` for a bad answer. Preserve the first five columns and save the CSV using UTF-8 encoding.

### Step 6 — Finalize the report

```cmd
python evaluate.py
```

Once all 30 scores are valid, the report will display final good-answer totals for both assistants.

**Do not run `--prepare` between scoring and finalization.** It is intended for starting a fresh evaluation.

## 6. Commands executed and test results

Inspected the existing project files, verified that all 15 official questions match their expected-answer criteria, and checked the Git working tree.

Executed the complete offline suite:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Final actual output:

```text
Ran 50 tests in 0.787s

OK
```

| Test category | Result |
|---|---:|
| Existing automated tests | 41 passed |
| New evaluation tests | 9 passed |
| Total | **50 passed** |
| Failures | 0 |
| Errors | 0 |

Synthetic evaluation fixtures were confined to temporary directories.

## 7. Known limitations

- Actual performance metrics and answer quality remain pending your live runs and manual review.
- Existing result files omit runtime model identifiers and execution timestamps. File hashes identify result contents, while `--prepare` helps prevent accidental reuse of older runs.
- Recorded API latency excludes knowledge loading, retrieval and rate-limit waiting. Deterministic latency is measured locally.
- Failure detection covers structured validation and recognized error messages. Arbitrary failure text cannot always be distinguished from a legitimate answer.
- This is a fixed development benchmark with 15 questions. It does not establish unseen holdout performance.

The evaluation workflow is complete and ready for your manual execution.
