# Daily Brew | Coffee customer support

Daily Brew is a fictional direct-to-consumer coffee brand for the Gutbasket Associate Software Engineer take-home assignment. This local Streamlit demo implements **Part B**, a customer assistant for common questions, and **Part C**, an internal tool that brings orders, tickets and reply drafts together. All customer records are synthetic.

The optimized assistant cut estimated cost per 1,000 questions by **79.33%** on the development benchmark. It also missed two required details, scoring **13/15** against the baseline's **15/15**.

## Features and architecture

- **Brew Buddy** answers coffee questions using a curated knowledge base and handles clear order-status requests locally. It has no access to customer records.
- **Support Desk** finds order histories, filters open tickets, flags late shipments and multiple open tickets, and suggests editable replies.
- **Performance Analytics** displays the saved comparison and manual scoring evidence without running either assistant.

```text
app.py
├── views/buddy.py      → optimized.py → intent_router → local reply
│                                      ↳ retrieval → kb/ → llm_client → Gemini
├── views/desk.py       → order, ticket and reply services → SQLite
└── views/analytics.py  → saved evaluation artifacts

Offline analysis: results_*.json + criteria + manual scores → evaluate.py → report and summary
```

The customer and staff workflows share navigation only at the presentation level. Anyone running this demo can switch sections. Keep it local because there is no authentication or role enforcement.

## Quick start

Tested on Windows with Python **3.11.5** and its bundled SQLite **3.42.0**. [requirements.txt](requirements.txt) pins Streamlit **1.68.0**, Google Gemini SDK (`google-genai`) **3.9.0** and `python-dotenv` **1.2.4**. Install Git and Python 3.11 with the Windows launcher first.

From Windows CMD in a fresh directory, run

```cmd
git clone https://github.com/khushivaghela24/daily-brew-support-system
cd daily-brew-support-system
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m scripts.init_database
python -m streamlit run app.py
```

Open [http://127.0.0.1:8501](http://127.0.0.1:8501). The initializer builds the ignored `data/support.sqlite3` from the three committed CSVs. No data generation or evaluation run is needed.

**Optional Gemini setup.** Support Desk, Analytics and local order routing work without a key. For Gemini-backed questions, stop Streamlit with Ctrl+C. From the activated project directory, run the following only if you need a new local configuration.

```cmd
if not exist .env copy .env.example .env
notepad .env
```

Replace the `GEMINI_API_KEY` placeholder with your own key, keep `GEMINI_MODEL=gemini-3.1-flash-lite`, save and restart with `python -m streamlit run app.py`. Existing environment variables take precedence. Keep credentials private. Gemini requests send the question and selected context externally and may incur charges.

## Try the three sections

1. In **Brew Buddy**, ask “Where is my order?” The local reply requests an order number for support and uses zero LLM tokens. With credentials, try “How do I make cold brew at home?”
2. In **Support Desk**, use **Find orders** with phone `9876500011`, order ID `DB10231` or air waybill (AWB) `DL883201`. Each identifies the same customer and returns all their orders, newest first. Expect packed `DB10233` before shipped `DB10231`.
3. Under **Open tickets**, filter by ticket ID `T501`, edit the draft, then switch to `T510` and back. Each ticket keeps its own draft in the session. Try the channel, order status and alert filters. Reset or download a reply without sending it.
4. Open **Performance Analytics** and compare costs, latency and the omissions on Q09 and Q12. Navigation alone makes no Gemini requests.

## Project structure

```text
app.py, views/, .streamlit/      Streamlit navigation, sections and theme
baseline.py, optimized.py        Full-context and selective assistants
kb/                              16 JSON knowledge entries
services/                        Gemini, routing, retrieval, database and support logic
support_tool.py                  Command-line support interface
data/                            orders.csv, shipment_dates.csv, tickets.csv
scripts/                         Data generator, database initializer and LLM connection check
results_baseline.json            Original baseline answers and measurements
results_optimized.json           Original optimized answers and measurements
evaluate.py                      Validation, scoring aggregation and reporting
eval/                            questions.txt, expected.md, manual_scores.csv,
                                 summary.json and report.md
tests/                           Offline unittest suite
AGENTS.md, AI_NOTES.md, ai-logs/  Development instructions, review notes and session exports
```

## Part B · Baseline and optimization

The baseline sends all 16 entries with each question. The optimized version first checks for an unambiguous order-status request. A match returns a fixed response without a database lookup or Gemini call. Ambiguous and mixed requests continue to retrieval.

Retrieval normalizes text, assigns topic weights from keyword patterns, then adds bounded scores for shared topic and body terms. It breaks ties by entry ID and sends up to three matching entries. Unrecognized topics fall back to support guidance. Both paths that call Gemini use the same prompt template and shared client.

### Official performance results

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15) |
|---|---:|---:|---:|---:|---:|
| Baseline | 1165.00 | 39.53 | 32.3207 | 3.0627 | 15/15 |
| Mine (optimized) | 121.40 | 28.07 | 6.6799 | 2.6120 | 13/15 |

Input fell **89.58%**, billable output **29.01%**, estimated cost **79.33%** and average recorded latency **14.71%**. Local routing avoided **2** calls, reducing requests from **15 to 13**. For Gemini-backed answers alone, mean recorded latency was 3.0627 s versus 3.0138 s. The larger overall reduction includes the two local replies.

