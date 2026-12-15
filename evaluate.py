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
    r"|^(?:missing|invalid|inconsistent) gemini\b|^no (?:response|answer)\b"
    r"|^missing usage metadata|^set gemini_api_key|^optimized evaluation failed"
    r"|^(?:api|llm|gemini)error\b|^request timed out\b",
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
