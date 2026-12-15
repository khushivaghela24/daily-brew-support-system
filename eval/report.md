# Brew Buddy comparison

Run SHA-256 · d1c837a9d45807d779b86b57ae814c6f61db6b6eb078fe0819b2ee3eaa15d042

Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15)
--- | ---: | ---: | ---: | ---: | ---:
Baseline | 1165.00 | 39.53 | 32.3207 | 3.0627 | 15
Mine | 121.40 | 28.07 | 6.6799 | 2.6120 | 13

Version | Questions | Input tokens | Billable output tokens | LLM calls | Local replies | Avg API-backed latency (s) | Est. INR for run
--- | ---: | ---: | ---: | ---: | ---: | ---: | ---:
Baseline | 15 | 17475 | 593 | 15 | 0 | 3.0627 | 0.484811
Mine | 15 | 1821 | 421 | 13 | 2 | 3.0138 | 0.100198

## Mine relative to Baseline

- Input reduction 89.58%
- Output change -29.01%
- Cost reduction 79.33%
- Latency change -14.71%
- LLM request reduction 13.33%
- Avoided LLM calls 2

Positive reductions mean savings. Positive changes mean increases.
A zero baseline makes a percentage undefined. Manual totals require all 30 scores
using [the fixed criteria](expected.md).

## Assumptions and limitations

Assumed gemini-3.1-flash-lite, temperature 1.0, one candidate, 512 maximum output tokens. Files omit runtime model overrides. This fixed development benchmark does not measure unseen holdout performance.
The run ID identifies file contents. It cannot establish when the assistants ran.

All averages use 15 questions including zero-token local replies, except the
API-backed latency mean, which uses LLM calls only. Both API timers include prompt
formatting and service overhead, exclude KB loading/retrieval and rate-limit
waiting, and record seconds rounded to hundredths. Local routing is timed locally.
These timings do not measure full end-to-end latency.

Estimated standard paid-tier INR per 1,000 questions on 15 December 2026

    ((avg_input_tokens * 0.25 + avg_output_tokens * 1.50) / 1,000,000) * 1,000 * 92.20

[Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) assumes USD per million tokens,
standard uncached rates for all input and billable output including thinking once.
[Exchange-rate assumption](https://www.exchangerates.org.uk/USD-INR-exchange-rate-history-html)
uses INR 92.20 per USD. Taxes, conversion fees and cache discounts are excluded.
Estimates do not establish actual billing or free-tier spending.
