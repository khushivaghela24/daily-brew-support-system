"""Read the saved comparison without running the evaluation."""
import csv
import json
import math
from pathlib import Path

import streamlit as st

EVAL = Path(__file__).resolve().parents[1] / "eval"
MEASURES = {
    "Avg input tokens": "avg_input_tokens",
    "Avg billable output tokens": "avg_billable_output_tokens",
    "Est. INR / 1,000 questions": "estimated_cost_per_1000_inr",
    "Avg recorded latency (s)": "avg_latency_s",
}


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError
    return value


def comparison():
    data = json.loads((EVAL / "summary.json").read_text(encoding="utf-8"))
    rows = []
    for version in ("baseline", "optimized"):
        stats = data[version]
        good = stats["good_answers"]
        if stats["questions"] != 15 or type(good) is not int or not 0 <= good <= 15:
            raise ValueError
        row = {"Version": version.title(), "Good answers / 15": good}
        for label, key in MEASURES.items():
            value = number(stats[key])
            if value < 0:
                raise ValueError
            row[label] = value
        rows.append(row)
    changes = data["comparison"]
    savings = {
        "Input tokens": number(changes["input_reduction_pct"]),
        "Billable output": -number(changes["output_change_pct"]),
        "Estimated cost": number(changes["cost_reduction_pct"]),
        "Recorded latency": -number(changes["latency_change_pct"]),
    }
    return rows, savings, number(changes["avoided_llm_calls"])


def observations(good):
    st.subheader("Manual review", anchor=False)
    try:
        with (EVAL / "manual_scores.csv").open(encoding="utf-8-sig", newline="") as file:
            scores = list(csv.DictReader(file, strict=True))
        misses = [r for r in scores if r["optimized_score"] == "0"]
        if (len(scores) != 15 or len(misses) != 15 - good
                or any(not r["optimized_notes"] for r in misses)):
            raise ValueError
        for row in misses:
            with st.container(gap="xxsmall"):
                st.text(f"{row['question_id']}   {row['question']}")
                st.text(row["optimized_notes"])
    except (OSError, csv.Error, KeyError, ValueError, TypeError):
        st.warning("Manual scoring notes are missing or inconsistent.")


def chart(label, rows, digits):
    """Pair a zero-based bar with a readable value for each measured version."""
    maximum = max(row[label] for row in rows) or 1
    with st.container(border=True):
        st.markdown(f"**{label}**")
        for row in rows:
            value = row[label]
            # Only fixed version names and validated numbers enter this markup.
            st.html(f'<div class="measure {row["Version"]}">'
                    f'<span>{row["Version"]}</span><b>{value:,.{digits}f}</b>'
                    f'<div><i style="width:{value / maximum:.5%}"></i></div></div>')


def render():
    st.title("Performance Analytics", anchor=False)
    st.caption(":material/experiment: Brew Buddy · Saved evaluation on 15 questions")
    try:
        rows, savings, avoided = comparison()
    except (OSError, KeyError, TypeError, ValueError, OverflowError):
        st.warning("Cannot load the comparison. Check eval/summary.json.")
        return
    st.subheader("Reductions from baseline", anchor=False)
    icons = ("input", "output", "currency_rupee", "timer")
    with st.container(key="reductions"):
        for icon, (label, value) in zip(icons, savings.items()):
            st.metric(f":material/{icon}: {label}", f"{value:.2f}%", border=True)
    st.success(f"**{avoided} LLM calls avoided** through local order-status replies.",
               icon=":material/call_split:")
    st.subheader("Evaluation comparison", anchor=False)
    table = []
    for row in rows:
        formatted = dict(row)
        for label, key in MEASURES.items():
            digits = 2 if "tokens" in key else 4
            formatted[label] = f"{row[label]:.{digits}f}"
        table.append(formatted)
    st.table(table)
    st.caption("Each bar starts at zero. Scales are independent across measures.")
    with st.container(key="charts"):
        for label, key in MEASURES.items():
            chart(label, rows, 2 if "tokens" in key else 4)
    with st.container(key="quality"):
        baseline, optimized = (row["Good answers / 15"] for row in rows)
        st.markdown(f"**Good answers** · Baseline **{baseline}/15** · "
                    f"Optimized **{optimized}/15**")
        observations(optimized)
    st.subheader("Measurement notes", anchor=False)
    st.caption("Recorded latency covers the LLM call or local routing. "
               "It excludes knowledge retrieval and interface time.")
    st.caption("Paid-tier costs project measured token usage to 1,000 questions "
               "using the evaluation's rates. They do not show actual API spending.")