See the [report](eval/report.md), [summary and result hashes](eval/summary.json), [baseline responses](results_baseline.json), [optimized responses](results_optimized.json) and [manual scores](eval/manual_scores.csv).

### Evaluation methodology and limits

Both versions used the same [15 questions](eval/questions.txt), knowledge base and shared configuration for Gemini 3.1 Flash-Lite, temperature 1.0, one candidate and a 512-token output limit. The report assumes these settings because the result files omit runtime model overrides. [Expected answers](eval/expected.md) were defined before the official run. Each answer received a manual binary score.

All averages in the table include all 15 questions. Local replies use zero input and output tokens and include local routing time. API timing includes prompt formatting and service overhead, excluding knowledge loading, retrieval and rate-limit waits. It does not measure the full user experience.

This fixed development benchmark cannot establish performance on unseen questions. The optimized answer to **Q09** omitted the required **2–6 °C** refrigeration range. **Q12** omitted the **200 ml** bottle size. Both remain open completeness issues.

### Cost calculation

The saved report uses [standard uncached paid-tier pricing](https://ai.google.dev/gemini-api/docs/pricing) of USD 0.25 per million input tokens and USD 1.50 per million billable output tokens, with an [exchange-rate assumption](https://www.exchangerates.org.uk/USD-INR-exchange-rate-history-html) of INR 92.20 per USD. The reference date is 15 December 2026.

```text
Estimated INR cost per 1,000 questions =
((average input tokens × 0.25 + average billable output tokens × 1.50) / 1,000,000) × 1,000 × 92.20
```

Use unrounded averages. Billable output includes thinking tokens once. The estimate projects the same question mix at paid rates, excluding taxes, conversion fees and cache discounts. Actual API expenditure cannot be inferred from these estimates.

## Part C · Order support

The committed snapshot contains **1,000 orders**, **303 customers** and **242 tickets** (182 open and 60 closed). [The generator](scripts/generate_order_data.py) preserves the original four orders and two tickets and uses seed 10231 with a fixed default reference of 15 December 2026. [The initializer](scripts/init_database.py) imports orders, tickets and separate shipment dates into SQLite.

The ticket view uses the customer's latest order to suggest a packed, shipped, delivered or returned reply. Staff can check the full history before using it. Customers with more than one open ticket are flagged.

A shipment is delayed only while its status is shipped and **more than seven days** have elapsed since its known shipment time. Exactly seven days does not qualify. The original samples supplied creation dates only. Using creation time would include packing time and could trigger false alerts, so missing shipment times stay unknown. Counts change as time passes.

### Scaling to 100,000 orders

SQLite B-tree indexes support logarithmic key lookup. After locating a customer's first matching index entry, SQLite can walk adjacent entries in history order. Fetching and rendering many results still takes work proportional to the records returned.

| Lookup | Index and observed SQLite query plan on the demo data |
|---|---|
| Phone | The customer phone primary key supports an indexed search. |
| Order ID or AWB | SQLite uses a multi-index OR across the order primary key and unique AWB index. |
| Customer history | `history(customer_phone, created_at DESC, order_id DESC)` filters by phone and supplies newest-first order with a stable tie-breaker. |
| Open tickets | `ticket_status(status, customer_phone, ticket_id)` supports status filtering, customer counts and ordered queue access. Ticket ID also has a primary key. |

These are `EXPLAIN QUERY PLAN` observations on 1,000 orders. No 100,000-order benchmark was run here. The desk currently loads open tickets before UI pagination and reads orders for metrics. At larger volumes, push filters, counts and cursor pagination into SQL, then measure realistic workloads. Consider PostgreSQL if concurrent writes or several application servers require centralized access.

## Dubai expansion bonus · Proposal only

Share routing, support services and UI across markets. Resolve country and language before retrieval, then select a market-specific knowledge base, INR or AED price catalog, and configurable delivery and support policies. Restrict retrieval to that market. Support English and Arabic responses with right-to-left layout for Arabic. Maintain separate country and language evaluation sets to catch currency, policy and translation errors.

## Automated testing

From the project root in Windows CMD, run

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe -m pip check
```

All **73 tests** passed during local validation. The suite covers both assistants, Gemini error handling, retrieval, routing, evaluation calculations, SQLite imports, order search, alerts, ticket replies and Streamlit interactions. It uses mocks and temporary data for offline checks. The saved benchmark supplies the performance measurements. Avoid running the assistant scripts as batch jobs during review because they can call Gemini and replace results.

## Known limitations and next week

Questions are processed independently even when chat history is visible. Conversations and drafts are session-local. Keyword rules can miss paraphrases and mixed-language requests. The demo has synthetic data, unknown original shipment times, no production authentication and no live courier or messaging integration.

Priorities for another week would be to check required factual details before answering, add unseen questions and improve multilingual retrieval. For operational use, add authentication and role-based access, measure database pagination under load, then connect authorized order and support systems with explicit send controls. Introduce country configuration before expanding to another market.

## AI development transparency

[AGENTS.md](AGENTS.md) records project constraints. Codex assisted with implementation, debugging, tests and documentation. Developer review informed the interface and manual scoring informed the comparison. [AI_NOTES.md](AI_NOTES.md) distinguishes developer feedback from automated findings with links to the [session exports](ai-logs/).
