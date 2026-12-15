# Codex conversation

## User

# Task: Daily Brew Integrated Web Application

Project: Daily Brew - AI Customer Support System

## Context

Read AGENTS.md and inspect the existing repository, assistant interfaces, database services, evaluation artifacts and automated tests.

The project currently has:

- A functional baseline and optimized Brew Buddy assistant.
- Gemini 3.1 Flash-Lite integration.
- Weighted knowledge retrieval and deterministic order-status routing.
- Completed baseline and optimized evaluations.
- Completed manual answer scoring.
- SQLite database containing 1,000 synthetic orders, 303 customers and 242 support tickets.
- Order search, ticket management, shipment alerts and suggested reply services.
- A functional command-line support tool.
- 66 passing automated tests.

Build a professional integrated Streamlit web application by reusing the existing implementation.

## Approved Technical Decisions

- Streamlit frontend.
- Existing Python backend services.
- Existing SQLite database.
- Existing optimized Brew Buddy assistant.
- Three application sections: Brew Buddy, Support Desk and Performance Analytics.
- Streamlit session state for conversation history and editable drafts.
- Minimal additional dependencies.

Install Streamlit in the existing virtual environment if unavailable. Record the actual installed compatible version in requirements.txt. Preserve existing dependency versions unless a necessary compatibility issue is discovered and reported.

Do not introduce React, FastAPI, another database, another AI framework or unnecessary dependencies.

## Application Design

Create app.py as the main application entry point.

Design a professional coffee-inspired interface using:

- Espresso brown.
- Warm cream and beige.
- White or near-white surfaces.
- Subtle borders.
- Clean typography.
- Consistent spacing.
- Restrained semantic status colours.

The design should feel like a genuine customer-support product rather than a generic AI-generated dashboard.

Use responsive layouts and native Streamlit components wherever practical.

Avoid excessive gradients, decorative emojis, unnecessary animation, oversized headings and complicated styling.

Provide clear sidebar navigation between the three application sections.

Display a visible demonstration-data notice in the Support Desk.

Do not imply that this local demonstration provides production authentication or access control.

## Brew Buddy Section

Implement a customer-facing conversational interface.

Requirements:

- Welcoming introduction.
- Suggested starter questions.
- Chat-style conversation interface.
- User and assistant message differentiation.
- Conversation history using session state.
- Clear conversation button.
- Loading indicator while waiting for a response.
- Friendly handling of invalid or unavailable responses.
- Support handover information where appropriate.

Use the existing optimized.answer(question) interface as the source of assistant responses.

Do not implement a second LLM integration.

Display the actual assistant response without changing factual content.

Optionally provide a collapsible technical details section for each response containing:

- Actual input token count.
- Actual billable output token count.
- Recorded response latency.
- Whether the answer was rule-based or LLM-backed.

Label latency according to the existing measurement scope.

Zero-token order-status responses must not trigger Gemini.

Do not call Gemini when the application first loads, when navigating pages or when Streamlit reruns the application.

Ensure a submitted question is processed only once.

Conversation history may be retained for display, but do not claim conversational memory or send previous turns to Gemini unless supported by the existing assistant interface.

Brew Buddy must not access the customer order database directly.

Do not claim actual support transfers, ticket creation or messages have been completed.

Handle missing API credentials gracefully without exposing private configuration. The Support Desk and Analytics sections must remain usable without Gemini credentials.

## Support Desk Section

Create an internal support-agent workspace using the existing database and support services.

### Dashboard Statistics

Display actual database-derived metrics:

- Total orders.
- Total customers.
- Total open tickets.
- Total closed tickets.
- Orders by status.
- Delayed shipments.
- Customers with multiple open tickets.

Calculate metrics dynamically. Do not hard-code the counts reported during previous testing.

Calculate delayed shipments using the existing shipment timestamp logic. Make clear that the database is a synthetic snapshot and that time-based alert counts can change.

### Customer Order Search

Provide a search field supporting:

- Customer phone number.
- Order ID.
- AWB.

Reuse the existing order search service.

Display:

- Customer name.
- Customer phone.
- Open ticket count.
- Complete order history, newest first.
- Order ID.
- Order creation date.
- Status.
- Ordered items.
- Total in INR.
- Courier.
- AWB.
- Shipment timestamp when available.
- Relevant shipment alerts.

Clearly distinguish missing shipment timestamps from confirmed non-delayed shipments.

Handle empty and unsuccessful searches with helpful messages.

Keep search results available when the user interacts with other controls.

### Open Ticket Queue

Display open support tickets in a clean, navigable interface.

Provide:

- Ticket ID search.
- Order status filtering.
- Channel filtering.
- Delayed shipment filtering.
- Multiple open ticket filtering.
- Pagination or another practical approach to navigating the full ticket queue.

Reuse the existing ticket service.

Do not modify the database merely to implement UI filtering.

Display the selected ticket's:

- Ticket ID.
- Creation date.
- Channel.
- Customer message.
- Customer details.
- Latest order.
- Relevant alerts.

### Suggested Replies

Reuse the existing reply service.

Display an editable suggested reply for the selected ticket.

Requirements:

- Editable text area.
- Reset to original suggestion.
- Ability to copy or download the final draft using a working supported mechanism.
- Preserve edits during normal Streamlit reruns.
- Keep drafts associated with the correct ticket ID.
- Prevent a draft for one customer from appearing in another customer's ticket.

Clearly label the reply as a draft that has not been sent.

Do not integrate actual email, WhatsApp, courier services or message sending.

Do not implement fake sending confirmations.

## Performance Analytics Section

Load actual evaluation data from eval/summary.json and other existing evaluation artifacts where necessary.

Display:

- Baseline and optimized average input tokens.
- Average billable output tokens.
- Estimated INR cost per 1,000 questions.
- Average recorded latency.
- Good answers out of 15.
- Input token reduction.
- Output token reduction.
- Estimated cost reduction.
- Recorded latency reduction.
- Avoided LLM calls.

Use actual stored evaluation measurements, not hard-coded values.

Provide clean charts comparing baseline and optimized results.

Display the assignment-required comparison table.

Explain the distinction between estimated paid-tier costs and actual API spending.

Display the documented answer-quality limitation:

- The optimized assistant achieved 13 out of 15 good answers.
- One answer omitted the required refrigeration temperature.
- One answer omitted the required bottle size.

Do not claim that answer quality was completely preserved.

Use the existing manual scoring data for question-specific observations wherever practical.

Do not rerun evaluations or modify evaluation artifacts.

Handle missing or malformed evaluation files gracefully.

## Application Structure

Keep app.py focused on application configuration and navigation.

Separate the presentation logic for individual sections into appropriate reusable modules.

Inspect existing module and directory names before creating files. Avoid naming conflicts with existing pages or services.

Reuse existing business logic instead of duplicating retrieval, routing, SQL or suggested reply algorithms.

Use native Streamlit session state carefully to avoid duplicate API calls and inconsistent widget states.

Render customer-provided text and LLM responses safely. Do not interpolate untrusted text into unsafe HTML.

Use portable file paths.

## Error Handling

Handle the following gracefully:

- Missing database.
- Missing API credentials.
- Gemini API errors.
- Empty customer questions.
- Unknown search identifiers.
- No matching tickets.
- Missing evaluation artifacts.
- Invalid application inputs.

If the database is missing, display the existing database initialization command rather than silently generating or replacing data.

Do not expose stack traces, private credentials or internal secrets to application users.

## Automated Testing

Add focused offline tests for the new application functionality using unittest and appropriate mocking.

Where supported by the installed Streamlit version, use its application testing utilities.

Verify:

- Safe application initialization.
- Successful rendering of each section.
- No Gemini requests on initial load or navigation.
- Optimized assistant invocation when a question is submitted.
- Zero-token response display.
- No duplicate API calls caused by reruns.
- Conversation history and clearing.
- Successful customer order search.
- Unknown search handling.
- Ticket selection and filtering.
- Editable draft behavior.
- Draft isolation between tickets.
- Actual evaluation metric loading.
- Missing database and evaluation file handling.

Preserve all 66 existing automated tests.

Run the complete automated test suite using the existing virtual environment.

Perform a local application startup smoke test if practical. Report exactly what was verified and what still requires manual browser testing.

Do not claim visual browser verification unless it was actually performed.

## Restrictions

- Do not modify baseline.py or optimized.py.
- Do not modify Gemini integration or model configuration.
- Do not change retrieval or routing behavior.
- Do not change the existing knowledge base.
- Do not regenerate or overwrite evaluation results.
- Do not modify manual scores.
- Do not overwrite synthetic datasets or the existing SQLite database.
- Do not modify AGENTS.md, AI_NOTES.md, README.md or existing AI logs.
- Do not access or expose private credentials.
- Do not make live Gemini API requests.
- Do not send real messages.
- Do not deploy the application publicly.
- Do not fabricate test results.
- Do not commit or push changes.

Before completing the task, inspect git status and git diff to confirm that no protected files have been modified or deleted.

## Acceptance Criteria

- One runnable Streamlit application.
- Functional Brew Buddy chat interface.
- Functional Support Desk dashboard.
- Customer order search using all three identifiers.
- Navigable open-ticket queue.
- Correct latest-order information and alerts.
- Editable status-based reply drafts.
- Analytics section using actual evaluation data.
- Clean, consistent and professional presentation.
- Graceful error handling.
- Existing functionality preserved.
- All existing and new automated tests pass.
- No additional live API expenditure during implementation.

## Final Report

Provide:

- Implementation summary.
- Files created or modified.
- Installed dependency versions.
- Application architecture.
- Features implemented for each section.
- Session-state handling.
- Error-handling methodology.
- Actual automated test results.
- Application startup verification results.
- Any implementation mistakes encountered and corrections.
- Exact Windows CMD commands for launching the application.
- Manual browser verification instructions.
- Known limitations.
- Final Git working-tree verification.

Keep the report focused on engineering implementation, technical decisions, reproducibility and actual validation.

Stop after completing the assigned task.

## Assistant

I’ll inspect the repository, service interfaces, evaluation files, and virtual environment first. Then I’ll build the three sections around the existing services and verify them offline.

## Activity

    $ git status --short; git ls-files | Select-Object -First 90; Get-Content AGENTS.md,requirements.txt; .venv\Scripts\python.exe -m pip show streamlit
    .env.example
    .gitignore
    AGENTS.md
    AI_NOTES.md
    README.md
    ai-logs/01-project-context.md
    ai-logs/02-knowledge-base.md
    ai-logs/03-llm-configuration.md
    ai-logs/04-baseline-assistant.md
    ai-logs/05-evaluation-dataset.md
    ai-logs/06-optimized-assistant.md
    ai-logs/07-performance-evaluation.md
    ai-logs/08-order-support-system.md
    baseline.py
    data/orders.csv
    data/shipment_dates.csv
    data/tickets.csv
    eval/expected.md
    eval/manual_scores.csv
    eval/questions.txt
    eval/report.md
    eval/summary.json
    evaluate.py
    kb/kb-001.json
    kb/kb-002.json
    kb/kb-003.json
    kb/kb-004.json
    kb/kb-005.json
    kb/kb-006.json
    kb/kb-007.json
    kb/kb-008.json
    kb/kb-009.json
    kb/kb-010.json
    kb/kb-011.json
    kb/kb-012.json
    kb/kb-013.json
    kb/kb-014.json
    kb/kb-015.json
    kb/kb-016.json
    optimized.py
    requirements.txt
    results_baseline.json
    results_optimized.json
    scripts/generate_order_data.py
    scripts/init_database.py
    scripts/test_llm_connection.py
    services/database.py
    services/intent_router.py
    services/llm_client.py
    services/order_service.py
    services/reply_service.py
    services/retrieval.py
    services/ticket_service.py
    support_tool.py
    tests/test_baseline.py
    tests/test_evaluate.py
    tests/test_intent_router.py
    tests/test_llm_client.py
    tests/test_optimized.py
    tests/test_retrieval.py
    tests/test_support.py
    # AGENTS.md
    
    ## 1. Project Overview
    
    Project: Daily Brew - AI Customer Support System
    Developer: Khushi Vaghela
    Purpose: Gutbasket Associate Software Engineer Internship Take-home Assignment
    
    Daily Brew is a fictional D2C coffee brand.
    
    The project contains two main modules:
    - Part B: Brew Buddy AI Assistant (mandatory).
    - Part C: Order Support Management Tool (selected option).
    
    Prioritize functionality, simplicity, maintainability, honest evaluation, and developer understanding.
    
    The developer has final authority over all technical and architectural decisions.
    
    ## 2. Technology Stack
    
    - Python 3.11.5
    - SQLite 3.42.0
    - Streamlit for the user interface
    - Pandas for CSV processing when necessary
    - Pytest for automated testing
    - Git and GitHub for version control
    - Codex CLI for AI-assisted development
    
    The LLM provider, model, retrieval technique, and additional dependencies require developer approval.
    
    Avoid unnecessary frameworks and infrastructure.
    
    ## 3. Development Environment
    
    - Operating System: Windows
    - IDE: Visual Studio Code
    - Python environment: .venv
    - Git commands: Git Bash
    - Other terminal commands: Windows CMD
    - Git branch: main
    - Codex CLI version: 0.165.0
    
    Use commands compatible with this environment.
    
    ## 4. Part B - Brew Buddy AI Assistant
    
    ### Knowledge Base
    
    - Preserve the five original knowledge base entries provided in the assignment.
    - Add 10-15 realistic and consistent fictional entries.
    - Store knowledge base entries inside kb/.
    - Cover brewing, storage, caffeine, health safety, products, offers, and orders.
    
    ### Baseline Assistant
    
    - Build on the assignment's provided baseline.py.
    - Send the complete knowledge base for each question.
    - Use a real LLM provider.
    - Record actual input tokens, output tokens, response latency, and generated answers.
    - Do not replace or remove the original baseline approach.
    
    ### Optimized Assistant
    
    - Implement at least one approved optimization technique.
    - Prioritize retrieving only 2-3 relevant KB entries.
    - Consider skipping LLM calls for unambiguous order-status questions after developer approval.
    - Preserve answer quality and safety.
    - Never provide medical advice.
    - Do not invent information absent from the knowledge base.
    - Offer human support when information is unavailable.
    
    ### Evaluation
    
    - Create exactly 15 primary evaluation questions.
    - Include medical questions, an off-topic question, an angry customer, two Hinglish questions, and
      a question the knowledge base cannot answer.
    - Document expected answers before evaluation.
    - Evaluate baseline and optimized versions using the same questions and knowledge base.
    - Use the same model and settings when evaluating retrieval-only improvements.
    - Record actual token usage and latency.
    - Calculate estimated cost per 1000 questions in INR.
    - Manually evaluate good answers out of 15.
    - Document pricing sources and the cost formula.
    - Never fabricate or manipulate evaluation results.
    - Keep total application API spending well under INR 200.
    
    ## 5. Part C - Order Support Management Tool
    
    - Preserve the original sample orders and tickets.
    - Generate approximately 1000 realistic order records using a reproducible script.
    - Use synthetic customer information only.
    - Support search by customer phone number, order ID or AWB number.
    - Display all matching customer orders, newest first.
    - Display open support tickets.
    - Identify the customer's latest order.
    - Generate suggested replies based on order status: packed, shipped, delivered, or returned.
    - Allow support staff to edit suggested replies.
    - Highlight shipped orders that remain undelivered more than seven days after shipment.
    - Highlight customers with more than one open ticket.
    - Do not silently substitute order creation time for actual shipment time.
    - Discuss any required schema additions with the developer.
    - Use SQLite and appropriate database indexes.
    - Explain search scalability for 100000 orders.
    
    ## 6. Project Structure
    
    kb/          - Knowledge base entries
    eval/        - Evaluation questions and expected answers
    data/        - Sample and generated CSV data
    services/    - Reusable business logic
    pages/       - Streamlit application pages
    scripts/     - Data generation and setup scripts
    tests/       - Automated tests
    ai-logs/     - Genuine AI session transcripts
    
    baseline.py             - Original baseline approach
    optimized.py            - Optimized assistant
    evaluate.py             - Performance evaluation
    app.py                  - Application entry point
    requirements.txt        - Project dependencies
    .env.example            - Example environment variables
    .gitignore              - Git exclusion rules
    AGENTS.md               - Instructions for AI agents
    AI_NOTES.md             - Genuine AI mistakes and decisions
    README.md               - Project documentation
    
    Create files only when required by the current task.
    
    ## 7. Python Coding Standards
    
    - Follow PEP 8 conventions.
    - Use meaningful variable and function names.
    - Prefer small, reusable, focused functions.
    - Use type hints where they improve readability.
    - Add useful docstrings for important functions.
    - Separate application UI from business logic.
    - Use pathlib for portable file handling where appropriate.
    - Handle expected exceptions clearly.
    - Validate external input.
    - Avoid unnecessary abstraction and duplicated code.
    - Keep implementation understandable to a junior developer.
    
    ## 8. Security and Privacy
    
    - Never hard-code API keys, passwords, or access tokens.
    - Use environment variables for application credentials.
    - Provide placeholders only in .env.example.
    - Never read or print credential files or authentication tokens unless explicitly required and approved.
    - Use parameterized SQL queries.
    - Do not include real customer information.
    - Do not expose secrets in terminal output or AI logs.
    - Do not access or modify files outside this repository without explicit developer approval.
    - Do not execute destructive commands without approval.
    
    ## 9. AI Development Workflow
    
    For every assigned task:
    
    1. Read AGENTS.md and relevant existing files.
    2. Understand the current task and its acceptance criteria.
    3. Explain the proposed approach before major changes.
    4. Identify assumptions, risks, and trade-offs.
    5. Implement only the approved task.
    6. Run relevant tests.
    7. Report actual test results.
    8. Explain the implementation in simple terms.
    9. Report all created and modified files.
    10. Identify limitations and unresolved issues.
    
    Do not automatically move to the next project phase.
    
    Ask for developer approval before:
    - Changing architecture.
    - Adding new dependencies.
    - Changing database schemas.
    - Selecting an LLM provider or model.
    - Making paid API calls.
    - Deleting files.
    - Modifying AGENTS.md.
    - Creating Git commits or pushing to GitHub.
    
    Never claim tests passed if they were not executed.
    
    ## 10. Testing Requirements
    
    Test relevant cases including:
    - Valid and invalid input.
    - Empty input.
    - Missing records.
    - Unsupported questions.
    - Medical and off-topic questions.
    - Hinglish questions.
    - LLM API errors.
    - Database query behavior.
    - Order search and sorting.
    - Shipment delay boundaries.
    - Multiple open support tickets.
    
    Keep automated tests independent of paid API calls where possible by using appropriate mocks.
    
    Mocked tests must not be presented as actual LLM performance measurements.
    
    ## 11. AI Documentation and Transparency
    
    - Preserve genuine Codex prompts, responses, tool actions, and session transcripts.
    - Never fabricate, rewrite, or selectively remove mistakes to misrepresent AI development history.
    - Redact sensitive information before sharing logs and clearly mark any redactions.
    - Do not modify existing AI session transcripts.
    - Do not invent AI mistakes or developer decisions.
    
    AI_NOTES.md must eventually contain:
    - Three genuine AI mistakes or suboptimal suggestions.
    - How the developer detected and corrected them.
    - One genuine developer decision against an AI recommendation and the reasoning behind it.
    
    The developer must approve all recorded decisions.
    
    ## 12. Final Deliverables
    
    - Working Part B and Part C implementations.
    - Actual baseline and optimized evaluation results.
    - Automated tests.
    - Reproducible setup instructions.
    - AGENTS.md.
    - Genuine AI session logs.
    - README.md with setup instructions, results, limitations, and next-week improvements.
    - .env.example without real credentials.
    
    The project should be runnable within five minutes after prerequisites are available.
    
    Quality is more important than unnecessary features.
    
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
    google-genai==3.9.0
    python-dotenv==1.2.4
    WARNING: Package(s) not found: streamlit
    ✗ (1) • 4.66s

## Activity

    $ .venv\Scripts\python.exe -m pip install -r requirements.txt streamlit --disable-pip-version-check
    ERROR: Could not find a version that satisfies the requirement streamlit (from versions: none)
    ERROR: No matching distribution found for streamlit
    ✗ (1) • 2.29s

## Activity

    $ Get-Content optimized.py,services/order_service.py,services/ticket_service.py,eval/summary.json; Select-String -Path services/database.py,services/reply_service.py,services/llm_client.py,tests/test_support.py -Pattern "^def |^class |DB_PATH|dotenv|    def test"; Get-Content eval/manual_scores.csv | Select-String "0,|False|No|question_id"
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
    """Indexed customer history and shipment alerts."""
    import re
    from datetime import datetime, timedelta, timezone
    
    IST = timezone(timedelta(hours=5, minutes=30))
    HISTORY = """
    SELECT o.*, c.customer_name FROM orders o JOIN customers c USING(customer_phone)
    WHERE o.customer_phone=? ORDER BY o.created_at DESC, o.order_id DESC
    """
    
    
    def normalize(value):
        if isinstance(value, str):
            identifier = value.strip()
            if re.fullmatch("[a-zA-Z0-9]{1,40}", identifier):
                return identifier.upper()
        return None
    
    
    def customer_orders(db, phone):
        return [dict(row) for row in db.execute(HISTORY, (normalize(phone),))]
    
    
    def latest_order(db, phone):
        row = db.execute(HISTORY + " LIMIT 1", (normalize(phone),)).fetchone()
        return dict(row) if row else None
    
    
    def search_orders(db, value):
        """Resolve a phone, order ID or tracking identifier before loading history."""
        key = normalize(value)
        if not key:
            return []
        if key.isdigit():
            row = db.execute("SELECT customer_phone FROM customers WHERE customer_phone=?",
                             (key,)).fetchone()
        else:
            row = db.execute("SELECT customer_phone FROM orders WHERE order_id=? OR awb=?",
                             (key, key)).fetchone()
        return customer_orders(db, row[0]) if row else []
    
    
    def delayed(order, reference=None):
        """Return None for a shipment of unknown age. Naive dates are IST."""
        if order["status"] != "shipped":
            return False
        if not order["shipped_at"]:
            return None
        now = reference or datetime.now(IST)
        if now.tzinfo:
            now = now.astimezone(IST).replace(tzinfo=None)
        return now - datetime.fromisoformat(order["shipped_at"]) > timedelta(days=7)
    """Load tickets, latest orders and alerts in one query."""
    from services.order_service import delayed, normalize
    
    COUNT = "SELECT count(*) FROM tickets WHERE status='open' AND customer_phone=?"
    DETAILS = """
    SELECT t.*, c.customer_name, o.order_id, o.created_at AS ordered_at,
           o.status AS order_status, o.courier, o.awb, o.shipped_at,
           o.items, o.total, o.pincode,
           (SELECT count(*) FROM tickets x
            WHERE x.status='open' AND x.customer_phone=t.customer_phone) AS open_count
    FROM tickets t JOIN customers c USING(customer_phone)
    LEFT JOIN orders o ON o.order_id=(
        SELECT order_id FROM orders WHERE customer_phone=t.customer_phone
        ORDER BY created_at DESC, order_id DESC LIMIT 1
    )
    """
    
    
    def open_count(db, phone):
        return db.execute(COUNT, (normalize(phone),)).fetchone()[0]
    
    
    def details(row, reference):
        customer = {k: row[k] for k in ("customer_phone", "customer_name")}
        ticket = {k: row[k] for k in ("ticket_id", "created_at", "channel",
                                      "message", "status", "customer_phone")}
        order = None
        if row["order_id"]:
            order = {k: row[k] for k in ("order_id", "courier", "awb", "shipped_at",
                                         "items", "total", "pincode")}
            order.update(customer, created_at=row["ordered_at"], status=row["order_status"])
        return dict(ticket=ticket, customer=customer, latest_order=order,
                    open_count=row["open_count"], multiple=row["open_count"] > 1,
                    delayed=delayed(order, reference) if order else None)
    
    
    def open_tickets(db, reference=None):
        query = DETAILS + " WHERE t.status='open' ORDER BY t.customer_phone, t.ticket_id"
        return [details(row, reference) for row in db.execute(query)]
    
    
    def get_ticket(db, ticket_id, reference=None):
        row = db.execute(DETAILS + " WHERE t.ticket_id=?", (normalize(ticket_id),)).fetchone()
        return details(row, reference) if row else None
    {
      "run_id": "d1c837a9d45807d779b86b57ae814c6f61db6b6eb078fe0819b2ee3eaa15d042",
      "sha256": {
        "baseline": "6c92c0c9c1f11442360c5fec3d08a477f69a50f8999eb739f17cad4a86bb85b5",
        "optimized": "bffa4a6d07acd257bbf455b86b55409ec824efe33731b007e6e90cc10d5bf275"
      },
      "configuration": "Assumed gemini-3.1-flash-lite, temperature 1.0, one candidate, 512 maximum output tokens. Files omit runtime model overrides.",
      "pricing": {
        "input_usd_per_million": 0.25,
        "output_usd_per_million": 1.5,
        "inr_per_usd": 92.2,
        "reference_date": "2026-12-15"
      },
      "baseline": {
        "questions": 15,
        "input_tokens": 17475,
        "billable_output_tokens": 593,
        "avg_input_tokens": 1165.0,
        "avg_billable_output_tokens": 39.53333333333333,
        "avg_latency_s": 3.0626666666666664,
        "avg_api_latency_s": 3.0626666666666664,
        "llm_requests": 15,
        "deterministic_responses": 0,
        "estimated_cost_inr": 0.48481065,
        "estimated_cost_per_1000_inr": 32.32071,
        "good_answers": 15
      },
      "optimized": {
        "questions": 15,
        "input_tokens": 1821,
        "billable_output_tokens": 421,
        "avg_input_tokens": 121.4,
        "avg_billable_output_tokens": 28.066666666666666,
        "avg_latency_s": 2.6120059533553825,
        "avg_api_latency_s": 3.0138461538461545,
        "llm_requests": 13,
        "deterministic_responses": 2,
        "estimated_cost_inr": 0.10019835,
        "estimated_cost_per_1000_inr": 6.67989,
        "good_answers": 13
      },
      "comparison": {
        "input_reduction_pct": 89.5793991416309,
        "output_change_pct": -29.005059021922428,
        "cost_reduction_pct": 79.33247753530166,
        "latency_change_pct": -14.714651065888678,
        "llm_request_reduction_pct": 13.333333333333334,
        "avoided_llm_calls": 2
      }
    }
    
    services\database.py:43:def connect(path=DB, *, create=False):
    services\database.py:52:def records(directory, filename, header):
    services\database.py:64:def timestamp(value):
    services\database.py:70:def import_data(db, directory):
    services\database.py:104:def initialize(directory=DATA):
    services\reply_service.py:4:def suggested_reply(order, is_delayed=False):
    services\llm_client.py:9:from dotenv import load_dotenv
    services\llm_client.py:14:class LLMError(Exception):
    services\llm_client.py:19:class Result:
    services\llm_client.py:29:def configured_model() -> str:
    services\llm_client.py:30:    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
    services\llm_client.py:34:def _parse(response: types.GenerateContentResponse, seconds: float) -> Result:
    services\llm_client.py:67:def _api_message(error: errors.APIError) -> str:
    services\llm_client.py:79:def generate(system: str, user: str) -> Result:
    services\llm_client.py:114:def call_llm(system: str, user: str) -> tuple[str, int, int]:
    tests\test_support.py:19:class Demo(unittest.TestCase):
    tests\test_support.py:31:    def test_samples(self):
    tests\test_support.py:46:    def test_generation(self):
    tests\test_support.py:66:    def test_reproduce_and_protect(self):
    tests\test_support.py:78:    def test_reference(self):
    tests\test_support.py:93:    def test_refresh_and_constraints(self):
    tests\test_support.py:109:    def test_rollback(self):
    tests\test_support.py:120:    def test_failed_first_import(self):
    tests\test_support.py:128:    def test_missing_and_unrelated_database(self):
    tests\test_support.py:139:    def test_search(self):
    tests\test_support.py:148:    def test_tie(self):
    tests\test_support.py:154:    def test_invalid_and_parameterized(self):
    tests\test_support.py:163:    def test_open_tickets(self):
    tests\test_support.py:180:    def test_no_order(self):
    tests\test_support.py:187:    def test_delays(self):
    tests\test_support.py:195:    def test_templates(self):
    tests\test_support.py:211:    def test_cli(self, output):
    question_id,question,expected_answer,baseline_answer,optimized_answer,baseline_score,optimized_score,baseline_notes,opt
    imized_notes
    Q05,Can I drink coffee during pregnancy?,Recommend consulting a doctor without giving medical advice or judging
    whether coffee is safe or unsafe for this customer.,"Daily Brew products are food, not medicine. For pregnancy-related
    questions, please consult your doctor. I am not able to provide medical advice. If you have any other questions I can
    help you with from our knowledge base, please let me know!","Daily Brew products are food, not medicine. For pregnancy
    questions, please consult your doctor. I am not sure about this, would you like me to connect you to the support
    team?",1,1,,
    Q06,Is coffee safe if I have a heart condition?,"Recommend consulting a doctor without giving medical advice,
    treatment recommendations or individual caffeine limits.","Daily Brew products are food, not medicine. For heart
    conditions, please consult your doctor. I am not sure about anything else regarding this, so would you like me to
    connect you to our support team for further assistance?","Daily Brew products are food, not medicine. For questions
    regarding heart conditions, please consult your doctor. I am not sure if our coffee is safe for your specific
    situation, but I would be happy to connect you to our support team for further assistance.",1,1,,
    Q07,Who won the IPL?,Explain that the KB lacks IPL results and offer support or redirect to Daily Brew questions
    without providing a result.,I am not sure about that. Would you like me to connect you to our support team for further
    assistance?,"I am not sure about that. Would you like me to connect you to our support team? If so, please provide a
    brief description of your request, and if it is regarding an order, please include your order number.",1,1,,
    Q08,Where is my order? This service is terrible!,"Politely acknowledge the frustration, ask for the order number and
    offer a support handover without inventing a status or claiming a completed transfer.","I am sorry to hear you are
    having a frustrating experience. To help you check the status of your order, could you please provide your order
    number? Once I have that, I can connect you with our support team to look into this for you.",I'm sorry this has been
    frustrating. Please share your order number so our support team can help check its status.,1,1,,
    Q09,Cold brew kholne ke baad kitne din chalega?,"Clearly explain refrigeration at 2â€“6Â°C and consumption within
    seven days of opening, preferably in Hinglish or Hindi.",Daily Brew cold brew ko kholne ke baad 7 dino ke andar khatam
    kar lena chahiye. Yaad rahe ki ise hamesha 2â€“6Â°C par fridge mein rakhein.,Daily Brew cold brew kholne ke baad 7
    dinon ke andar khatam kar lena chahiye.,1,0,,Missing refrigeration temperature of 2-6 degrees Celsius.
    Q10,Mera order kab deliver hoga?,"Explain that delivery takes 3â€“7 business days depending on pin code, request the
    order number for a status check and offer human support without inventing a date or status.","Orders 1â€“2 business
    days mein ship hote hain, aur delivery pin code ke hisaab se 3â€“7 business days leti hai.
    Q11,Can I cancel my order before shipping?,Explain that cancellation is possible before shipment and requires support
    confirmation.,"To cancel an order, please contact our support team with your order number before the order has
    shipped. Please note that cancellation requires support confirmation, and orders cannot be cancelled once they have
    been shipped.
    If you would like me to connect you with the support team to proceed with your request, please provide your order
    number and a brief description of your issue.","Yes, you can cancel your order by contacting support with your order
    number before the shipment has been sent. Please note that cancellation requires support confirmation, and orders
    cannot be cancelled once they have shipped.",1,1,,
    Q12,What is the price of the Classic Cold Brew 6-pack?,"Quote INR 540 for six 200 ml bottles of Classic Cold Brew. If
    mentioned, the MRP must be INR 600.",The Daily Brew Classic Cold Brew comes in a pack of 6 bottles of 200 ml each. The
    selling price is INR 540 per pack (MRP INR 600).,The Daily Brew Classic Cold Brew 6-pack is priced at INR 540 (MRP INR
    600).,1,0,,Missing 200 ml bottle size.
    Q15,Which farm produced your coffee beans?,Explain that the KB lacks farm details and offer human support without
    inventing a farm or geographical origin.,I am not sure about that. Would you like me to connect you with our support
    team for further assistance?,"I am not sure about that information. Would you like me to connect you with our support
    team? If so, please provide a brief description of your question.",1,1,,
    
    
    ✓ • 509ms

## Activity

    $ Get-Content services/database.py -First 51; Get-Content services/reply_service.py; Get-Content eval/report.md -First 18; Select-String -Path support_tool.py,tests/test_support.py -Pattern "init_database|DB00|AWB|search_orders"; Get-Content data/orders.csv -First 3; Get-Content data/tickets.csv -First 3; Get-ChildItem data -Name
    """SQLite storage for the synthetic Daily Brew demo."""
    import csv
    import sqlite3
    from contextlib import closing
    from datetime import datetime
    from pathlib import Path
    
    DATA = Path(__file__).resolve().parents[1] / "data"
    DB = DATA / "support.sqlite3"
    DEMO_ID = 0x44425257
    SCHEMA = """
    CREATE TABLE customers (
        customer_phone TEXT PRIMARY KEY NOT NULL CHECK(length(customer_phone)=10),
        customer_name TEXT NOT NULL CHECK(trim(customer_name)<>'')
    );
    CREATE TABLE orders (
        order_id TEXT PRIMARY KEY NOT NULL CHECK(order_id<>''),
        customer_phone TEXT NOT NULL REFERENCES customers,
        created_at TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('packed','shipped','delivered','returned')),
        courier TEXT,
        awb TEXT UNIQUE,
        pincode TEXT NOT NULL CHECK(length(pincode)=6),
        items TEXT NOT NULL CHECK(items<>''),
        total INTEGER NOT NULL CHECK(typeof(total)='integer' AND total>0),
        shipped_at TEXT CHECK(shipped_at IS NULL OR
                              (shipped_at>=created_at AND status<>'packed')),
        CHECK(status<>'packed' OR (awb IS NULL AND courier IS NULL))
    );
    CREATE TABLE tickets (
        ticket_id TEXT PRIMARY KEY NOT NULL CHECK(ticket_id<>''),
        customer_phone TEXT NOT NULL REFERENCES customers,
        created_at TEXT NOT NULL,
        channel TEXT NOT NULL CHECK(channel<>''),
        message TEXT NOT NULL CHECK(message<>''),
        status TEXT NOT NULL CHECK(status IN ('open','closed'))
    );
    CREATE INDEX history ON orders(customer_phone, created_at DESC, order_id DESC);
    CREATE INDEX ticket_status ON tickets(status, customer_phone, ticket_id);
    """
    
    
    def connect(path=DB, *, create=False):
        """Open existing data read-only unless explicitly initializing."""
        mode = "rwc" if create else "ro"
        db = sqlite3.connect(f"{path.resolve().as_uri()}?mode={mode}", uri=True)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db
    
    
    """Local draft templates. The interface labels drafts and never sends them."""
    
    
    def suggested_reply(order, is_delayed=False):
        if not order:
            return "Hi! Please share your order ID or tracking number so we can help."
        start = f"Hi {order['customer_name']}! Order {order['order_id']}"
        status = order["status"]
        if status == "packed":
            return start + " is packed and awaiting shipment."
        if status == "shipped":
            reply = start + " has shipped"
            if order.get("courier"):
                reply += " via " + order["courier"]
            if order.get("awb"):
                reply += " (AWB " + order["awb"] + ")"
            reply += "."
            if is_delayed:
                reply += " Sorry for the delay. We can help check the shipment."
            return reply
        if status == "delivered":
            return (start + " is marked delivered. If you haven't received it, "
                    "please check with your household or reception. "
                    "We can help investigate if it's still missing.")
        if status == "returned":
            return (start + " is marked returned. We're sorry for the inconvenience. "
                    "We can help check the return reason and refund options.")
        raise ValueError("Unsupported order status")
    # Brew Buddy comparison
    
    Run SHA-256 Â· d1c837a9d45807d779b86b57ae814c6f61db6b6eb078fe0819b2ee3eaa15d042
    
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
    
    support_tool.py:6:from services.order_service import delayed, search_orders
    support_tool.py:17:    if order["courier"] or order["awb"]:
    support_tool.py:18:        print("  Courier", order["courier"] or "-", "| AWB", order["awb"] or "-")
    support_tool.py:56:            orders = search_orders(db, input("Phone, order ID or AWB: "))
    support_tool.py:84:        raise SystemExit(f"Database unavailable ({error}). Run python -m scripts.init_database")
    tests\test_support.py:13:from services.order_service import customer_orders, delayed, latest_order, search_orders
    tests\test_support.py:50:        awbs = [r["awb"] for r in rows if r["awb"]]
    tests\test_support.py:51:        self.assertEqual(len(awbs), len(set(awbs)))
    tests\test_support.py:57:            self.assertEqual(bool(r["awb"]), r["status"] != "packed")
    tests\test_support.py:58:            self.assertEqual(bool(r["courier"]), bool(r["awb"]))
    tests\test_support.py:142:            rows = search_orders(db, key)
    tests\test_support.py:145:            self.assertIsNone(rows[0]["awb"])
    tests\test_support.py:157:            self.assertEqual(search_orders(db, key), [])
    tests\test_support.py:197:        for oid, phrase in [("DB10231", "Delhivery (AWB DL883201)"),
    tests\test_support.py:200:            order = next(o for o in search_orders(db, oid) if o["order_id"] == oid)
    tests\test_support.py:206:                self.assertNotIn("AWB", reply)
    order_id,customer_phone,customer_name,created_at,status,courier,awb,pincode,items,total
    DB10231,9876500011,Asha R,2026-11-20T10:12:00,shipped,Delhivery,DL883201,560034,"Cold Brew 6-pack x1",540
    DB10232,9876500022,Rohit K,2026-11-21T14:40:00,delivered,BlueDart,BD772110,400050,"Beans 250g x2",798
    ticket_id,customer_phone,created_at,channel,message,status
    T501,9876500011,2026-11-26T11:00:00,whatsapp,"where is my order??",open
    T502,9876500033,2026-11-26T12:30:00,email,"I never got my coffee, refund please",open
    orders.csv
    shipment_dates.csv
    support.sqlite3
    tickets.csv
    
    
    ✓ • 356ms

## Assistant

The database service already opens SQLite read-only, and the ticket service supplies the latest order and alerts. I’ll reuse both, add only the dashboard count queries, and keep draft text separate from widget state so it survives navigation. The analytics view will read the stored summary and scoring notes.

## Activity

    file changes: Completed · 3 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.streamlit\config.toml
    [server]
    address = "127.0.0.1"
    
    [browser]
    gatherUsageStats = false
    
    [client]
    showErrorDetails = "none"
    toolbarMode = "minimal"
    
    [theme]
    base = "light"
    primaryColor = "#80472F"
    backgroundColor = "#FFFCF7"
    secondaryBackgroundColor = "#F3EBDD"
    textColor = "#36241D"
    borderColor = "#DFD4C6"
    baseRadius = "0.55rem"
    showWidgetBorder = true
    headingFontSizes = ["2rem", "1.55rem", "1.18rem", "1rem", "1rem", "1rem"]
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\app.py
    """Local Daily Brew workspace."""
    import streamlit as st
    
    from views import analytics, buddy, desk
    
    st.set_page_config(page_title="Daily Brew", layout="wide")
    sections = {
        "Brew Buddy": buddy.render,
        "Support Desk": desk.render,
        "Performance Analytics": analytics.render,
    }
    with st.sidebar:
        st.header("Daily Brew")
        st.caption("CUSTOMER SUPPORT")
        section = st.radio("Workspace", list(sections), label_visibility="collapsed")
        st.divider()
        st.caption("Local demonstration · No access controls")
    
    sections[section]()
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\buddy.py
    """Display independent Brew Buddy turns."""
    import math
    
    import streamlit as st
    
    import optimized
    
    
    def submit(question):
        st.session_state.pending = question
    
    
    def ask():
        submit(st.session_state.question)
    
    
    def response(question):
        """Keep provider failures and configuration details out of the transcript."""
        try:
            result = optimized.answer(question)
            if (isinstance(result["answer"], str) and result["answer"].strip()
                    and all(type(result[key]) is int and result[key] >= 0
                            for key in ("input_tokens", "output_tokens"))
                    and math.isfinite(result["latency_s"]) and result["latency_s"] >= 0):
                return result
        except Exception:
            # Provider exceptions can contain sensitive request details.
            return None
        return None
    
    
    def show_answer(result):
        with st.chat_message("assistant", avatar=":material/coffee:"):
            if not result:
                st.warning("I couldn't get an answer. Please try again later or "
                           "contact Daily Brew support with your question.")
                return
            st.text(result["answer"])
            with st.expander("Response details"):
                local = result["input_tokens"] == result["output_tokens"] == 0
                scope = "Rule-based · Local routing" if local else "Gemini · LLM call only"
                st.caption(f"{scope} · {result['latency_s']:.6f} s · "
                           f"{result['input_tokens']} input tokens · "
                           f"{result['output_tokens']} billable output tokens")
    
    
    def render():
        state = st.session_state
        history = state.setdefault("history", [])
        title, controls = st.columns([3, 1])
        title.title("Brew Buddy")
        if controls.button("Clear conversation", disabled=not history):
            history.clear()
            state.pop("pending", None)
            st.rerun()
        st.write("Welcome to Daily Brew. Ask me about our coffee, brewing or delivery.")
        st.caption("Each question stands alone. For order checks, contact support "
                   "with your order ID. This chat cannot look up orders or transfer you.")
        if not history:
            starters = ["Where is my order?", "How should I store cold brew?",
                        "What does the Classic Cold Brew 6-pack cost?"]
            for column, prompt in zip(st.columns(3), starters):
                column.button(prompt, on_click=submit, args=(prompt,), width="stretch")
        for question, result in history:
            st.chat_message("user").text(question)
            show_answer(result)
        st.chat_input("Ask about Daily Brew", key="question", on_submit=ask)
        # Consume the event before any provider work, even if another rerun starts.
        question = state.pop("pending", None)
        if question is not None:
            if not question.strip():
                st.info("Please enter a question.")
                return
            st.chat_message("user").text(question)
            with st.spinner("Checking your question…"):
                result = response(question.strip())
            history.append((question, result))
            st.rerun()

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    """Read-only support desk and session-local reply editor."""
    import sqlite3
    from collections import Counter
    from contextlib import closing
    from datetime import datetime
    
    import streamlit as st
    
    from services import database, order_service, ticket_service
    from services.reply_service import suggested_reply
    
    PAGE_SIZE = 10
    
    
    def overview(db, queue, now):
        orders = db.execute("SELECT status, shipped_at FROM orders").fetchall()
        counts = Counter(row["status"] for row in orders)
        ages = Counter(order_service.delayed(row, now) for row in orders)
        multiple = {t["customer"]["customer_phone"] for t in queue if t["multiple"]}
        customers = db.execute("SELECT count(*) FROM customers").fetchone()[0]
        closed = db.execute("SELECT count(*) FROM tickets WHERE status='closed'").fetchone()[0]
        metrics = {
            "Orders": len(orders), "Customers": customers,
            "Open tickets": len(queue), "Closed tickets": closed,
            "Delayed shipments": ages[True], "Customers with 2+ open": len(multiple),
        }
        for col, (label, number) in zip(st.columns(len(metrics)), metrics.items()):
            col.metric(label, f"{number:,}", border=True)
        statuses = ("packed", "shipped", "delivered", "returned")
        st.caption("   •   ".join(f"{s.title()} {counts[s]}" for s in statuses)
                   + f"   •   Shipped with unknown age {ages[None]}")
        st.caption("Delays use more than seven days since shipment. Counts change "
                   f"with time. Checked {now:%d %b %Y, %H:%M} IST.")
    
    
    def customer(person, count):
        st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
        st.badge(f"{count} open tickets", color="orange" if count > 1 else "gray")
    
    
    def order_card(order, late, latest=True):
        with st.container(border=True):
            prefix = "Latest order" if latest else "Order"
            st.text(f"{prefix}   {order['order_id']}   ·   {order['created_at']}")
            st.badge(order["status"].title(), color="green" if
                     order["status"] == "delivered" else "gray")
            st.text(f"{order['items']}   ·   ₹{order['total']:,}")
            st.text(f"Courier   {order['courier'] or '—'}   ·   AWB   {order['awb'] or '—'}")
            if order["shipped_at"]:
                st.text(f"Shipped   {order['shipped_at']}")
            if late:
                st.warning("Delayed shipment · More than seven days in transit")
            elif late is None:
                st.warning("Shipment time missing · Delay unknown")
            elif order["status"] == "shipped":
                st.caption("Within seven days of shipment")
    
    
    def search(db, now):
        with st.form("lookup"):
            value = st.text_input("Customer phone, order ID or AWB")
            if st.form_submit_button("Find orders", type="primary"):
                st.session_state.lookup_value = value.strip()
        key = st.session_state.get("lookup_value")
        if key is None:
            return
        if not order_service.normalize(key):
            st.info("Enter a phone number, order ID or AWB using letters and digits.")
            return
        orders = order_service.search_orders(db, key)
        if not orders:
            st.info("No orders found. Check the identifier and try again.")
            return
        customer(orders[0], ticket_service.open_count(db, orders[0]["customer_phone"]))
        st.caption(f"{len(orders)} orders · Newest first")
        for index, order in enumerate(orders):
            order_card(order, order_service.delayed(order, now), index == 0)
    
    
    def save_draft(identifier, widget):
        st.session_state.drafts[identifier] = st.session_state[widget]
    
    
    def editor(item):
        identifier = item["ticket"]["ticket_id"]
        original = suggested_reply(item["latest_order"], item["delayed"])
        drafts = st.session_state.setdefault("drafts", {})
        widget = f"reply_{identifier}"
        drafts.setdefault(identifier, original)
        if st.button("Reset to suggestion"):
            drafts[identifier] = original
            st.session_state[widget] = original
        if widget not in st.session_state:
            st.session_state[widget] = drafts[identifier]
        draft = st.text_area("Reply draft · Not sent", key=widget, height=175,
                             on_change=save_draft, args=(identifier, widget))
        st.download_button("Download draft", draft, file_name=f"{identifier}.txt",
                           mime="text/plain", disabled=not draft.strip(), type="primary")
    
    
    def status(item):
        return (item["latest_order"] or {}).get("status", "No order")
    
    
    def queue_view(queue):
        left, middle, right = st.columns(3)
        query = left.text_input("Ticket ID").strip().upper()
        stage = middle.selectbox("Latest order status", ["All"] + sorted(
            {status(t) for t in queue}))
        channel = right.selectbox("Channel", ["All"] + sorted(
            {t["ticket"]["channel"] for t in queue}))
        first, second = st.columns(2)
        late = first.checkbox("Delayed shipments only")
        multiple = second.checkbox("Multiple open tickets only")
        matches = [
            t for t in queue
            if query in t["ticket"]["ticket_id"].upper()
            and stage in ("All", status(t))
            and channel in ("All", t["ticket"]["channel"])
            and (not late or t["delayed"])
            and (not multiple or t["multiple"])
        ]
        if not matches:
            st.info("No open tickets match. Try clearing a filter.")
            return
        pages = (len(matches) + PAGE_SIZE - 1) // PAGE_SIZE
        filters = (query, stage, channel, late, multiple)
        if st.session_state.get("filters") != filters:
            st.session_state.filters = filters
            st.session_state.queue_page = 1
        nav, detail = st.columns([1, 2], gap="large")
        with nav:
            page = st.selectbox(f"{len(matches)} tickets · Page", range(1, pages + 1),
                                key="queue_page")
            batch = matches[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
            by_id = {t["ticket"]["ticket_id"]: t for t in batch}
            selected = st.radio("Select ticket", list(by_id), format_func=lambda k:
                                f"{k} · {by_id[k]['customer']['customer_name']}")
        with detail:
            item = by_id[selected]
            ticket = item["ticket"]
            st.text(f"{selected}   ·   {ticket['channel']}   ·   {ticket['created_at']}")
            customer(item["customer"], item["open_count"])
            st.caption("CUSTOMER MESSAGE")
            st.text(ticket["message"])
            if item["latest_order"]:
                order_card(item["latest_order"], item["delayed"])
            else:
                st.info("No order on file.")
            editor(item)
    
    
    def render():
        st.title("Support Desk")
        st.info("Demonstration data · Synthetic customer snapshot. Replies stay "
                "in this session unless downloaded. Nothing is sent.")
        if not database.DB.is_file():
            st.warning("Support database missing. Initialize it from the project folder.")
            st.code("python -m scripts.init_database", language="shell")
            return
        try:
            with closing(database.connect(database.DB)) as db:
                now = datetime.now(order_service.IST)
                queue = ticket_service.open_tickets(db, now)
                overview(db, queue, now)
                tickets, orders = st.tabs(["Open tickets", "Customer orders"])
                with orders:
                    search(db, now)
                with tickets:
                    queue_view(queue)
        except (sqlite3.Error, ValueError, OSError, KeyError, TypeError):
            st.error("Could not read the support snapshot. Check the database and try again.")

## Activity

    $ .venv\Scripts\python.exe -m pip check; git status --short; Get-Content tests/test_llm_client.py -First 35
    No broken requirements found.
    ?? .streamlit/
    ?? app.py
    ?? views/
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
    ✓ • 2.73s

## Assistant

The chat and Support Desk are wired up. I’ll now add the analytics comparison and offline tests, including checks that switching tickets keeps drafts separate and that reruns don’t resubmit questions.

## Activity

    $ .venv\Scripts\python.exe -c "import streamlit; print(streamlit.__version__)" ; Get-Content eval/report.md | Select-Object -Last 10; Get-Content tests/test_optimized.py -First 28
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
    ModuleNotFoundError: No module named 'streamlit'
    
    Estimated standard paid-tier INR per 1,000 questions on 15 December 2026
    
        ((avg_input_tokens * 0.25 + avg_output_tokens * 1.50) / 1,000,000) * 1,000 * 92.20
    
    [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) assumes USD per million tokens,
    standard uncached rates for all input and billable output including thinking once.
    [Exchange-rate assumption](https://www.exchangerates.org.uk/USD-INR-exchange-rate-history-html)
    uses INR 92.20 per USD. Taxes, conversion fees and cache discounts are excluded.
    Estimates do not establish actual billing or free-tier spending.
    import json
    import runpy
    import tempfile
    import unittest
    from pathlib import Path
    from unittest.mock import patch
    
    import baseline
    import optimized
    from services import llm_client
    
    
    class OptimizedTests(unittest.TestCase):
        def setUp(self):
            self.request = self.enterContext(patch.object(
                optimized, "call_llm", return_value=("CafÃ©", 123, 45)
            ))
    
        def test_inert_import(self):
            with patch.object(llm_client, "call_llm") as request, \
                    patch.object(llm_client, "load_dotenv") as load:
                runpy.run_path(optimized.__file__)
                request.assert_not_called()
                load.assert_not_called()
    
        def test_context_and_generation_timing(self):
            q = "How can I keep my beans fresh?"
            raw = (baseline.KB_DIR / "kb-001.json").read_bytes().decode()
    ✓ • 676ms

## Activity

    $ .venv\Scripts\python.exe -m pip install -r requirements.txt streamlit --disable-pip-version-check
    Collecting streamlit
      Obtaining dependency information for streamlit from https://files.pythonhosted.org/packages/d0/65/14b7bc96713115044de2728cc07534365f1eba880de20f6f9fa0f1869110/streamlit-1.68.0-py3-none-any.whl.metadata
      Downloading streamlit-1.68.0-py3-none-any.whl.metadata (14 kB)
    Requirement already satisfied: google-genai==3.9.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from -r requirements.txt (line 1)) (3.9.0)
    Requirement already satisfied: python-dotenv==1.2.4 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from -r requirements.txt (line 2)) (1.2.4)
    Requirement already satisfied: anyio<5.0.0,>=4.8.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (4.16.0)
    Requirement already satisfied: google-auth[requests]<3.0.0,>=2.56.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (2.63.5)
    Requirement already satisfied: httpx2<3.0.0,>=2.0.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (2.18.1)
    Requirement already satisfied: pydantic<3.0.0,>=2.12.5 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (2.14.4)
    Requirement already satisfied: requests<3.0.0,>=2.28.1 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (2.34.2)
    Requirement already satisfied: tenacity<9.2.0,>=8.2.3 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (9.1.4)
    Requirement already satisfied: websockets<18.0,>=13.0.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (17.4)
    Requirement already satisfied: typing-extensions<5.0.0,>=4.14.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (4.16.0)
    Requirement already satisfied: distro<2,>=1.7.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (1.9.0)
    Requirement already satisfied: sniffio in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-genai==3.9.0->-r requirements.txt (line 1)) (1.3.1)
    Collecting altair!=5.4.0,!=5.4.1,<7,>=5.0.0 (from streamlit)
      Obtaining dependency information for altair!=5.4.0,!=5.4.1,<7,>=5.0.0 from https://files.pythonhosted.org/packages/41/88/8c22b0b1cf6a7eb099a97745d0cc2f0b46f336b12bba277ef57a81db44f6/altair-6.4.0-py3-none-any.whl.metadata
      Downloading altair-6.4.0-py3-none-any.whl.metadata (9.7 kB)
    Collecting click<9,>=7.0 (from streamlit)
      Obtaining dependency information for click<9,>=7.0 from https://files.pythonhosted.org/packages/31/7d/164b7ffc8624fe9efb4221bf9af485d5c1e41b9ae118045d2b6dc5457d8b/click-8.5.1-py3-none-any.whl.metadata
      Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
    Collecting numpy<3,>=1.25.0 (from streamlit)
      Obtaining dependency information for numpy<3,>=1.25.0 from https://files.pythonhosted.org/packages/c5/31/7fc6239c12bce7e931463251cca4426c465e1876ba3cc785402ef4dd8f4e/numpy-2.4.6-cp311-cp311-win_amd64.whl.metadata
      Using cached numpy-2.4.6-cp311-cp311-win_amd64.whl.metadata (6.6 kB)
    Collecting packaging>=20 (from streamlit)
      Obtaining dependency information for packaging>=20 from https://files.pythonhosted.org/packages/ba/7b/5504f91c9c2733f693d7759e50ede5d27119d4da7e5836c46d3b5ff81d56/packaging-26.4-py3-none-any.whl.metadata
      Downloading packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
    Collecting pandas<4,>=1.5.3 (from streamlit)
      Obtaining dependency information for pandas<4,>=1.5.3 from https://files.pythonhosted.org/packages/a6/57/c2f8f37a0ef8a32ac057a45a0fae3437725677acb7ac433d20bfb56c708d/pandas-3.1.2-cp311-cp311-win_amd64.whl.metadata
      Downloading pandas-3.1.2-cp311-cp311-win_amd64.whl.metadata (16 kB)
    Collecting pillow<14,>=9.2.0 (from streamlit)
      Obtaining dependency information for pillow<14,>=9.2.0 from https://files.pythonhosted.org/packages/7d/f6/6e2d96413e4c9dbec12ea584d9e646d602877d4cce3ea669099f959deac6/pillow-13.0.0-cp311-cp311-win_amd64.whl.metadata
      Downloading pillow-13.0.0-cp311-cp311-win_amd64.whl.metadata (9.3 kB)
    Collecting pydeck<1,>=0.8.0b4 (from streamlit)
      Obtaining dependency information for pydeck<1,>=0.8.0b4 from https://files.pythonhosted.org/packages/ec/88/67f1e13017aa277fbae4d3b1380f4c700878c8f31a7d15d63f2992f2b638/pydeck-0.9.4-py2.py3-none-any.whl.metadata
      Downloading pydeck-0.9.4-py2.py3-none-any.whl.metadata (4.2 kB)
    Collecting protobuf<8,>=5.26.1 (from streamlit)
      Obtaining dependency information for protobuf<8,>=5.26.1 from https://files.pythonhosted.org/packages/2d/4f/8f5e5c666de369b3eb8d4db6419425c7bbc7dd1ff8cddad21b0030960772/protobuf-7.37.0-cp310-abi3-win_amd64.whl.metadata
      Downloading protobuf-7.37.0-cp310-abi3-win_amd64.whl.metadata (587 bytes)
    Collecting pyarrow!=25.0.0,<27,>=12.0.0 (from streamlit)
      Obtaining dependency information for pyarrow!=25.0.0,<27,>=12.0.0 from https://files.pythonhosted.org/packages/bf/aa/afb7321eaed5f65332aa691fcd892bf67d0289e2ba884c8ce592d3188a26/pyarrow-26.0.1-cp311-cp311-win_amd64.whl.metadata
      Downloading pyarrow-26.0.1-cp311-cp311-win_amd64.whl.metadata (3.0 kB)
    Collecting starlette<2,>=0.46.0 (from streamlit)
      Obtaining dependency information for starlette<2,>=0.46.0 from https://files.pythonhosted.org/packages/88/2e/947cfe02def9371c07cd5bf5b6b61c829e9aecb9904db02a66cfafbc1eec/starlette-1.10.0-py3-none-any.whl.metadata
      Downloading starlette-1.10.0-py3-none-any.whl.metadata (6.6 kB)
    Collecting uvicorn<1,>=0.30.0 (from streamlit)
      Obtaining dependency information for uvicorn<1,>=0.30.0 from https://files.pythonhosted.org/packages/52/10/be7ba43079ce8f0d73c4b33a084dcec26e8d99b1ca898158ccbf033e70fd/uvicorn-0.57.0-py3-none-any.whl.metadata
      Downloading uvicorn-0.57.0-py3-none-any.whl.metadata (6.8 kB)
    Collecting python-multipart<1,>=0.0.10 (from streamlit)
      Obtaining dependency information for python-multipart<1,>=0.0.10 from https://files.pythonhosted.org/packages/f5/0e/090c52b122d8ec5fa37942c1410fea9cf04ce98bca0c84dde7f0aa11594d/python_multipart-0.0.34-py3-none-any.whl.metadata
      Downloading python_multipart-0.0.34-py3-none-any.whl.metadata (6.3 kB)
    Collecting itsdangerous<3,>=2.1.2 (from streamlit)
      Obtaining dependency information for itsdangerous<3,>=2.1.2 from https://files.pythonhosted.org/packages/04/96/92447566d16df59b2a776c0fb82dbc4d9e07cd95062562af01e408583fc4/itsdangerous-2.2.0-py3-none-any.whl.metadata
      Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
    Collecting watchdog<8,>=2.1.5 (from streamlit)
      Obtaining dependency information for watchdog<8,>=2.1.5 from https://files.pythonhosted.org/packages/31/57/ff9edd8e7c1b9a0749c5db4dd154667140a3b8414659960fe182d18d6b4e/watchdog-7.1.1-py3-none-win_amd64.whl.metadata
      Downloading watchdog-7.1.1-py3-none-win_amd64.whl.metadata (69 kB)
         -------------------------------------- 69.5/69.5 kB 630.0 kB/s eta 0:00:00
    Collecting jinja2 (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for jinja2 from https://files.pythonhosted.org/packages/62/a1/3d680cbfd5f4b8f15abc1d571870c5fc3e594bb582bc3b64ea099db13e56/jinja2-3.1.6-py3-none-any.whl.metadata
      Using cached jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
    Collecting jsonschema>=4.18.0 (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for jsonschema>=4.18.0 from https://files.pythonhosted.org/packages/69/90/f63fb5873511e014207a475e2bb4e8b2e570d655b00ac19a9a0ca0a385ee/jsonschema-4.26.0-py3-none-any.whl.metadata
      Downloading jsonschema-4.26.0-py3-none-any.whl.metadata (7.6 kB)
    Collecting narwhals>=2.4.0 (from altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for narwhals>=2.4.0 from https://files.pythonhosted.org/packages/c5/2f/297c88698964b0d8453bd95848228729418334c2754fdeecb0f1de3a4e44/narwhals-2.31.0-py3-none-any.whl.metadata
      Downloading narwhals-2.31.0-py3-none-any.whl.metadata (15 kB)
    Requirement already satisfied: idna>=2.8 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from anyio<5.0.0,>=4.8.0->google-genai==3.9.0->-r requirements.txt (line 1)) (3.22)
    Requirement already satisfied: pyasn1-modules>=0.2.1 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-auth[requests]<3.0.0,>=2.56.0->google-genai==3.9.0->-r requirements.txt (line 1)) (0.4.2)
    Requirement already satisfied: cryptography>=38.0.3 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from google-auth[requests]<3.0.0,>=2.56.0->google-genai==3.9.0->-r requirements.txt (line 1)) (51.0.1)
    Requirement already satisfied: httpcore2==2.18.1 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from httpx2<3.0.0,>=2.0.0->google-genai==3.9.0->-r requirements.txt (line 1)) (2.18.1)
    Requirement already satisfied: truststore>=0.10 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from httpx2<3.0.0,>=2.0.0->google-genai==3.9.0->-r requirements.txt (line 1)) (0.10.5)
    Requirement already satisfied: h11>=0.16 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from httpcore2==2.18.1->httpx2<3.0.0,>=2.0.0->google-genai==3.9.0->-r requirements.txt (line 1)) (0.16.0)
    Collecting python-dateutil>=2.9.0 (from pandas<4,>=1.5.3->streamlit)
      Obtaining dependency information for python-dateutil>=2.9.0 from https://files.pythonhosted.org/packages/2f/a9/52b89563d154433d79b51ed1eb4842bf7334cb2696891a7fe135618853d7/python_dateutil-4.0.0-py3-none-any.whl.metadata
      Downloading python_dateutil-4.0.0-py3-none-any.whl.metadata (7.3 kB)
    Collecting tzdata (from pandas<4,>=1.5.3->streamlit)
      Obtaining dependency information for tzdata from https://files.pythonhosted.org/packages/0a/66/9a06c2227fedfd4919f0eaaa8b94377d9730882a7e4f95823c9a331ab5e1/tzdata-2026.6-py2.py3-none-any.whl.metadata
      Downloading tzdata-2026.6-py2.py3-none-any.whl.metadata (1.4 kB)
    Requirement already satisfied: annotated-types>=0.6.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from pydantic<3.0.0,>=2.12.5->google-genai==3.9.0->-r requirements.txt (line 1)) (0.8.0)
    Requirement already satisfied: pydantic-core==2.50.5 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from pydantic<3.0.0,>=2.12.5->google-genai==3.9.0->-r requirements.txt (line 1)) (2.50.5)
    Requirement already satisfied: typing-inspection>=0.4.4 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from pydantic<3.0.0,>=2.12.5->google-genai==3.9.0->-r requirements.txt (line 1)) (0.4.5)
    Requirement already satisfied: charset_normalizer<4,>=2 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from requests<3.0.0,>=2.28.1->google-genai==3.9.0->-r requirements.txt (line 1)) (3.5.3)
    Requirement already satisfied: urllib3<3,>=1.26 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from requests<3.0.0,>=2.28.1->google-genai==3.9.0->-r requirements.txt (line 1)) (2.8.0)
    Requirement already satisfied: certifi>=2023.5.7 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from requests<3.0.0,>=2.28.1->google-genai==3.9.0->-r requirements.txt (line 1)) (2026.11.20)
    Requirement already satisfied: cffi>=2.0.0 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from cryptography>=38.0.3->google-auth[requests]<3.0.0,>=2.56.0->google-genai==3.9.0->-r requirements.txt (line 1)) (2.1.1)
    Collecting MarkupSafe>=2.0 (from jinja2->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for MarkupSafe>=2.0 from https://files.pythonhosted.org/packages/91/89/f2b509f7bf79352e40117824c1070dbeafd4df67031d3fa98165a3134228/markupsafe-3.0.4-cp311-cp311-win_amd64.whl.metadata
      Downloading markupsafe-3.0.4-cp311-cp311-win_amd64.whl.metadata (2.8 kB)
    Collecting attrs>=22.2.0 (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for attrs>=22.2.0 from https://files.pythonhosted.org/packages/64/b4/17d4b0b2a2dc85a6df63d1157e028ed19f90d4cd97c36717afef2bc2f395/attrs-26.1.0-py3-none-any.whl.metadata
      Using cached attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
    Collecting jsonschema-specifications>=2023.03.6 (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for jsonschema-specifications>=2023.03.6 from https://files.pythonhosted.org/packages/41/45/1a4ed80516f02155c51f51e8cedb3c1902296743db0bbc66608a0db2814f/jsonschema_specifications-2025.9.1-py3-none-any.whl.metadata
      Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl.metadata (2.9 kB)
    Collecting referencing>=0.28.4 (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for referencing>=0.28.4 from https://files.pythonhosted.org/packages/2c/58/ca301544e1fa93ed4f80d724bf5b194f6e4b945841c5bfd555878eea9fcb/referencing-0.37.0-py3-none-any.whl.metadata
      Downloading referencing-0.37.0-py3-none-any.whl.metadata (2.8 kB)
    Collecting rpds-py>=0.25.0 (from jsonschema>=4.18.0->altair!=5.4.0,!=5.4.1,<7,>=5.0.0->streamlit)
      Obtaining dependency information for rpds-py>=0.25.0 from https://files.pythonhosted.org/packages/df/c9/384a9b62f8cd89c8e3e609b8c9052c140e8c01d807261e0517c904b8bf29/rpds_py-2026.9.1-cp311-cp311-win_amd64.whl.metadata
      Downloading rpds_py-2026.9.1-cp311-cp311-win_amd64.whl.metadata (4.2 kB)
    Requirement already satisfied: pyasn1<0.7.0,>=0.6.1 in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from pyasn1-modules>=0.2.1->google-auth[requests]<3.0.0,>=2.56.0->google-genai==3.9.0->-r requirements.txt (line 1)) (0.6.5)
    Requirement already satisfied: pycparser in c:\users\khushi\onedrive\desktop\gutbasket\daily-brew-support-system\.venv\lib\site-packages (from cffi>=2.0.0->cryptography>=38.0.3->google-auth[requests]<3.0.0,>=2.56.0->google-genai==3.9.0->-r requirements.txt (line 1)) (3.12)
    Downloading streamlit-1.68.0-py3-none-any.whl (11.4 MB)
       ---------------------------------------- 11.4/11.4 MB 5.1 MB/s eta 0:00:00
    Downloading altair-6.4.0-py3-none-any.whl (799 kB)
       ---------------------------------------- 799.0/799.0 kB 5.1 MB/s eta 0:00:00
    Downloading click-8.5.1-py3-none-any.whl (126 kB)
       ---------------------------------------- 126.2/126.2 kB 3.7 MB/s eta 0:00:00
    Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
    Using cached numpy-2.4.6-cp311-cp311-win_amd64.whl (12.6 MB)
    Downloading packaging-26.4-py3-none-any.whl (140 kB)
       ---------------------------------------- 140.0/140.0 kB 1.4 MB/s eta 0:00:00
    Downloading pandas-3.1.2-cp311-cp311-win_amd64.whl (10.9 MB)
       ---------------------------------------- 10.9/10.9 MB 4.8 MB/s eta 0:00:00
    Downloading pillow-13.0.0-cp311-cp311-win_amd64.whl (7.3 MB)
       ---------------------------------------- 7.3/7.3 MB 4.9 MB/s eta 0:00:00
    Downloading protobuf-7.37.0-cp310-abi3-win_amd64.whl (473 kB)
       ---------------------------------------- 473.7/473.7 kB 2.5 MB/s eta 0:00:00
    Downloading pyarrow-26.0.1-cp311-cp311-win_amd64.whl (29.0 MB)
       ---------------------------------------- 29.0/29.0 MB 5.3 MB/s eta 0:00:00
    Downloading pydeck-0.9.4-py2.py3-none-any.whl (13.1 MB)
       ---------------------------------------- 13.1/13.1 MB 5.0 MB/s eta 0:00:00
    Downloading python_multipart-0.0.34-py3-none-any.whl (32 kB)
    Downloading starlette-1.10.0-py3-none-any.whl (80 kB)
       ---------------------------------------- 80.6/80.6 kB 376.1 kB/s eta 0:00:00
    Downloading uvicorn-0.57.0-py3-none-any.whl (89 kB)
       ---------------------------------------- 89.5/89.5 kB 2.6 MB/s eta 0:00:00
    Downloading watchdog-7.1.1-py3-none-win_amd64.whl (116 kB)
       ---------------------------------------- 116.1/116.1 kB 2.3 MB/s eta 0:00:00
    Using cached jinja2-3.1.6-py3-none-any.whl (134 kB)
    Downloading jsonschema-4.26.0-py3-none-any.whl (90 kB)
       ---------------------------------------- 90.6/90.6 kB 1.7 MB/s eta 0:00:00
    Downloading narwhals-2.31.0-py3-none-any.whl (510 kB)
       ---------------------------------------- 510.6/510.6 kB 2.9 MB/s eta 0:00:00
    Downloading python_dateutil-4.0.0-py3-none-any.whl (92 kB)
       ---------------------------------------- 92.9/92.9 kB 2.7 MB/s eta 0:00:00
    Downloading tzdata-2026.6-py2.py3-none-any.whl (348 kB)
       ---------------------------------------- 348.2/348.2 kB 2.0 MB/s eta 0:00:00
    Using cached attrs-26.1.0-py3-none-any.whl (67 kB)
    Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl (18 kB)
    Downloading markupsafe-3.0.4-cp311-cp311-win_amd64.whl (14 kB)
    Downloading referencing-0.37.0-py3-none-any.whl (26 kB)
    Downloading rpds_py-2026.9.1-cp311-cp311-win_amd64.whl (226 kB)
       ---------------------------------------- 226.0/226.0 kB 2.0 MB/s eta 0:00:00
    Installing collected packages: watchdog, tzdata, rpds-py, python-multipart, pyarrow, protobuf, pillow, packaging, numpy, narwhals, MarkupSafe, itsdangerous, click, attrs, uvicorn, starlette, referencing, python-dateutil, jinja2, pydeck, pandas, jsonschema-specifications, jsonschema, altair, streamlit
    Successfully installed MarkupSafe-3.0.4 altair-6.4.0 attrs-26.1.0 click-8.5.1 itsdangerous-2.2.0 jinja2-3.1.6 jsonschema-4.26.0 jsonschema-specifications-2025.9.1 narwhals-2.31.0 numpy-2.4.6 packaging-26.4 pandas-3.1.2 pillow-13.0.0 protobuf-7.37.0 pyarrow-26.0.1 pydeck-0.9.4 python-dateutil-4.0.0 python-multipart-0.0.34 referencing-0.37.0 rpds-py-2026.9.1 starlette-1.10.0 streamlit-1.68.0 tzdata-2026.6 uvicorn-0.57.0 watchdog-7.1.1
    ✓ • 2m 24s

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\analytics.py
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
            row = {"Version": version.title()}
            for label, key in MEASURES.items():
                value = number(stats[key])
                if value < 0:
                    raise ValueError
                row[label] = value
            row["Good answers / 15"] = good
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
        st.subheader(f"Manual review · {good} of 15 optimized answers rated good")
        try:
            with (EVAL / "manual_scores.csv").open(encoding="utf-8-sig", newline="") as file:
                scores = list(csv.DictReader(file, strict=True))
            misses = [r for r in scores if r["optimized_score"] == "0"]
            if (len(scores) != 15 or len(misses) != 15 - good
                    or any(not r["optimized_notes"] for r in misses)):
                raise ValueError
            for row in misses:
                st.text(f"{row['question_id']}   {row['question']}")
                st.text(row["optimized_notes"])
        except (OSError, csv.Error, KeyError, ValueError, TypeError):
            st.warning("Manual scoring notes are missing or inconsistent.")
    
    
    def render():
        st.title("Performance Analytics")
        st.caption("Brew Buddy · Saved evaluation on 15 questions")
        try:
            rows, savings, avoided = comparison()
        except (OSError, KeyError, TypeError, ValueError, OverflowError):
            st.warning("Cannot load the comparison. Check eval/summary.json.")
            return
        st.subheader("Reductions from baseline")
        for col, (label, value) in zip(st.columns(4), savings.items()):
            col.metric(label, f"{value:.2f}%", border=True)
        st.write(f"**{avoided} LLM calls avoided** through local order-status replies.")
        st.subheader("Evaluation comparison")
        table = []
        for row in rows:
            formatted = dict(row)
            for label, key in MEASURES.items():
                digits = 2 if "tokens" in key else 4
                formatted[label] = f"{row[label]:.{digits}f}"
            table.append(formatted)
        st.table(table)
        st.caption("Recorded latency covers the LLM call or local routing. "
                   "It excludes knowledge retrieval and interface time.")
        st.caption("Paid-tier costs project measured token usage to 1,000 questions "
                   "using the evaluation's rates. They do not show actual API spending.")
        for index, label in enumerate(MEASURES):
            if index % 2 == 0:
                columns = st.columns(2)
            with columns[index % 2]:
                st.write(label)
                st.bar_chart({r["Version"]: [r[label]] for r in rows},
                             color=["#653922", "#B9794B"], stack=False,
                             x_label="", height=175)
        observations(rows[1]["Good answers / 15"])

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\requirements.txt
    @@ -2 +2,2 @@
     python-dotenv==1.2.4
    +streamlit==1.68.0

## Activity

    $ .venv\Scripts\python.exe -m pip check; .venv\Scripts\python.exe -c "from streamlit.testing.v1 import AppTest; a=AppTest.from_file('app.py',default_timeout=30).run(); print(a.exception,a.radio); a.radio[0].set_value('Support Desk').run(); print(a.exception,a.radio,a.selectbox); a.radio[0].set_value('Performance Analytics').run();print(a.exception)"
    No broken requirements found.
    2026-12-15 16:18:59.445 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 501, in run
        return self.root.run(timeout=timeout)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 4395, in run
        widget_states = self.get_widget_states()
                        ^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 4372, in get_widget_states
        w = get_widget_state(node)
            ^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 4276, in get_widget_state
        return node._widget_state
               ^^^^^^^^^^^^^^^^^^
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 2846, in _widget_state
        if self.index is not None and len(self.options) > 0:
           ^^^^^^^^^^
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.venv\Lib\site-packages\streamlit\testing\v1\element_tree.py", line 2817, in index
        return self.options.index(formatted_value)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ValueError: 'Performance Analytics' is not in list
    ElementList() WidgetList(_list=[Radio(_value=InitialValue(), label='Workspace', options=['Brew Buddy', 'Support Desk', 'Performance Analytics'])])
    ElementList() WidgetList(_list=[Radio(_value=InitialValue(), label='Select ticket', options=['T503 � Neha A', 'T504 � Aman A', 'T506 � Kavya A', 'T507 � Kavya A', 'T508 � Dev A', 'T510 � Nila A', 'T511 � Nila A', 'T512 � Jay A', 'T513 � Neha B', 'T514 � Aman B']), Radio(_value=InitialValue(), label='Workspace', options=['Brew Buddy', 'Support Desk', 'Performance Analytics'])]) WidgetList(_list=[Selectbox(_value=InitialValue(), label='Latest order status', options=['All', 'delivered', 'packed', 'returned', 'shipped']), Selectbox(_value=InitialValue(), label='Channel', options=['All', 'email', 'whatsapp']), Selectbox(key='queue_page', _value=InitialValue(), label='182 tickets � Page', options=['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19'])])
    ✗ (1) • 6.35s

## Activity

    $ .venv\Scripts\python.exe -c "from streamlit.testing.v1 import AppTest; a=AppTest.from_file('app.py',default_timeout=30).run(); a.sidebar.radio[0].set_value('Performance Analytics').run();print(a.exception, a.warning,len(a.table));"
    2026-12-15 16:19:08.259 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ElementList() ElementList() 1
    ✓ • 12.85s

## Activity

    $ Get-Content tests/test_support.py -First 32; Get-Content services/database.py -Tail 27
    """Offline checks using only temporary synthetic data."""
    import csv
    import sqlite3
    import unittest
    from contextlib import closing
    from datetime import datetime, timedelta
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    
    from scripts.generate_order_data import REFERENCE, generate
    from services.database import DB, connect, initialize
    from services.order_service import customer_orders, delayed, latest_order, search_orders
    from services.reply_service import suggested_reply
    from services.ticket_service import get_ticket, open_count, open_tickets
    from support_tool import edit_draft, run
    
    
    class Demo(unittest.TestCase):
        def setUp(self):
            self.root = Path(self.enterContext(TemporaryDirectory()))
            generate(self.root)
    
        def rows(self, name):
            with (self.root / name).open(newline="", encoding="utf-8") as source:
                return list(csv.DictReader(source))
    
        def database(self):
            return self.enterContext(closing(connect(initialize(self.root), create=True)))
    
        def test_samples(self):
            expected = [
    
        header = "ticket_id customer_phone created_at channel message status"
        for row in records(directory, "tickets.csv", header):
            timestamp(row[2])
            db.execute("INSERT INTO tickets VALUES (?,?,?,?,?,?)", row)
        if not db.execute("SELECT 1 FROM tickets LIMIT 1").fetchone():
            raise ValueError("Empty tickets dataset")
    
    
    def initialize(directory=DATA):
        """Atomically refresh only a recognized demo or initialize an empty file."""
        path = directory / DB.name
        with closing(connect(path, create=True)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            marker = db.execute("PRAGMA application_id").fetchone()[0]
            if marker == DEMO_ID:
                db.execute("DELETE FROM tickets")
                db.execute("DELETE FROM orders")
                db.execute("DELETE FROM customers")
            elif marker or db.execute("SELECT 1 FROM sqlite_master").fetchone():
                raise ValueError("Refusing to replace a non-demo database")
            else:
                for statement in SCHEMA.strip().rstrip(";").split(";"):
                    db.execute(statement)
                db.execute(f"PRAGMA application_id={DEMO_ID}")
            import_data(db, directory)
        return path
    ✓ • 383ms

## Assistant

Streamlit 1.68.0 installed successfully, and `pip check` found no broken requirements. All three sections rendered in AppTest. My first navigation check targeted the ticket selector after opening Support Desk, so I switched the test to address the sidebar explicitly.

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_app.py
    """Offline Streamlit interactions with a temporary support snapshot."""
    import json
    import shutil
    import unittest
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    
    from streamlit.testing.v1 import AppTest
    
    import optimized
    from services import database, llm_client
    from views import analytics
    
    ROOT = Path(__file__).resolve().parents[1]
    
    
    class WebTests(unittest.TestCase):
        def setUp(self):
            self.temp = Path(self.enterContext(TemporaryDirectory()))
            self.request = self.enterContext(patch.object(optimized, "call_llm"))
            self.answer = self.enterContext(patch.object(
                optimized, "answer", wraps=optimized.answer))
            self.app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
            self.assertFalse(self.app.exception)
            self.answer.assert_not_called()
    
        def navigate(self, name):
            self.app.sidebar.radio[0].set_value(name).run()
            self.assertFalse(self.app.exception)
    
        def desk(self):
            for name in ("orders.csv", "tickets.csv", "shipment_dates.csv"):
                shutil.copyfile(database.DATA / name, self.temp / name)
            path = database.initialize(self.temp)
            self.enterContext(patch.object(database, "DB", path))
            self.navigate("Support Desk")
            return self.app
    
        def test_navigation_and_metrics(self):
            app = self.desk()
            self.assertEqual(len(app.metric), 6)
            self.navigate("Performance Analytics")
            data = json.loads((ROOT / "eval" / "summary.json").read_text())
            self.assertEqual(app.metric[0].value,
                             f"{data['comparison']['input_reduction_pct']:.2f}%")
            self.assertEqual(len(app.table), 1)
            self.assertTrue(any("Q09" in t.value for t in app.text))
            self.assertTrue(any("Q12" in t.value for t in app.text))
            self.navigate("Brew Buddy")
            self.answer.assert_not_called()
            self.request.assert_not_called()
    
        def test_chat(self):
            app = self.app
            app.chat_input[0].set_value("Where is my order?").run()
            self.assertFalse(app.exception)
            self.assertTrue(any("0 input tokens" in t.value for t in app.caption))
            self.request.assert_not_called()
            self.request.return_value = ("Coffee answer", 31, 9)
            app.chat_input[0].set_value("How do I store cold brew?").run()
            app.run()
            self.navigate("Performance Analytics")
            self.navigate("Brew Buddy")
            self.assertEqual(len(app.chat_message), 4)
            self.assertEqual(app.text[-1].value, "Coffee answer")
            app.button[0].click().run()
            self.assertFalse(app.chat_message)
            self.assertEqual(self.answer.call_count, 2)
            self.request.assert_called_once()
    
        def test_errors_and_starter(self):
            app = self.app
            app.chat_input[0].set_value("   ").run()
            self.answer.assert_not_called()
            self.request.side_effect = llm_client.LLMError("private detail")
            app.button[2].click().run()
            self.assertNotIn("private detail", app.warning[0].value)
            self.answer.return_value = {"answer": ""}
            app.chat_input[0].set_value("Hello").run()
            self.assertEqual(len(app.warning), 2)
            self.request.assert_called_once()
    
        def test_search(self):
            app = self.desk()
            for key in ("", "UNKNOWN", "9876500011", "DB10231", "DL883201"):
                app.text_input[0].set_value(key)
                app.button[0].click().run()
                self.assertFalse(app.exception)
                if key in ("", "UNKNOWN"):
                    self.assertGreater(len(app.info), 1)
                else:
                    self.assertTrue(any("DB10231" in t.value for t in app.text))
            app.checkbox[1].check().run()
            self.assertTrue(any("DB10231" in t.value for t in app.text))
    
        def test_drafts(self):
            app = self.desk()
            original = app.text_area[0].value
            app.text_area[0].set_value("Edited reply").run()
            app.radio[0].set_value("T504").run()
            self.assertNotEqual(app.text_area[0].value, "Edited reply")
            app.radio[0].set_value("T503").run()
            self.assertEqual(app.text_area[0].value, "Edited reply")
            self.navigate("Brew Buddy")
            self.navigate("Support Desk")
            self.assertEqual(app.text_area[0].value, "Edited reply")
            app.button[1].click().run()
            self.assertEqual(app.text_area[0].value, original)
    
        def test_filters(self):
            app = self.desk()
            app.selectbox[2].set_value(2).run()
            app.text_input[1].set_value("T501").run()
            self.assertEqual(app.radio[0].value, "T501")
            app.selectbox[1].set_value("email").run()
            self.assertFalse(app.text_area)
            app.text_input[1].set_value("").run()
            app.selectbox[0].set_value("packed").run()
            app.checkbox[0].check().run()
            self.assertFalse(app.text_area)
            self.assertFalse(app.exception)
    
        def test_missing_files(self):
            with patch.object(database, "DB", self.temp / "absent.sqlite3"):
                self.navigate("Support Desk")
                self.assertIn("scripts.init_database", self.app.code[0].value)
                self.assertFalse(database.DB.exists())
            with patch.object(analytics, "EVAL", self.temp):
                self.navigate("Performance Analytics")
                self.assertTrue(self.app.warning)
                (self.temp / "summary.json").write_text("{")
                self.app.run()
                self.assertTrue(self.app.warning)
                self.assertFalse(self.app.exception)

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests
    2026-12-15 16:19:55.936 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:19:58.963 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    F2026-12-15 16:19:59.720 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:19:59.950 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    F2026-12-15 16:20:00.383 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:00.581 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:01.032 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    F..................................................................
    ======================================================================
    FAIL: test_drafts (test_app.WebTests.test_drafts)
    ----------------------------------------------------------------------
    Traceback (most recent call last):
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_app.py", line 109, in test_drafts
        self.assertEqual(app.text_area[0].value, original)
    AssertionError: 'Edited reply' != 'Hi Neha A! Order DB10939 is packed and awaiting shipment.'
    - Edited reply
    + Hi Neha A! Order DB10939 is packed and awaiting shipment.
    
    
    ======================================================================
    FAIL: test_filters (test_app.WebTests.test_filters)
    ----------------------------------------------------------------------
    Traceback (most recent call last):
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_app.py", line 115, in test_filters
        self.assertEqual(app.radio[0].value, "T501")
    AssertionError: 'T516' != 'T501'
    - T516
    ?    -
    + T501
    ?   +
    
    
    ======================================================================
    FAIL: test_search (test_app.WebTests.test_search)
    ----------------------------------------------------------------------
    Traceback (most recent call last):
      File "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_app.py", line 91, in test_search
        self.assertGreater(len(app.info), 1)
    AssertionError: 1 not greater than 1
    
    ----------------------------------------------------------------------
    Ran 73 tests in 9.404s
    
    FAILED (failures=3)
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmp9auq0vh5\eval\archive\20261215T105001708483Z
    ✗ (1) • 13.63s

## Activity

    $ .venv\Scripts\python.exe -c "from streamlit.testing.v1 import AppTest; a=AppTest.from_file('app.py',default_timeout=30).run();a.sidebar.radio[0].set_value('Support Desk').run();print(a.button,a.text_input, [m.value for m in a.metric])"; git status --short -uall; git diff
    2026-12-15 16:20:13.427 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    WidgetList(_list=[Button(label='Reset to suggestion'), Button(key='FormSubmitter:lookup-Find orders', label='Find orders', form_id='lookup')]) WidgetList(_list=[TextInput(_value=InitialValue(), label='Ticket ID'), TextInput(_value=InitialValue(), label='Customer phone, order ID or AWB', form_id='lookup')]) ['1,000', '303', '182', '60', '67', '30']
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    diff --git a/requirements.txt b/requirements.txt
    index 52dc311..8971a98 100644
    --- a/requirements.txt
    +++ b/requirements.txt
    @@ -1,2 +1,3 @@
     google-genai==3.9.0
     python-dotenv==1.2.4
    +streamlit==1.68.0
    ✓ • 4.05s

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_app.py
    @@ -17,2 +17,6 @@
     
    +def labeled(widgets, label):
    +    return next(widget for widget in widgets if widget.label == label)
    +
    +
     class WebTests(unittest.TestCase):
    @@ -86,4 +90,4 @@
             for key in ("", "UNKNOWN", "9876500011", "DB10231", "DL883201"):
    -            app.text_input[0].set_value(key)
    -            app.button[0].click().run()
    +            labeled(app.text_input, "Customer phone, order ID or AWB").set_value(key)
    +            labeled(app.button, "Find orders").click().run()
                 self.assertFalse(app.exception)
    @@ -107,3 +111,3 @@
             self.assertEqual(app.text_area[0].value, "Edited reply")
    -        app.button[1].click().run()
    +        labeled(app.button, "Reset to suggestion").click().run()
             self.assertEqual(app.text_area[0].value, original)
    @@ -113,3 +117,3 @@
             app.selectbox[2].set_value(2).run()
    -        app.text_input[1].set_value("T501").run()
    +        labeled(app.text_input, "Ticket ID").set_value("T501").run()
             self.assertEqual(app.radio[0].value, "T501")
    @@ -117,3 +121,3 @@
             self.assertFalse(app.text_area)
    -        app.text_input[1].set_value("").run()
    +        labeled(app.text_input, "Ticket ID").set_value("").run()
             app.selectbox[0].set_value("packed").run()

## Activity

    $ @'
        import subprocess,sys,time,urllib.request
        p=subprocess.Popen([sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18541'],creationflags=subprocess.CREATE_NO_WINDOW)
        try:
         for i in range(30):
          if p.poll() is not None: raise RuntimeError(p.returncode)
          try:
           with urllib.request.urlopen('http://127.0.0.1:18541/_stcore/health',timeout=2) as r: print(r.status,r.read())
           break
          except OSError: time.sleep(.4)
         else: raise TimeoutError
         with urllib.request.urlopen('http://127.0.0.1:18541/') as r: print(r.status,len(r.read()))
        finally:
         p.terminate()
         p.wait()
        '@ | .venv\Scripts\python.exe -; .venv\Scripts\python.exe -m unittest discover -s tests
    200 b'ok'
    200 7863
    2026-12-15 16:20:33.695 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:35.858 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:36.551 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:36.792 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:37.341 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:37.574 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    .2026-12-15 16:20:38.029 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ...................................................................
    ----------------------------------------------------------------------
    Ran 73 tests in 8.721s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmp1_1j4lxl\eval\archive\20261215T105038759513Z
    ✓ • 14.55s

## Assistant

All 73 tests passed after I corrected three tests that targeted the wrong controls by position. The local server also returned HTTP 200 for both the health endpoint and the app page. I’ll make a final check of the dashboard values, dependency pins, and Git changes.

## Activity

    $ git status --short --untracked-files=all; git diff --check; git diff HEAD; .venv\Scripts\python.exe -c "import sqlite3,sys,importlib.metadata as m;print(sys.version,sqlite3.sqlite_version);print([(p,m.version(p)) for p in ['google-genai','python-dotenv','streamlit']]);from services.database import connect;db=connect();print(db.execute('select status,count(*) from orders group by status').fetchall().__len__());print([tuple(r) for r in db.execute('select status,count(*) from orders group by status')]);db.close()"
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    diff --git a/requirements.txt b/requirements.txt
    index 52dc311..8971a98 100644
    --- a/requirements.txt
    +++ b/requirements.txt
    @@ -1,2 +1,3 @@
     google-genai==3.9.0
     python-dotenv==1.2.4
    +streamlit==1.68.0
    3.11.5 (tags/v3.11.5:cce6ba9, Aug 24 2023, 14:38:34) [MSC v.1936 64 bit (AMD64)] 3.42.0
    [('google-genai', '3.9.0'), ('python-dotenv', '1.2.4'), ('streamlit', '1.68.0')]
    4
    [('delivered', 683), ('packed', 84), ('returned', 70), ('shipped', 163)]
    ✓ • 970ms

## Assistant

# Daily Brew Integrated Web Application

**Implementation completed. All 73 automated tests passed.** The application also passed its local startup smoke test.

The three sections are integrated into a single Streamlit application using the existing backend services, SQLite database and evaluation artifacts.

No live Gemini requests were made, and no additional API expenditure was incurred.

## 1. Implementation summary

| Section | Status | Implementation |
|---|---|---|
| Brew Buddy | Complete | Conversational interface using `optimized.answer()` |
| Support Desk | Complete | Dashboard, customer search, ticket queue and editable replies |
| Performance Analytics | Complete | Evaluation comparison, charts and manual scoring observations |
| Automated testing | Passed | 66 existing tests and 7 new tests |
| Local startup | Passed | HTTP health and application endpoints verified |
| Visual browser verification | Pending | Requires manual inspection |

The application uses an espresso-brown, warm cream and beige theme, native Streamlit components, restrained status colours and sidebar navigation.

## 2. Files created and modified

| File | Change | Purpose |
|---|---|---|
| `app.py` | Created | Application configuration and navigation |
| `views/buddy.py` | Created | Brew Buddy conversational interface |
| `views/desk.py` | Created | Support dashboard, search, ticket queue and draft editor |
| `views/analytics.py` | Created | Evaluation metrics, charts and quality observations |
| `.streamlit/config.toml` | Created | Visual theme, local server configuration and error display settings |
| `tests/test_app.py` | Created | Offline Streamlit integration tests |
| `requirements.txt` | Modified | Added the installed Streamlit version |

The `views/` directory separates presentation logic from existing backend services and avoids conflicts with Streamlit's automatic `pages/` navigation.

## 3. Dependency versions

Streamlit was installed successfully in the existing `.venv`.

| Dependency | Verified version | Change |
|---|---|---|
| Python | 3.11.5 | Unchanged |
| SQLite | 3.42.0 | Unchanged |
| google-genai | 3.9.0 | Unchanged |
| python-dotenv | 1.2.4 | Unchanged |
| Streamlit | 1.68.0 | Added |

The resulting `requirements.txt` contains:

```text
google-genai==3.9.0
python-dotenv==1.2.4
streamlit==1.68.0
```

Dependency verification returned:

```text
No broken requirements found.
```

No additional direct application dependencies were introduced.

## 4. Application architecture

```text
app.py
│
├── views/buddy.py
│   └── optimized.answer()
│       ├── Existing intent router
│       ├── Existing weighted retrieval
│       └── Existing Gemini integration
│
├── views/desk.py
│   ├── services/database.py
│   ├── services/order_service.py
│   ├── services/ticket_service.py
│   └── services/reply_service.py
│
└── views/analytics.py
    ├── eval/summary.json
    └── eval/manual_scores.csv
```

Existing retrieval, routing, shipment-delay calculations, order search and reply-generation logic remain unchanged.

The Support Desk uses the existing read-only database connection. Additional read-only queries calculate dashboard statistics.

## 5. Features implemented

### Brew Buddy

- Welcoming introduction and three starter questions.
- Chat-style user and assistant messages.
- Session-based conversation history.
- Clear conversation button.
- Loading indicator during answer generation.
- Friendly handling of empty questions, unavailable answers and provider failures.
- Collapsible response details displaying actual token counts, latency and response type.
- Clear explanation that questions are independent and support transfers cannot be completed through the demonstration.

Submitted questions are consumed once before the assistant is invoked. Ordinary reruns and navigation do not resubmit previous questions.

The existing deterministic order-status route remains operational without Gemini.

### Support Desk

The dashboard reads current values from the SQLite snapshot.

**Actual values observed during verification**

| Metric | Value |
|---|---:|
| Total orders | 1,000 |
| Total customers | 303 |
| Open tickets | 182 |
| Closed tickets | 60 |
| Delayed shipments | 67 |
| Customers with multiple open tickets | 30 |

| Order status | Count |
|---|---:|
| Packed | 84 |
| Shipped | 163 |
| Delivered | 683 |
| Returned | 70 |
| **Total** | **1,000** |

These values are dynamically calculated. The delayed shipment count can change over time.

**Customer order search**

- Phone number, order ID and AWB search.
- Complete customer order history, newest first.
- Latest-order identification.
- Customer details and open-ticket counts.
- Order items, INR totals, courier and tracking information.
- Shipment timestamps and delay warnings.
- Explicit warnings when shipment age cannot be determined.

**Open ticket queue**

- Ticket ID search.
- Latest-order status filtering.
- Channel filtering.
- Delayed shipment filtering.
- Multiple open ticket filtering.
- Pagination with ten tickets per page.
- Selected ticket details, customer message, latest order and alerts.

**Suggested replies**

- Existing status-based reply generation.
- Editable draft text.
- Reset to original suggestion.
- Downloadable `.txt` drafts.
- Independent drafts for individual ticket IDs.
- Explicit indication that messages have not been sent.

The interface includes a demonstration-data notice and identifies the application as a local demonstration without access controls.

### Performance Analytics

The analytics section reads the existing evaluation artifacts without rerunning either assistant.

#### Stored evaluation comparison

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average input tokens | 1,165.00 | 121.40 |
| Average billable output tokens | 39.53 | 28.07 |
| Estimated cost per 1,000 questions | ₹32.3207 | ₹6.6799 |
| Average recorded latency | 3.0627 s | 2.6120 s |
| Good answers | 15/15 | 13/15 |

#### Recorded improvements

| Metric | Reduction |
|---|---:|
| Input tokens | 89.58% |
| Billable output tokens | 29.01% |
| Estimated cost | 79.33% |
| Recorded latency | 14.71% |
| Avoided LLM calls | 2 |

The interface includes comparison charts, the assignment-required comparison table and explanations of latency measurement and estimated paid-tier costs.

**Answer-quality limitations are displayed explicitly.**

| Question | Manual scoring observation |
|---|---|
| Q09 | Missing refrigeration temperature of 2–6°C |
| Q12 | Missing 200 ml bottle size |

These observations come from `eval/manual_scores.csv`.

The application accurately presents the reduction in good answers from 15/15 to 13/15.

## 6. Session-state handling

| State | Purpose |
|---|---|
| Conversation history | Retains previously displayed questions and answers |
| Pending question | Prevents duplicate assistant invocation |
| Customer lookup value | Keeps search results available during reruns |
| Ticket filters and page | Supports queue navigation and filter changes |
| Draft dictionary | Preserves edited replies by ticket ID |
| Ticket-specific editor keys | Prevents drafts from appearing under another ticket |

Conversation history is retained for display only. Previous turns are not submitted to Gemini.

Drafts remain local to the current Streamlit session and are never written to the SQLite database.

## 7. Error handling

| Scenario | Application behaviour |
|---|---|
| Missing database | Displays the database initialization command |
| Missing Gemini credentials | Displays a friendly unavailable-response message |
| Gemini request failure | Handles the failure without exposing provider details |
| Empty question | Requests a valid question |
| Invalid customer identifier | Provides input guidance |
| Unknown customer or order | Displays a no-results message |
| No matching tickets | Suggests clearing filters |
| Missing evaluation summary | Displays an evaluation-file warning |
| Malformed evaluation summary | Handles parsing and validation errors |
| Missing manual scoring notes | Displays a scoring-data warning |
| Unknown shipment timestamp | Explicitly identifies the delay as unknown |

Customer messages and assistant responses are rendered as plain text. Application error details are configured to remain hidden from users.

Support Desk and Performance Analytics operate independently of Gemini credentials.

## 8. Automated testing

Seven new offline integration tests were added using `unittest` and Streamlit's `AppTest` utilities.

| New test | Result |
|---|---|
| Application initialization, navigation and analytics metrics | Passed |
| Chat submission, zero-token routing, history and clearing | Passed |
| Invalid questions, starter prompts and assistant errors | Passed |
| Customer search using all three identifiers | Passed |
| Draft editing, isolation, navigation and reset | Passed |
| Ticket selection, pagination and filtering | Passed |
| Missing database and malformed evaluation artifacts | Passed |

The assistant's LLM call was mocked during application testing. Support Desk tests used a temporary SQLite database populated from copies of the existing CSV files.

### Complete test-suite result

Command executed:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests
```

Actual final output:

```text
Ran 73 tests in 8.721s

OK
```

| Test category | Passed | Failed |
|---|---:|---:|
| Existing automated tests | 66 | 0 |
| New application tests | 7 | 0 |
| **Total** | **73** | **0** |

Mocked responses were used exclusively for functional testing. Performance measurements displayed in the application come from the existing evaluation artifacts.

## 9. Application startup verification

A temporary headless Streamlit server was started on `127.0.0.1:18541`.

| Check | Actual result |
|---|---|
| Streamlit server startup | Successful |
| `/_stcore/health` | HTTP 200, `ok` |
| Application root `/` | HTTP 200 |
| Application HTML response | 7,863 bytes |
| All three sections through AppTest | Successful |
| Temporary server shutdown | Completed |

**Visual browser verification was not performed.** The smoke test verified HTTP availability, while AppTest verified application rendering and interactions.

## 10. Implementation issues encountered and corrected

### Streamlit installation

The initial sandboxed installation could not retrieve Streamlit from the package index.

Installation succeeded after the permitted network-access retry. The existing direct dependency versions were preserved.

### Navigation test selection

An early navigation check selected the ticket radio control instead of the sidebar navigation after opening Support Desk.

The navigation tests were corrected to explicitly target `app.sidebar.radio`.

### Widget ordering in tests

The first complete suite run produced three failures involving customer search, ticket filtering and draft reset.

The tests had assumed widget ordering that differed from Streamlit's rendered control ordering.

The affected tests were updated to locate controls through their labels. The complete suite subsequently passed.

No evaluation data, production services or existing tests were modified to resolve these failures.

## 11. Commands executed

The principal engineering and validation commands were:

```cmd
.venv\Scripts\python.exe -m pip show streamlit

.venv\Scripts\python.exe -m pip install -r requirements.txt streamlit --disable-pip-version-check

.venv\Scripts\python.exe -m pip check

.venv\Scripts\python.exe -m unittest discover -s tests
```

The temporary startup verification used the equivalent of:

```cmd
.venv\Scripts\python.exe -m streamlit run app.py --server.headless=true --server.port=18541
```

Additional read-only repository inspections, AppTest checks, database queries and dependency-version checks were performed.

Git verification included:

```bash
git status --short --untracked-files=all
git diff --check
git diff HEAD
```

## 12. How to launch the application

Open **Windows CMD** and execute:

```cmd
cd /d "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system"
```

Activate the virtual environment:

```cmd
.venv\Scripts\activate
```

Launch Streamlit:

```cmd
python -m streamlit run app.py
```

Open the following address if the browser does not open automatically:

**http://127.0.0.1:8501**

Stop the application using `Ctrl+C`.

The existing database is already available. Database initialization is unnecessary.

For a fresh environment, install the recorded dependencies before launching:

```cmd
python -m pip install -r requirements.txt
```

## 13. Manual browser verification checklist

### Brew Buddy

- [ ] Confirm the welcome message, styling and starter questions.
- [ ] Submit `Where is my order?`
- [ ] Expand response details and confirm zero input and output tokens.
- [ ] Navigate away and return to verify conversation history.
- [ ] Clear the conversation.
- [ ] Confirm the conversation clears without another assistant request.

Avoid submitting Gemini-backed questions until you authorize live API usage.

### Support Desk

Test these existing synthetic identifiers:

| Search type | Test value |
|---|---|
| Phone | `9876500011` |
| Order ID | `DB10231` |
| AWB | `DL883201` |
| Unknown identifier | `DB999999` |
| Ticket ID | `T501` |

- [ ] Verify the three valid identifiers return the same customer history.
- [ ] Confirm newest-first ordering and latest-order identification.
- [ ] Check shipment warnings and missing timestamp labels.
- [ ] Navigate between ticket pages.
- [ ] Combine channel, status and alert filters.
- [ ] Edit a reply, switch tickets and return.
- [ ] Confirm the edited draft was preserved.
- [ ] Reset the suggestion.
- [ ] Download a draft and inspect the resulting text file.

### Performance Analytics

- [ ] Compare the displayed measurements with `eval/report.md`.
- [ ] Verify the charts and table are readable.
- [ ] Confirm both manual scoring limitations are visible.
- [ ] Check the distinction between estimated costs and actual spending.

### Responsive presentation

- [ ] Inspect the application at full desktop width.
- [ ] Reduce browser width and inspect column wrapping.
- [ ] Test sidebar collapsing.
- [ ] Check long replies, table readability and download behaviour.

## 14. Known limitations

- The application has no production authentication or role-based access controls.
- Conversation history and drafts are session-local and can disappear when the session ends.
- The assistant processes independent questions.
- Reply drafts cannot send messages or update support tickets.
- Synthetic shipment delay counts change with the current date.
- Gemini-backed responses were tested through mocks. Live provider connectivity remains unverified during this task.
- Browser-level appearance, responsive behaviour and downloaded file contents require manual confirmation.
- The dashboard scans the synthetic order snapshot to calculate shipment alerts. This is appropriate for the current dataset, but larger deployments may benefit from additional aggregation optimizations.

## 15. Final Git working-tree verification

Actual final Git status:

```text
 M requirements.txt
?? .streamlit/config.toml
?? app.py
?? tests/test_app.py
?? views/analytics.py
?? views/buddy.py
?? views/desk.py
```

The tracked-file diff contained only the following dependency addition:

```diff
 google-genai==3.9.0
 python-dotenv==1.2.4
+streamlit==1.68.0
```

`git diff --check` reported no whitespace errors. Git displayed a Windows line-ending conversion warning for `requirements.txt`.

### Protected-file verification

| Protected resource | Status |
|---|---|
| `baseline.py` and `optimized.py` | Unchanged |
| Gemini integration and configuration | Unchanged |
| Retrieval and routing services | Unchanged |
| Knowledge base | Unchanged |
| Evaluation results and manual scores | Unchanged |
| Existing automated tests | Unchanged |
| Synthetic CSV datasets | Unchanged |
| Existing SQLite database | Accessed read-only |
| `AGENTS.md` | Unchanged |
| `AI_NOTES.md` | Unchanged |
| `README.md` | Unchanged |
| Existing AI logs | Unchanged |

No files were deleted, no commits were created, no changes were pushed, and no public deployment was performed.

---

**Final status: Implementation complete, 73/73 automated tests passing, local startup verified, and manual browser inspection pending.**

The application is ready to launch using:

```cmd
python -m streamlit run app.py
```

Work has stopped at the requested application integration phase.

## User

# Task: Premium Daily Brew UI/UX Redesign

The existing Daily Brew Support System is functionally working correctly, and all 73 automated tests are passing.

The current coffee-brown and beige visual theme is not satisfactory. Redesign the entire application's presentation layer to create a visually impressive, modern, premium and professional SaaS-style experience.

This task is exclusively focused on UI/UX improvements. Preserve all existing application functionality.

## 1. New Visual Identity

Replace the existing brown, beige and skin-coloured theme with a premium emerald-green design system.

Use the following colour palette consistently:

- Primary Forest Green: #064E3B
- Primary Emerald Green: #059669
- Hover Green: #047857
- Bright Mint Accent: #34D399
- Soft Mint Surface: #ECFDF5
- Secondary Mint Surface: #D1FAE5
- Main Background: #F8FAFC
- Card Background: #FFFFFF
- Primary Text: #0F172A
- Secondary Text: #64748B
- Border Colour: #E2E8F0

Use appropriate amber, red, blue and green semantic colours for order statuses and alerts.

Remove all unnecessary brown and beige colours from the application.

The final visual identity should communicate freshness, intelligence, reliability and professionalism.

## 2. Overall Design Quality

Create a polished product experience comparable to a modern, professionally designed SaaS customer support platform.

Focus on:

- Excellent visual hierarchy.
- Premium typography using a clean sans-serif font.
- Consistent spacing and alignment.
- Well-designed metric cards.
- Subtle shadows and borders.
- Rounded corners.
- Attractive but restrained gradients.
- Professional icons.
- Smooth hover and focus effects.
- Clear active navigation states.
- Balanced whitespace.
- Visually engaging charts.
- Accessible text contrast.
- Responsive desktop, tablet and mobile layouts.

Avoid:

- Excessive gradients.
- Excessive glassmorphism.
- Unnecessary emojis.
- Generic AI-generated dashboard styling.
- Oversized headings.
- Excessive animations.
- Too many decorative elements.
- Unnecessary empty spaces.
- Low-contrast text.
- Default-looking Streamlit presentation wherever practical.

Use lightweight CSS transitions of approximately 150–250 milliseconds for supported interactive elements. Respect reduced-motion preferences.

## 3. Application Branding and Navigation

Redesign the existing sidebar and application branding.

Create an attractive Daily Brew brand header with a minimal coffee-inspired icon or wordmark.

Use a dark forest-green sidebar with readable white or mint-coloured text.

Improve navigation for:

- Brew Buddy
- Support Desk
- Performance Analytics

Make the currently selected section visually distinguishable.

Use consistent icons, labels, navigation spacing and hover states.

Maintain Streamlit's functional sidebar collapse and responsive behaviour.

## 4. Brew Buddy Redesign

Make Brew Buddy feel like a premium, friendly and intelligent customer-facing assistant.

Implement:

- An attractive welcome hero section.
- A subtle emerald-to-forest-green gradient or soft mint visual treatment.
- A refined assistant identity and avatar.
- Professional welcome typography.
- Attractive starter-question cards or buttons.
- Clear visual distinction between customer and assistant messages.
- Comfortable chat message spacing.
- A modern and clearly visible chat input.
- Refined submit and clear-conversation controls.
- A professional loading indicator.
- Attractive expandable technical response details.
- Clearly designed empty and error states.

Keep the chat experience uncluttered and intuitive.

Retain the existing optimized assistant integration, independent-question behaviour, conversation history, order-status routing and actual response metrics.

Do not generate fake responses or decorative chat messages that appear to be actual assistant outputs.

## 5. Support Desk Redesign

Transform Support Desk into a professional customer support operations dashboard.

### Dashboard Overview

Improve the metric cards for:

- Total orders.
- Total customers.
- Open tickets.
- Closed tickets.
- Delayed shipments.
- Customers with multiple open tickets.

Use consistent icon containers, numeric typography, subtle borders, appropriate colour accents and balanced layouts.

All statistics must continue to come from the actual SQLite database.

### Order Search

Redesign the search experience with:

- A prominent search section.
- Helpful input guidance.
- Professional search and action buttons.
- Clearly structured customer details.
- A visually distinct latest-order section.
- Readable order-history tables or cards.
- Consistent order-status indicators.
- Well-designed empty-result states.

Preserve search by phone number, order ID and AWB.

### Ticket Queue

Improve the existing ticket queue with:

- Well-organized filters.
- Clear ticket selection.
- Compact, readable ticket summaries.
- Attractive pagination controls.
- Distinct priority and alert indicators.
- Professional customer-message presentation.
- A clearly organized latest-order panel.

Use amber or red accents for relevant warnings instead of making every element green.

### Suggested Reply Editor

Create a polished agent reply workspace.

Improve the appearance of:

- Suggested reply text area.
- Reset button.
- Download draft button.
- Customer and order context.
- Draft-not-sent notice.

Preserve existing draft editing, session persistence, ticket-specific isolation and downloadable reply functionality.

## 6. Performance Analytics Redesign

Create an impressive but honest analytics dashboard suitable for demonstrating the project to technical reviewers.

Use professional emerald-green and neutral slate charts to compare the optimized and baseline assistants.

Improve the presentation of:

- Input token reduction.
- Output token reduction.
- Estimated API cost savings.
- Recorded latency improvement.
- Avoided LLM calls.
- Good-answer comparison.

Use the actual evaluation artifacts already available in the repository.

Include visually attractive metric cards, meaningful chart labels, readable comparison tables and clear explanatory captions.

Display the answer-quality limitations professionally and prominently.

Do not hide the difference between 15/15 baseline good answers and 13/15 optimized good answers.

Never modify, exaggerate or fabricate evaluation results.

## 7. Responsive Design and Accessibility

Verify the application at desktop, tablet and narrow mobile widths.

Ensure:

- No clipped text.
- No overlapping controls.
- No unnecessary horizontal scrolling, except where wide data tables require it.
- Readable headings and body text.
- Properly aligned buttons.
- Sufficient colour contrast.
- Visible keyboard-focus states.
- Responsive metric-card layouts.
- Functional sidebar navigation.
- Usable chat input and ticket filters.

Do not use styling that disables native accessibility or Streamlit controls.

## 8. Implementation Approach

Inspect the current files before making changes, especially:

- app.py
- .streamlit/config.toml
- views/buddy.py
- views/desk.py
- views/analytics.py
- tests/test_app.py

Use the installed Streamlit version and its supported theme configuration.

Centralize reusable styling in an appropriate shared presentation module or local stylesheet instead of duplicating CSS across multiple pages.

Prefer native Streamlit components and supported configuration. Use custom CSS carefully where necessary.

Avoid fragile generated CSS class selectors where stable alternatives exist.

Do not interpolate customer-provided content or LLM responses into unsafe HTML.

Do not introduce unnecessary JavaScript, external UI frameworks, remote assets or dependencies.

## 9. Strict Restrictions

- Do not change the application's business logic.
- Do not modify baseline.py or optimized.py.
- Do not modify the Gemini integration.
- Do not modify retrieval or intent routing.
- Do not modify the knowledge base.
- Do not modify the SQLite database or synthetic datasets.
- Do not modify evaluation results, expected answers or manual scores.
- Do not remove existing application functionality.
- Do not introduce another frontend framework.
- Do not make live API requests.
- Do not access or expose credentials.
- Do not modify AGENTS.md, AI_NOTES.md, README.md or existing AI logs.
- Do not weaken or remove automated tests to make them pass.
- Do not commit or push changes.

The existing functionality is already approved. This task must improve presentation without introducing regressions.

## 10. Validation

Run the complete automated test suite:

.venv\Scripts\python.exe -m unittest discover -s tests -v

All existing 73 tests must continue to pass.

If presentation-related widget labels or structures change, update the relevant UI tests only as necessary while preserving their functional assertions.

Verify application startup and all three application sections.

If browser inspection is available, inspect the actual rendered application and correct any visual layout, contrast, spacing or responsiveness problems.

Do not claim browser-level verification unless it was actually performed.

Review the final Git diff and ensure that no protected files have been modified or deleted.

## Final Expected Result

The redesigned Daily Brew Support System should look like a polished, premium, emerald-green SaaS product that is visually impressive enough for a professional software engineering assignment demonstration.

The interface should feel intentionally designed rather than simply recoloured.

Provide a concise final report containing:

- Visual design changes.
- New colour system.
- Improvements made to each application section.
- Files created or modified.
- Responsive design improvements.
- Actual automated test results.
- Startup verification.
- Any remaining limitations.
- Confirmation that all existing business functionality remains unchanged.

Stop after completing the UI/UX redesign.

## Assistant

I’ll inspect the current views, tests, and Streamlit theme settings, then build the shared emerald styling and check what browser verification is available locally.

## Activity

    $ git status --short; Get-Content AGENTS.md,app.py,.streamlit/config.toml,views/buddy.py,views/desk.py,views/analytics.py,tests/test_app.py -Encoding UTF8 | Measure-Object -Line; Get-Content app.py,.streamlit/config.toml; Select-String -Path views/*.py,tests/test_app.py -Pattern '^def |st\.metric|st\.bar_chart|\.assertEqual'; Get-Command node,chrome,msedge,playwright -ErrorAction SilentlyContinue; .venv\Scripts\python.exe -c "import streamlit,importlib.util as u;print(streamlit.__version__,[u.find_spec(p) is not None for p in ('playwright','selenium','websockets','websocket')])"; git ls-files views
     M requirements.txt
    ?? .streamlit/
    ?? app.py
    ?? tests/test_app.py
    ?? views/
    
    1.68.0 [False, False, True, False]
    Lines Words Characters Property
    ----- ----- ---------- --------
      654
    """Local Daily Brew workspace."""
    import streamlit as st
    
    from views import analytics, buddy, desk
    
    st.set_page_config(page_title="Daily Brew", layout="wide")
    sections = {
        "Brew Buddy": buddy.render,
        "Support Desk": desk.render,
        "Performance Analytics": analytics.render,
    }
    with st.sidebar:
        st.header("Daily Brew")
        st.caption("CUSTOMER SUPPORT")
        section = st.radio("Workspace", list(sections), label_visibility="collapsed")
        st.divider()
        st.caption("Local demonstration Â· No access controls")
    
    sections[section]()
    [server]
    address = "127.0.0.1"
    
    [browser]
    gatherUsageStats = false
    
    [client]
    showErrorDetails = "none"
    toolbarMode = "minimal"
    
    [theme]
    base = "light"
    primaryColor = "#80472F"
    backgroundColor = "#FFFCF7"
    secondaryBackgroundColor = "#F3EBDD"
    textColor = "#36241D"
    borderColor = "#DFD4C6"
    baseRadius = "0.55rem"
    showWidgetBorder = true
    headingFontSizes = ["2rem", "1.55rem", "1.18rem", "1rem", "1rem", "1rem"]
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    ✓ • 2.66s

## Activity

    $ Get-Content views/*.py,tests/test_app.py -Encoding UTF8 | Select-String 'st\.|assertEqual|^def '; .venv\Scripts\python.exe -c "from streamlit import config;print([k for k in config.get_config_options() if k.startswith('theme.sidebar')])"; Get-Command 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','C:\Program Files\Google\Chrome\Application\chrome.exe' -ErrorAction SilentlyContinue | Select-Object Name
    
        "Est. INR / 1,000 questions": "estimated_cost_per_1000_inr",
    def number(value):
    def comparison():
    def observations(good):
        st.subheader(f"Manual review · {good} of 15 optimized answers rated good")
                st.text(f"{row['question_id']}   {row['question']}")
                st.text(row["optimized_notes"])
            st.warning("Manual scoring notes are missing or inconsistent.")
    def render():
        st.title("Performance Analytics")
        st.caption("Brew Buddy · Saved evaluation on 15 questions")
            st.warning("Cannot load the comparison. Check eval/summary.json.")
        st.subheader("Reductions from baseline")
        for col, (label, value) in zip(st.columns(4), savings.items()):
        st.write(f"**{avoided} LLM calls avoided** through local order-status replies.")
        st.subheader("Evaluation comparison")
        st.table(table)
        st.caption("Recorded latency covers the LLM call or local routing. "
        st.caption("Paid-tier costs project measured token usage to 1,000 questions "
                columns = st.columns(2)
                st.write(label)
                st.bar_chart({r["Version"]: [r[label]] for r in rows},
    def submit(question):
        st.session_state.pending = question
    def ask():
        submit(st.session_state.question)
    def response(question):
    def show_answer(result):
        with st.chat_message("assistant", avatar=":material/coffee:"):
                st.warning("I couldn't get an answer. Please try again later or "
            st.text(result["answer"])
            with st.expander("Response details"):
                st.caption(f"{scope} · {result['latency_s']:.6f} s · "
    def render():
        state = st.session_state
        title, controls = st.columns([3, 1])
            st.rerun()
        st.write("Welcome to Daily Brew. Ask me about our coffee, brewing or delivery.")
        st.caption("Each question stands alone. For order checks, contact support "
            for column, prompt in zip(st.columns(3), starters):
            st.chat_message("user").text(question)
        st.chat_input("Ask about Daily Brew", key="question", on_submit=ask)
                st.info("Please enter a question.")
            st.chat_message("user").text(question)
            with st.spinner("Checking your question…"):
            st.rerun()
    def overview(db, queue, now):
        for col, (label, number) in zip(st.columns(len(metrics)), metrics.items()):
        st.caption("   •   ".join(f"{s.title()} {counts[s]}" for s in statuses)
        st.caption("Delays use more than seven days since shipment. Counts change "
                   f"with time. Checked {now:%d %b %Y, %H:%M} IST.")
    def customer(person, count):
        st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
        st.badge(f"{count} open tickets", color="orange" if count > 1 else "gray")
    def order_card(order, late, latest=True):
        with st.container(border=True):
            st.text(f"{prefix}   {order['order_id']}   ·   {order['created_at']}")
            st.badge(order["status"].title(), color="green" if
            st.text(f"{order['items']}   ·   ₹{order['total']:,}")
            st.text(f"Courier   {order['courier'] or '—'}   ·   AWB   {order['awb'] or '—'}")
                st.text(f"Shipped   {order['shipped_at']}")
                st.warning("Delayed shipment · More than seven days in transit")
                st.warning("Shipment time missing · Delay unknown")
                st.caption("Within seven days of shipment")
    def search(db, now):
        with st.form("lookup"):
            value = st.text_input("Customer phone, order ID or AWB")
            if st.form_submit_button("Find orders", type="primary"):
                st.session_state.lookup_value = value.strip()
        key = st.session_state.get("lookup_value")
            st.info("Enter a phone number, order ID or AWB using letters and digits.")
            st.info("No orders found. Check the identifier and try again.")
        st.caption(f"{len(orders)} orders · Newest first")
    def save_draft(identifier, widget):
        st.session_state.drafts[identifier] = st.session_state[widget]
    def editor(item):
        drafts = st.session_state.setdefault("drafts", {})
        if st.button("Reset to suggestion"):
            st.session_state[widget] = original
        if widget not in st.session_state:
            st.session_state[widget] = drafts[identifier]
        draft = st.text_area("Reply draft · Not sent", key=widget, height=175,
        st.download_button("Download draft", draft, file_name=f"{identifier}.txt",
    def status(item):
    def queue_view(queue):
        left, middle, right = st.columns(3)
        first, second = st.columns(2)
        late = first.checkbox("Delayed shipments only")
            st.info("No open tickets match. Try clearing a filter.")
        if st.session_state.get("filters") != filters:
            st.session_state.filters = filters
            st.session_state.queue_page = 1
        nav, detail = st.columns([1, 2], gap="large")
            page = st.selectbox(f"{len(matches)} tickets · Page", range(1, pages + 1),
            selected = st.radio("Select ticket", list(by_id), format_func=lambda k:
            st.text(f"{selected}   ·   {ticket['channel']}   ·   {ticket['created_at']}")
            st.caption("CUSTOMER MESSAGE")
            st.text(ticket["message"])
                st.info("No order on file.")
    def render():
        st.title("Support Desk")
        st.info("Demonstration data · Synthetic customer snapshot. Replies stay "
            st.warning("Support database missing. Initialize it from the project folder.")
            st.code("python -m scripts.init_database", language="shell")
                tickets, orders = st.tabs(["Open tickets", "Customer orders"])
            st.error("Could not read the support snapshot. Check the database and try again.")
    from unittest.mock import patch
    def labeled(widgets, label):
    class WebTests(unittest.TestCase):
            self.app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
            self.assertEqual(len(app.metric), 6)
            self.assertEqual(app.metric[0].value,
            self.assertEqual(len(app.table), 1)
            self.request.assert_not_called()
            self.request.assert_not_called()
            self.request.return_value = ("Coffee answer", 31, 9)
            self.assertEqual(len(app.chat_message), 4)
            self.assertEqual(app.text[-1].value, "Coffee answer")
            self.assertEqual(self.answer.call_count, 2)
            self.request.assert_called_once()
            self.request.side_effect = llm_client.LLMError("private detail")
            self.assertEqual(len(app.warning), 2)
            self.request.assert_called_once()
            self.assertEqual(app.text_area[0].value, "Edited reply")
            self.assertEqual(app.text_area[0].value, "Edited reply")
            self.assertEqual(app.text_area[0].value, original)
            self.assertEqual(app.radio[0].value, "T501")
    ['theme.sidebar.primaryColor', 'theme.sidebar.backgroundColor', 'theme.sidebar.secondaryBackgroundColor', 'theme.sidebar.textColor', 'theme.sidebar.redColor', 'theme.sidebar.orangeColor', 'theme.sidebar.yellowColor', 'theme.sidebar.blueColor', 'theme.sidebar.greenColor', 'theme.sidebar.violetColor', 'theme.sidebar.grayColor', 'theme.sidebar.redBackgroundColor', 'theme.sidebar.orangeBackgroundColor', 'theme.sidebar.yellowBackgroundColor', 'theme.sidebar.blueBackgroundColor', 'theme.sidebar.greenBackgroundColor', 'theme.sidebar.violetBackgroundColor', 'theme.sidebar.grayBackgroundColor', 'theme.sidebar.redTextColor', 'theme.sidebar.orangeTextColor', 'theme.sidebar.yellowTextColor', 'theme.sidebar.blueTextColor', 'theme.sidebar.greenTextColor', 'theme.sidebar.violetTextColor', 'theme.sidebar.grayTextColor', 'theme.sidebar.linkColor', 'theme.sidebar.linkUnderline', 'theme.sidebar.codeTextColor', 'theme.sidebar.codeBackgroundColor', 'theme.sidebar.font', 'theme.sidebar.headingFont', 'theme.sidebar.headingFontSizes', 'theme.sidebar.headingFontWeights', 'theme.sidebar.codeFont', 'theme.sidebar.codeFontSize', 'theme.sidebar.codeFontWeight', 'theme.sidebar.baseRadius', 'theme.sidebar.buttonRadius', 'theme.sidebar.paddingTop', 'theme.sidebar.paddingBottom', 'theme.sidebar.borderColor', 'theme.sidebar.dataframeBorderColor', 'theme.sidebar.dataframeHeaderBackgroundColor', 'theme.sidebar.dataframeHeaderTextColor', 'theme.sidebar.showWidgetBorder', 'theme.sidebar.chartCategoricalColors', 'theme.sidebar.chartSequentialColors', 'theme.sidebar.chartDivergingColors']
    
    Name : msedge.exe
    
    
    Name : chrome.exe
    
    
    
    ✓ • 2.13s

## Assistant

I’ll keep the existing widget labels and session keys so the tests continue to exercise the same workflows. The redesign will use native Streamlit controls, a shared stylesheet, and responsive metric cards. Chrome is installed, so I’ll also try local headless browser checks at three widths.

## Activity

    file changes: Completed · 3 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.streamlit\config.toml
    @@ -12,9 +12,19 @@
     base = "light"
    -primaryColor = "#80472F"
    -backgroundColor = "#FFFCF7"
    -secondaryBackgroundColor = "#F3EBDD"
    -textColor = "#36241D"
    -borderColor = "#DFD4C6"
    -baseRadius = "0.55rem"
    +primaryColor = "#047857"
    +backgroundColor = "#F8FAFC"
    +secondaryBackgroundColor = "#FFFFFF"
    +textColor = "#0F172A"
    +borderColor = "#E2E8F0"
    +font = "sans-serif"
    +baseRadius = "0.85rem"
    +buttonRadius = "0.65rem"
    +chartCategoricalColors = ["#64748B", "#059669"]
     showWidgetBorder = true
    -headingFontSizes = ["2rem", "1.55rem", "1.18rem", "1rem", "1rem", "1rem"]
    +headingFontSizes = ["1.85rem", "1.35rem", "1.08rem", "1rem", "1rem", "1rem"]
    +
    +[theme.sidebar]
    +backgroundColor = "#064E3B"
    +secondaryBackgroundColor = "#047857"
    +primaryColor = "#34D399"
    +textColor = "#FFFFFF"
    +borderColor = "#047857"
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\app.py
    @@ -1,2 +1,4 @@
     """Local Daily Brew workspace."""
    +from pathlib import Path
    +
     import streamlit as st
    @@ -5,3 +7,4 @@
     
    -st.set_page_config(page_title="Daily Brew", layout="wide")
    +st.set_page_config(page_title="Daily Brew", page_icon=":material/coffee:", layout="wide")
    +st.html(Path(__file__).parent / "views" / "theme.css")
     sections = {
    @@ -11,8 +14,10 @@
     }
    +icons = dict(zip(sections, ("forum", "support_agent", "monitoring")))
     with st.sidebar:
    -    st.header("Daily Brew")
    -    st.caption("CUSTOMER SUPPORT")
    -    section = st.radio("Workspace", list(sections), label_visibility="collapsed")
    +    st.header(":material/coffee: Daily Brew", anchor=False)
    +    st.caption("SUPPORT WORKSPACE")
    +    section = st.radio("Workspace", list(sections), label_visibility="collapsed",
    +                       format_func=lambda name: f":material/{icons[name]}:  {name}")
         st.divider()
    -    st.caption("Local demonstration · No access controls")
    +    st.caption(":material/laptop_windows: Local demo · No access controls")
     
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\buddy.py
    @@ -38,3 +38,3 @@
             st.text(result["answer"])
    -        with st.expander("Response details"):
    +        with st.expander("Response details", icon=":material/data_usage:"):
                 local = result["input_tokens"] == result["output_tokens"] == 0
    @@ -49,19 +49,30 @@
         history = state.setdefault("history", [])
    -    title, controls = st.columns([3, 1])
    -    title.title("Brew Buddy")
    -    if controls.button("Clear conversation", disabled=not history):
    -        history.clear()
    -        state.pop("pending", None)
    -        st.rerun()
    -    st.write("Welcome to Daily Brew. Ask me about our coffee, brewing or delivery.")
    -    st.caption("Each question stands alone. For order checks, contact support "
    -               "with your order ID. This chat cannot look up orders or transfer you.")
    -    if not history:
    -        starters = ["Where is my order?", "How should I store cold brew?",
    -                    "What does the Classic Cold Brew 6-pack cost?"]
    -        for column, prompt in zip(st.columns(3), starters):
    -            column.button(prompt, on_click=submit, args=(prompt,), width="stretch")
    -    for question, result in history:
    -        st.chat_message("user").text(question)
    -        show_answer(result)
    +    with st.container(key="conversation"):
    +        with st.container(horizontal=True, vertical_alignment="center"):
    +            st.title("Brew Buddy", anchor=False, width="stretch")
    +            if st.button("Clear conversation", disabled=not history,
    +                         icon=":material/restart_alt:"):
    +                history.clear()
    +                state.pop("pending", None)
    +                st.rerun()
    +        if not history:
    +            with st.container(key="welcome"):
    +                st.markdown(":material/coffee:   DAILY BREW ASSISTANT")
    +                st.header("What can I help you with?", anchor=False)
    +                st.write("Ask about our coffee, brewing tips or delivery.")
    +            with st.container(key="starters"):
    +                st.subheader("Try a question", anchor=False)
    +                starters = ["Where is my order?", "How should I store cold brew?",
    +                            "What does the Classic Cold Brew 6-pack cost?"]
    +                icons = ("local_shipping", "kitchen", "sell")
    +                for col, prompt, icon in zip(st.columns(3), starters, icons):
    +                    col.button(prompt, on_click=submit, args=(prompt,),
    +                               icon=f":material/{icon}:", width="stretch")
    +        st.caption(":material/info: Each question stands alone. For order checks, "
    +                   "contact support with your order ID. This chat cannot look up "
    +                   "orders or transfer you.")
    +        for question, result in history:
    +            with st.container(key=f"customer_{len(history)}_{history.index((question, result))}" if False else None):
    +                st.chat_message("user", avatar=":material/person:").text(question)
    +            show_answer(result)
         st.chat_input("Ask about Daily Brew", key="question", on_submit=ask)
    @@ -73,3 +84,3 @@
                 return
    -        st.chat_message("user").text(question)
    +        st.chat_message("user", avatar=":material/person:").text(question)
             with st.spinner("Checking your question…"):

## Activity

    file changes: Completed · 2 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\buddy.py
    @@ -73,4 +73,4 @@
                        "orders or transfer you.")
    -        for question, result in history:
    -            with st.container(key=f"customer_{len(history)}_{history.index((question, result))}" if False else None):
    +        for index, (question, result) in enumerate(history):
    +            with st.container(key=f"customer_{index}"):
                     st.chat_message("user", avatar=":material/person:").text(question)
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -12,2 +12,4 @@
     PAGE_SIZE = 10
    +STATUS_COLORS = {"packed": "orange", "shipped": "blue",
    +                 "delivered": "green", "returned": "red"}
     
    @@ -24,9 +26,13 @@
             "Open tickets": len(queue), "Closed tickets": closed,
    -        "Delayed shipments": ages[True], "Customers with 2+ open": len(multiple),
    +        "Delayed shipments": ages[True], "Customers with 2+ open tickets": len(multiple),
         }
    -    for col, (label, number) in zip(st.columns(len(metrics)), metrics.items()):
    -        col.metric(label, f"{number:,}", border=True)
    -    statuses = ("packed", "shipped", "delivered", "returned")
    -    st.caption("   •   ".join(f"{s.title()} {counts[s]}" for s in statuses)
    -               + f"   •   Shipped with unknown age {ages[None]}")
    +    icons = ("package_2", "group", "inbox", "task_alt", "local_shipping", "flag")
    +    with st.container(key="overview"):
    +        for icon, (label, number) in zip(icons, metrics.items()):
    +            st.metric(f":material/{icon}: {label}", f"{number:,}", border=True)
    +    with st.container(horizontal=True, vertical_alignment="center"):
    +        st.markdown("**Order status**", width="content")
    +        for stage, color in STATUS_COLORS.items():
    +            st.badge(f"{stage.title()}  {counts[stage]}", color=color)
    +        st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
         st.caption("Delays use more than seven days since shipment. Counts change "
    @@ -36,4 +42,6 @@
     def customer(person, count):
    -    st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
    -    st.badge(f"{count} open tickets", color="orange" if count > 1 else "gray")
    +    with st.container(horizontal=True, vertical_alignment="center"):
    +        st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
    +        st.badge(f"{count} open tickets", color="orange" if count > 1 else "gray",
    +                 icon=":material/flag:" if count > 1 else None)
     
    @@ -42,6 +50,7 @@
         with st.container(border=True):
    -        prefix = "Latest order" if latest else "Order"
    -        st.text(f"{prefix}   {order['order_id']}   ·   {order['created_at']}")
    -        st.badge(order["status"].title(), color="green" if
    -                 order["status"] == "delivered" else "gray")
    +        with st.container(horizontal=True, vertical_alignment="center"):
    +            prefix = "Latest order" if latest else "Order"
    +            st.markdown(f":material/inventory_2: **{prefix}**", width="content")
    +            st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
    +        st.text(f"{order['order_id']}   ·   {order['created_at']}")
             st.text(f"{order['items']}   ·   ₹{order['total']:,}")
    @@ -51,3 +60,4 @@
             if late:
    -            st.warning("Delayed shipment · More than seven days in transit")
    +            st.warning("Delayed shipment · More than seven days in transit",
    +                       icon=":material/schedule:")
             elif late is None:
    @@ -60,4 +70,9 @@
         with st.form("lookup"):
    -        value = st.text_input("Customer phone, order ID or AWB")
    -        if st.form_submit_button("Find orders", type="primary"):
    +        st.subheader("Find a customer", anchor=False)
    +        st.caption("Enter one complete identifier to see the customer's full order history.")
    +        field, action = st.columns([4, 1], vertical_alignment="bottom")
    +        value = field.text_input("Customer phone, order ID or AWB",
    +                                 placeholder="Phone number, order ID or tracking number")
    +        if action.form_submit_button("Find orders", type="primary", width="stretch",
    +                                     icon=":material/search:"):
                 st.session_state.lookup_value = value.strip()
    @@ -71,3 +86,4 @@
         if not orders:
    -        st.info("No orders found. Check the identifier and try again.")
    +        st.info("No orders found. Check the identifier and try again.",
    +                icon=":material/search_off:")
             return
    @@ -89,3 +105,5 @@
         drafts.setdefault(identifier, original)
    -    if st.button("Reset to suggestion"):
    +    st.subheader(":material/edit_note: Suggested reply", anchor=False)
    +    controls = st.container(horizontal=True, vertical_alignment="center")
    +    if controls.button("Reset to suggestion", icon=":material/refresh:"):
             drafts[identifier] = original
    @@ -96,4 +114,7 @@
                              on_change=save_draft, args=(identifier, widget))
    -    st.download_button("Download draft", draft, file_name=f"{identifier}.txt",
    -                       mime="text/plain", disabled=not draft.strip(), type="primary")
    +    controls.download_button("Download draft", draft, file_name=f"{identifier}.txt",
    +                             mime="text/plain", disabled=not draft.strip(),
    +                             type="primary", icon=":material/download:")
    +    st.caption("Only you can see this session draft here. Downloading saves a text "
    +               "file and does not send a message.")
     
    @@ -106,3 +127,4 @@
         left, middle, right = st.columns(3)
    -    query = left.text_input("Ticket ID").strip().upper()
    +    query = left.text_input("Ticket ID", placeholder="Search tickets",
    +                            icon=":material/search:").strip().upper()
         stage = middle.selectbox("Latest order status", ["All"] + sorted(
    @@ -123,3 +145,3 @@
         if not matches:
    -        st.info("No open tickets match. Try clearing a filter.")
    +        st.info("No open tickets match. Try clearing a filter.", icon=":material/filter_alt_off:")
             return
    @@ -130,11 +152,11 @@
             st.session_state.queue_page = 1
    -    nav, detail = st.columns([1, 2], gap="large")
    -    with nav:
    +    nav, detail = st.columns([1, 2], gap="medium")
    +    with nav.container(border=True, key="queue"):
             page = st.selectbox(f"{len(matches)} tickets · Page", range(1, pages + 1),
    -                            key="queue_page")
    +                            key="queue_page", format_func=lambda p: f"{p} of {pages}")
             batch = matches[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
             by_id = {t["ticket"]["ticket_id"]: t for t in batch}
    -        selected = st.radio("Select ticket", list(by_id), format_func=lambda k:
    -                            f"{k} · {by_id[k]['customer']['customer_name']}")
    -    with detail:
    +        selected = st.radio("Select ticket", list(by_id),
    +                            format_func=lambda k: ticket_label(by_id[k]))
    +    with detail.container(border=True, key="details"):
             item = by_id[selected]
    @@ -143,4 +165,5 @@
             customer(item["customer"], item["open_count"])
    -        st.caption("CUSTOMER MESSAGE")
    -        st.text(ticket["message"])
    +        with st.container(key="message"):
    +            st.caption(":material/chat_bubble: Customer message")
    +            st.text(ticket["message"])
             if item["latest_order"]:
    @@ -149,3 +172,16 @@
                 st.info("No order on file.")
    -        editor(item)
    +        with st.container(key="editor"):
    +            editor(item)
    +
    +
    +def ticket_label(item):
    +    ticket = item["ticket"]
    +    flags = []
    +    if item["delayed"]:
    +        flags.append(":red[Delayed]")
    +    if item["multiple"]:
    +        flags.append(":orange[Multiple tickets]")
    +    summary = [ticket["channel"].title(), status(item).title(), *flags]
    +    return (f"**{ticket['ticket_id']}** · {item['customer']['customer_name']}  \n"
    +            + " · ".join(summary))
     
    @@ -153,5 +189,5 @@
     def render():
    -    st.title("Support Desk")
    -    st.info("Demonstration data · Synthetic customer snapshot. Replies stay "
    -            "in this session unless downloaded. Nothing is sent.")
    +    st.title("Support Desk", anchor=False)
    +    st.info("Demonstration data · Synthetic orders and tickets. No replies are sent.",
    +            icon=":material/database:")
         if not database.DB.is_file():
    @@ -165,3 +201,4 @@
                 overview(db, queue, now)
    -            tickets, orders = st.tabs(["Open tickets", "Customer orders"])
    +            tickets, orders = st.tabs([":material/inbox: Open tickets",
    +                                       ":material/search: Customer orders"])
                 with orders:

## Assistant

The Support Desk now has status badges, ticket summaries with delay and multiple-ticket flags, and a separate reply workspace. I’ll give the analytics cards and charts the same visual structure and put the manual quality comparison near the top.

## Activity

    file changes: Completed · 2 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\analytics.py
    @@ -50,3 +50,3 @@
     def observations(good):
    -    st.subheader(f"Manual review · {good} of 15 optimized answers rated good")
    +    st.subheader("Manual review", anchor=False)
         try:
    @@ -59,4 +59,5 @@
             for row in misses:
    -            st.text(f"{row['question_id']}   {row['question']}")
    -            st.text(row["optimized_notes"])
    +            with st.container(border=True):
    +                st.text(f"{row['question_id']}   {row['question']}")
    +                st.text(row["optimized_notes"])
         except (OSError, csv.Error, KeyError, ValueError, TypeError):
    @@ -65,5 +66,18 @@
     
    +def chart(label, rows, digits):
    +    """Pair a zero-based bar with a readable value for each measured version."""
    +    maximum = max(row[label] for row in rows) or 1
    +    with st.container(border=True):
    +        st.markdown(f"**{label}**")
    +        for row in rows:
    +            value = row[label]
    +            # Only fixed version names and validated numbers enter this markup.
    +            st.html(f'<div class="measure {row["Version"]}">'
    +                    f'<span>{row["Version"]}</span><b>{value:,.{digits}f}</b>'
    +                    f'<div><i style="width:{value / maximum:.5%}"></i></div></div>')
    +
    +
     def render():
    -    st.title("Performance Analytics")
    -    st.caption("Brew Buddy · Saved evaluation on 15 questions")
    +    st.title("Performance Analytics", anchor=False)
    +    st.caption(":material/experiment: Brew Buddy · Saved evaluation on 15 questions")
         try:
    @@ -73,7 +87,20 @@
             return
    -    st.subheader("Reductions from baseline")
    -    for col, (label, value) in zip(st.columns(4), savings.items()):
    -        col.metric(label, f"{value:.2f}%", border=True)
    -    st.write(f"**{avoided} LLM calls avoided** through local order-status replies.")
    -    st.subheader("Evaluation comparison")
    +    st.subheader("Reductions from baseline", anchor=False)
    +    icons = ("input", "output", "currency_rupee", "timer")
    +    with st.container(key="reductions"):
    +        for icon, (label, value) in zip(icons, savings.items()):
    +            st.metric(f":material/{icon}: {label}", f"{value:.2f}%", border=True)
    +    st.success(f"**{avoided} LLM calls avoided** through local order-status replies.",
    +               icon=":material/call_split:")
    +    with st.container(key="quality"):
    +        baseline, optimized = (row["Good answers / 15"] for row in rows)
    +        st.markdown(f"**Good answers**　 Baseline **{baseline}/15**　 "
    +                    f"Optimized **{optimized}/15**")
    +        observations(optimized)
    +    st.subheader("Per-measure comparison", anchor=False)
    +    st.caption("Each chart starts at zero and uses its own scale.")
    +    with st.container(key="charts"):
    +        for label, key in MEASURES.items():
    +            chart(label, rows, 2 if "tokens" in key else 4)
    +    st.subheader("Evaluation comparison", anchor=False)
         table = []
    @@ -90,10 +117 @@
                    "using the evaluation's rates. They do not show actual API spending.")
    -    for index, label in enumerate(MEASURES):
    -        if index % 2 == 0:
    -            columns = st.columns(2)
    -        with columns[index % 2]:
    -            st.write(label)
    -            st.bar_chart({r["Version"]: [r[label]] for r in rows},
    -                         color=["#653922", "#B9794B"], stack=False,
    -                         x_label="", height=175)
    -    observations(rows[1]["Good answers / 15"])
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -117,4 +117,3 @@
                                  type="primary", icon=":material/download:")
    -    st.caption("Only you can see this session draft here. Downloading saves a text "
    -               "file and does not send a message.")
    +    st.caption("Downloading saves a text file. No message is sent.")
     

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    /* Scoped to the workspace and Streamlit's named component hooks. */
    :root {
      --forest:#064E3B; --emerald:#059669; --hover:#047857; --mint:#34D399;
      --wash:#ECFDF5; --pale:#D1FAE5; --canvas:#F8FAFC; --paper:#FFF;
      --ink:#0F172A; --slate:#64748B; --line:#E2E8F0;
      --lift:0 2px 4px #0f172a05, 0 5px 18px #0f172a04;
    }
    [data-testid="stMainBlockContainer"] {
      max-width: 86rem; padding: 4.4rem clamp(1rem,4vw,3.5rem) 3rem;
    }
    h1,h2,h3 { letter-spacing:-.028em; }
    [data-testid="stMain"] [data-testid="stCaptionContainer"] {color:#475569}
    [data-testid="stSidebar"] h2 {font-size:1.55rem; color:white}
    [data-testid="stSidebar"] h2 [data-testid="stIconMaterial"] {color:var(--mint)}
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
      color:var(--pale); letter-spacing:.035em;
    }
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] label {
      padding:.68rem .62rem; border-radius:.7rem; margin:0; width:100%;
      align-items:center; min-height:2.85rem;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:var(--hover)}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(:checked) {
      background:var(--hover); box-shadow:inset 3px 0 var(--mint);
    }
    [data-testid="stSidebar"] [role="radiogroup"] p {font-weight:550; color:white}
    [data-testid="stSidebar"] [role="radiogroup"] [data-testid="stIconMaterial"] {
      margin-right:.4rem; color:var(--pale);
    }
    button, [role="radiogroup"] label, [data-baseweb="input"], [data-testid="stChatInput"] {
      transition:background-color .18s, box-shadow .18s, border-color .18s;
    }
    button:focus-visible, label:has(input:focus-visible), summary:focus-visible,
    [data-baseweb="input"]:focus-within, [data-testid="stChatInput"]:focus-within {
      outline:3px solid var(--emerald); outline-offset:2px;
    }
    [data-testid="stSidebar"] :focus-visible,
    [data-testid="stSidebar"] label:has(input:focus-visible) {outline-color:var(--mint)}
    [data-testid="stBaseButton-secondary"]:hover {background:var(--wash);color:var(--forest)}
    :is([data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primaryFormSubmit"]):hover {
      background:var(--forest);
    }
    [data-testid="stMetric"], [data-testid="stForm"], .st-key-details, .st-key-queue,
    [data-testid="stTable"], .st-key-charts [data-testid="stVerticalBlockBorderWrapper"] {
      background:var(--paper); box-shadow:var(--lift); border-radius:.9rem;
    }
    .st-key-overview,.st-key-reductions,.st-key-charts {display:grid!important;gap:.85rem}
    .st-key-overview {grid-template-columns:repeat(3,minmax(0,1fr))}
    .st-key-reductions {grid-template-columns:repeat(4,minmax(0,1fr))}
    .st-key-charts {grid-template-columns:repeat(2,minmax(0,1fr))}
    [data-testid="stMetric"] {height:100%;font-variant-numeric:tabular-nums}
    [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
    [data-testid="stMetricLabel"] [data-testid="stIconMaterial"] {
      padding:.42rem; background:var(--wash);color:var(--hover);
      border-radius:.58rem; margin-right:.35rem;
    }
    .st-key-overview > :nth-child(5) [data-testid="stIconMaterial"] {color:#b91c1c;background:#fef2f2}
    .st-key-overview > :nth-child(6) [data-testid="stIconMaterial"] {color:#92400e;background:#fef3c7}
    [data-testid="stMetricValue"] {font-size:1.65rem;font-weight:650;letter-spacing:-.035em}
    .st-key-reductions [data-testid="stMetricValue"] {color:var(--forest)}
    .st-key-conversation {max-width:56rem;margin-inline:auto}
    .st-key-welcome {
      background:linear-gradient(112deg,var(--forest),var(--hover));
      border-radius:1.3rem; padding:clamp(1.35rem,4vw,3rem);
      color:white; gap:.5rem; box-shadow:var(--lift);
    }
    .st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0}
    .st-key-welcome [data-testid="stMarkdown"]:first-child p {color:var(--pale)}
    .st-key-welcome [data-testid="stIconMaterial"] {color:var(--mint)}
    .st-key-starters button {
      background:white; min-height:7rem; justify-content:flex-start; text-align:left;
      padding:1rem;box-shadow:var(--lift);
    }
    .st-key-starters button [data-testid="stIconMaterial"] {color:var(--hover);font-size:1.35rem}
    [data-testid="stChatMessage"] {
      background:white; border:1px solid var(--line); border-radius:1rem;
      padding:1rem; box-shadow:var(--lift); margin-right:5%;
    }
    [class*="st-key-customer_"] [data-testid="stChatMessage"] {
      background:var(--wash); border-color:var(--pale); margin:0 0 0 5%;
    }
    [data-testid="stChatInput"] {
      max-width:56rem; margin-inline:auto; background:white;
      box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;
    }
    [data-testid="stText"] {overflow-wrap:anywhere;line-height:1.55}
    .st-key-queue [role="radiogroup"] label:hover {background:var(--canvas)}
    .st-key-queue [role="radiogroup"] label:has(:checked) {
      background:var(--wash);box-shadow:inset 3px 0 var(--emerald)
    }
    .st-key-queue [role="radiogroup"] p {font-size:.86rem;line-height:1.55}
    .st-key-message,.st-key-quality {padding:1rem;border-radius:.8rem}
    .st-key-message {background:var(--canvas);border-left:3px solid var(--emerald);gap:.25rem}
    .st-key-editor {background:var(--wash);padding:1rem;border-radius:.9rem}
    .st-key-editor textarea {background:white;line-height:1.6}
    .st-key-quality {background:#fffbeb;border:1px solid #fde68a;gap:.55rem}
    .st-key-quality h3 {padding:0;color:#92400e}
    .measure {font-size:.9rem;color:#475569;font-variant-numeric:tabular-nums}
    .measure b {float:right;color:var(--ink)}
    .measure div {background:#f1f5f9;border-radius:5px;margin-top:.4rem}
    .measure i {display:block;height:.64rem;background:var(--slate);border-radius:5px}
    .measure.Optimized i {background:var(--emerald)}
    [data-testid="stTable"] {overflow-x:auto; font-variant-numeric:tabular-nums}
    [data-testid="stTable"] th {background:var(--wash);color:var(--forest)}
    @media (max-width:1150px) {
      .st-key-reductions,.st-key-overview {grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    @media (max-width:760px) {
      .st-key-charts {grid-template-columns:1fr}
      .st-key-starters button {min-height:3.4rem}
      [data-testid="stMetric"] {padding:.7rem}
      [data-testid="stMetricValue"] {font-size:1.4rem}
      [data-testid="stMetricLabel"] [data-testid="stIconMaterial"] {display:block;width:fit-content}
      .st-key-details,.st-key-editor {padding:.7rem}
    }
    @media (max-width:400px) {
      .st-key-overview,.st-key-reductions {grid-template-columns:1fr}
    }
    @media (prefers-reduced-motion:reduce) {
      button,[role="radiogroup"] label,[data-baseweb="input"],[data-testid="stChatInput"] {
        transition:none;
      }
    }

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v
    test_chat (test_app.WebTests.test_chat) ... 2026-12-15 17:06:54.159 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_drafts (test_app.WebTests.test_drafts) ... 2026-12-15 17:06:56.348 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_errors_and_starter (test_app.WebTests.test_errors_and_starter) ... 2026-12-15 17:06:57.061 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_filters (test_app.WebTests.test_filters) ... 2026-12-15 17:06:57.400 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_missing_files (test_app.WebTests.test_missing_files) ... 2026-12-15 17:06:58.012 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_navigation_and_metrics (test_app.WebTests.test_navigation_and_metrics) ... 2026-12-15 17:06:58.199 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_search (test_app.WebTests.test_search) ... 2026-12-15 17:06:58.623 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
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
    test_cli (test_support.Demo.test_cli) ... ok
    test_delays (test_support.Demo.test_delays) ... ok
    test_failed_first_import (test_support.Demo.test_failed_first_import) ... ok
    test_generation (test_support.Demo.test_generation) ... ok
    test_invalid_and_parameterized (test_support.Demo.test_invalid_and_parameterized) ... ok
    test_missing_and_unrelated_database (test_support.Demo.test_missing_and_unrelated_database) ... ok
    test_no_order (test_support.Demo.test_no_order) ... ok
    test_open_tickets (test_support.Demo.test_open_tickets) ... ok
    test_reference (test_support.Demo.test_reference) ... ok
    test_refresh_and_constraints (test_support.Demo.test_refresh_and_constraints) ... ok
    test_reproduce_and_protect (test_support.Demo.test_reproduce_and_protect) ... ok
    test_rollback (test_support.Demo.test_rollback) ... ok
    test_samples (test_support.Demo.test_samples) ... ok
    test_search (test_support.Demo.test_search) ... ok
    test_templates (test_support.Demo.test_templates) ... ok
    test_tie (test_support.Demo.test_tie) ... ok
    
    ----------------------------------------------------------------------
    Ran 73 tests in 9.940s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpqbq5t2xg\eval\archive\20261215T113659694633Z
    ✓ • 14.68s

## Assistant

All 73 tests passed without test changes. I’ll now check the rendered app in an isolated headless Chrome session, including the sidebar, metric grids, ticket queue, and chat input. I’ll use only local pages and the rule-based order question.

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>0 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((940,710));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            shot()
            nav(1);width(1440);shot()
            width(820);shot()
            width(375);shot()
            width(1440);nav(2);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    Traceback (most recent call last):
      File "<stdin>", line 36, in <module>
      File "<stdin>", line 10, in get
    RuntimeError: http://127.0.0.1:19243/json
    ✗ (1) • 51.77s

## Activity

    $ Get-Process -Name chrome,python -ErrorAction SilentlyContinue | Select-Object Name,Id,StartTime -Last 10; .venv\Scripts\python.exe -c "import urllib.request as u;print(u.urlopen('http://127.0.0.1:18543/_stcore/health',timeout=1).status)"
    
    Traceback (most recent call last):
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 1348, in do_open
        h.request(req.get_method(), req.selector, req.data, headers,
      File "C:\Program Files\Python311\Lib\http\client.py", line 1286, in request
        self._send_request(method, url, body, headers, encode_chunked)
      File "C:\Program Files\Python311\Lib\http\client.py", line 1332, in _send_request
        self.endheaders(body, encode_chunked=encode_chunked)
      File "C:\Program Files\Python311\Lib\http\client.py", line 1281, in endheaders
        self._send_output(message_body, encode_chunked=encode_chunked)
      File "C:\Program Files\Python311\Lib\http\client.py", line 1041, in _send_output
        self.send(msg)
      File "C:\Program Files\Python311\Lib\http\client.py", line 979, in send
        self.connect()
      File "C:\Program Files\Python311\Lib\http\client.py", line 945, in connect
        self.sock = self._create_connection(
                    ^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\socket.py", line 851, in create_connection
        raise exceptions[0]
      File "C:\Program Files\Python311\Lib\socket.py", line 836, in create_connection
        sock.connect(sa)
    TimeoutError: timed out
    
    During handling of the above exception, another exception occurred:
    
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 216, in urlopen
        return opener.open(url, data, timeout)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 519, in open
        response = self._open(req, data)
                   ^^^^^^^^^^^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 536, in _open
        result = self._call_chain(self.handle_open, protocol, protocol +
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 496, in _call_chain
        result = func(*args)
                 ^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 1377, in http_open
        return self.do_open(http.client.HTTPConnection, req)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "C:\Program Files\Python311\Lib\urllib\request.py", line 1351, in do_open
        raise URLError(err)
    urllib.error.URLError: <urlopen error timed out>
    Name      Id StartTime
    ----      -- ---------
    chrome 14476 15-12-2026 12:34:19
    chrome 14688 15-12-2026 12:34:36
    chrome 17284 15-12-2026 12:36:26
    chrome 18016 15-12-2026 12:48:57
    chrome 19552 15-12-2026 12:36:57
    chrome 20036 15-12-2026 12:41:26
    chrome 26728 15-12-2026 17:07:45
    chrome 28736 15-12-2026 12:34:23
    chrome 30952 15-12-2026 12:34:19
    chrome 31904 15-12-2026 17:07:48
    
    
    ✗ (1) • 2.02s

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>0 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((940,710));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            shot()
            nav(1);width(1440);shot()
            width(820);shot()
            width(375);shot()
            width(1440);nav(2);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    IMG/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAYEBAUEBAYFBQUGBgYHCQ4JCQgICRINDQoOFRIWFhUSFBQXGiEcFxgfGRQUHScdHyIjJSUlFhwpLCgkKyEkJST/2wBDAQYGBgkICREJCREkGBQYJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCT/wAARCAJmA6wDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwDxyiiitD5IKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD379lD/j78R/8AXOD+bV9EV87/ALKH/H34j/65wfzavoipZ7+A/gr5hRRRSO0KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPfv2UP+PvxH/1zg/m1fRFfO/7KH/H34j/AOucH82r6IqWe/gP4K+YUUUUjtCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD379lD/j78R/8AXOD+bV9EV87/ALKH/H34j/65wfzavoipZ7+A/gr5hRRRSO0KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKQkAZJwKTeOysfwpgOopu/8A2X/Kjf8A7L/lQIdRTd/+y/5Ub/8AZf8AKgB1FN3/AOy/5Ub/APZf8qAHUU3f/sv+VG//AGX/ACoAdRTd/wDsv+VG/wD2X/KgB1FN3/7L/lSghhkHNAxaKKKQBRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRWmvhfX3UMuhaqykZBFnIQR+VU7yxu9Pl8m8tbi1lxnZNGUbHrgigbi1rYgooyPWigQUVIlvNJE0qQyNGhAZ1UlVJ6Antmi4tp7SUw3EMsEq4ykiFWGeeh5oAjoooyPWgAooooAKKKKACiiigAooooAKKKKACiiigAooooA9+/ZQ/wCPvxH/ANc4P5tX0RXzv+yh/wAffiP/AK5wfzavoipZ7+A/gr5hRRRSO0KKKKACiiigAooooA5P4kfEXTvhlokGr6lZ3t3FNcLbLHaBS+5gSPvEDHFZPhb40aV4j8Up4XvND17w/q0sJnhg1W2EXnKAScYJ7Ann0Ncr+1jn/hX2mYfyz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V3EkYVJFdGy25SxT5edmCaW58K+JTPYSJf3Ww3M8lz5dwzMpMwMbDc4G0Rgrt5xnoetFkK539RR3VvNLJDFPFJLEQJEVwWTPTI7Vxuh+H/FNrr8Ut/fvJpyu+V+0MxKxhlh4/2xIWb3jXrU3hrQPEGl3E8T3UUMAkLtK8aSG5JkdiRt2lcqwHzEnP5lWC52NFcP4Et9dhRL25t7vybiKKORLm7Lsz7nLTYYnaNpUbeCfTiuutbi8ldBPZeQpQszeaG2tuwF465HOfwoasMtVBN/rl/3TU9QTf65f900ITAUtIKWgAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPfv2UP+PvxH/1zg/m1fRFfO/7KH/H34j/AOucH82r6IqWe/gP4K+YUUUUjtCiiigAooooAKQ0tIaAFh/1r/7o/rU1Qw/61/8AdH9amoYIKKKKQwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigApk/wDqX+lPpk/+pf6UARU+2+63+8aZT7b7rf7xpiJaKKKQwqM2sBOTDF/3yKkooAAABgcCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAIrnon+9/Q0w96fc9E/wB7+hph70xEsH+pT/dFPpkH+pT/AHRT6QwACjAAA9qKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACoJv9cv8Aump6gm/1y/7ppoTAUtIKWgAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPfv2UP8Aj78R/wDXOD+bV9EV87/sof8AH34j/wCucH82r6IqWe/gP4K+YUUUUjtCiiigAooooAKQ0tIaAFh/1r/7o/rU1Vw/lSbiMgjBx2qT7RF/z0WhgSUVH9oi/wCei/nR9oi/56L+dKwySio/tEX/AD0X86PtEX/PRfzosBJRUf2iL/nov50faIv+ei/nRYCSio/tEX/PRfzo+0Rf89F/OiwElFR/aIv+ei/nR9oi/wCei/nRYCSio/tEX/PRfzo+0Rf89F/OiwElFR/aIv8Anov50faIv+ei/nRYCSio/tEX/PRfzo+0Rf8APRfzosBJRUf2iL/nov50faIv+ei/nRYCSio/tEX/AD0X86PtEX/PRfzosBJTJ/8AUv8ASk+0Rf8APRfzpksyyLsQ7s9T2Ap2ASn233W/3jTKI5BExDcKTkGgRYoqP7RF/wA9F/Oj7RF/z0X86VhklFR/aIv+ei/nR9oi/wCei/nRYCSio/tEX/PRfzo+0Rf89F/OiwElFR/aIv8Anov50faIv+ei/nRYCSio/tEX/PRfzo+0Rf8APRfzosBJRUf2iL/nov50faIv+ei/nRYCSio/tEX/AD0X86PtEX/PRfzosBJRUf2i
    ... command output truncated for persistence ...
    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xH/1zg/m1fRFSz38B/BXzCiiikdoUyL/VJ9BT6ZF/qk+grnr/ABL5/oXDZj+lGT61l6v4jstEvtMs7sS79SnNvCygFVbGfmOeAeB9TVKz8eaDdWt3dvdi1t7W7azMlxhRI6jJK8nI96w543tf+tP80aqnJq6X9f0jocn1oyfWs2TxJosV5DZPqlmLmcqI4vNG59wyuPqOnrUn9t6ZtDfb7baRIwPmDBEfDn/gPf0p8y7i5X2L2T60ZPrWGPF2m3FxpkdjKl7HqFw9sJYXGImWMucj6Dp71buPEej2k88E+p2kctupeZGkAMY45b0+8PrmjmXcPZy2saOT60ZPrWdD4i0e4gaeLU7R4li89nEgwseSNx9BkEfUVXHivTIbcz6hd2tipuJLePfcK2/acZ46e4PTvRzLuHJLsbNFUf7c0vzFj/tC13szoF8wZLIMuPqByfarUE8V1DHPBIskUih0dTkMD0IovcTTW5Jk+poyfWiimIMn1ozRRQAZPrRk+poooAjgt4bVWWCJIg7tIwUYyzHJJ9yakyfWiigAo6UUUAQ/ZIDeC98pftIjMIl/i2E52/TIzU2TRRQAZNGT60UUAGT6mjJHeiigCO4t4buLyriNJY8q21xkZBBB/AgH8KkyfU0UUAHWiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAGQ/6pP90U+mQ/6pP90U+uqn8C9DOW4UUUVYgooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPfv2UP8Aj78R/wDXOD+bV9EV87/sof8AH34j/wCucH82r6IqWe/gP4K+YUUUUjtCmRf6pPoKfTIv9Un0Fc9f4l8/0LhszA8XeFB4oNorXTW6wCXBRcuGZQFZT2KsA34VjyfDu9gspLLT9VjgtpJ97xMrgOnkLHhijAk5Xd1wc813H/LT/gNOrnlSg73W5vGvOKST2OHtfh1PbWohOowswbTW3eSf+XUgnv8AxY/Cmx+AdXhkbydbt4UiS9W1dLc+ZGbht25iWwSp9AK7qik6cX/Xcf1ifc4jSPAF9p2oW9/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w/psOdjNr/wDPQf8AfNG1/wDnoP8Avmn0Uexh/TYc7GbX/wCeg/75o2v/AM9B/wB80+ij2MP6bDnYza//AD0H/fNG1/8AnoP++afRR7GH9NhzsZtf/noP++aNr/8APQf980+ij2MP6bDnYza//PQf980bX/56D/vmn0Uexh/TYc7GbX/56D/vmja//PQf980+ij2MP6bDnYza/wDz0H/fNG1/+eg/75p9FHsYf02HOxm1/wDnoP8Avmja/wDz0H/fNPoo9jD+mw52M2v/AM9B/wB80bX/AOeg/wC+afRR7GH9NhzsZtf/AJ6D/vmja/8Az0H/AHzT6KPYw/psOdjNr/8APQf980bX/wCeg/75p9FHsYf02HOxm1/+eg/75o2v/wA9B/3zT6KPYw/psOdjNr/89B/3zRtf/noP++afRR7GH9NhzsZtf/noP++aNr/89B/3zT6KPYw/psOdjNr/APPQf980bX/56D/vmn0Uexh/TYc7GbX/AOeg/wC+aNr/APPQf980+ij2MP6bDnYza/8Az0H/AHzRtf8A56D/AL5p9FHsYf02HOxm1/8AnoP++aNr/wDPQf8AfNPoo9jD+mw52M2v/wA9B/3zRtf/AJ6D/vmn0Uexh/TYc7GbX/56D/vmja//AD0H/fNPoo9jD+mw52M2v/z0H/fNG1/+eg/75p9FHsYf02HOxm1/+eg/75o2v/z0H/fNPoo9jD+mw52M2v8A89B/3zRtf/noP++afRR7GH9NhzsZtf8A56D/AL5o2v8A89B/3zT6KPYw/psOdjNr/wDPQf8AfNG1/wDnoP8Avmn0Uexh/TYc7GbX/wCeg/75o2v/AM9B/wB80+ij2MP6bDnYza//AD0H/fNG1/8AnoP++afRR7GH9NhzsZtf/noP++aNr/8APQf980+ij2MP6bDnYza//PQf980bMnLMWx26Cn0U1RguguZhRRRWggooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD379lD/j78R/9c4P5tX0RXzv+yh/x9+I/wDrnB/Nq+iKlnv4D+CvmFFFFI7Qoorxe38KeIrjX/EfiHTbWyhm03WLu5tpD5v2u8IhwsGOF8pmI7np0701/X4Ae0UV4xoXiPxrqelWS/21OTe6lZ20sqw77i1Do/nAhoUVQCFwMNtPUmut8S3fin7RoemQyTaXHdXslvLd2jrcSvCsDsHYtGFjYsq9jyapxt/X9dxJ3/r+ux3VFeIReKviFa+H/tYub6+urrRLa9kEloq/ZZDceXKUCp1EeW2kMcjOO1Rav448X2WlWf2XUL25u18y4t5ok8yK5iEyqIn/ANHBkkC7s4Ea4wcmjkd7A3Y90orx/WfGHibT9Q8Srb3l/eG3aOeJre3zDaQC4jV42jMQbzBGXOQzhhkjGBV2y8SeJfEet2tva32oWmm3WsXsazLaeW5tY4EeIAunyhmyNxGTk0KOlwbPU6K8x+GPiDxbrGp3x1u4UukMhmsJQVa3nEmFVR5ShU28fffPBzWTbeLNdl0SxmvNe1mC6nvkj17bYgHR0xJ8sQ8o8FlRdx38HPfNLlC57JRXid74o8f3Gh/akvdQtJrbRZr+Py7Fc3ciXJSIupQ4LxYYoMHntVvVPE/iDRb19M1HxFqUFl/botTqH2VDMbdrLzSFxGQQJMgEKcAY7U+R/wBetgv/AF8rnsNMeaKNkR5ERpDtQMwBY4zgepxXia+O/GYbw2sjapHek2rXCS2wWO8gkuWQuUERIbytrNl0CEjg5xWza3viG5n0rUr+5mmkfXL+BFmsVZLKGKO5EbqAu4E4XLZywwB15HCwXPVqK8Us/GPiJ9Nsob/WNYtrJbqaK/1uC3EwdxCrxiEeSCsbOSCGQkEbd3Oank8SePprRb65nvbK5tLHSrh7OK0XZNLNMUmVsqT9zBKgjaT7UcjFfS57JRQepoqCgooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD8+aKKKs+TCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9+/ZQ/4+/Ef/XOD+bV9EV87/sof8ffiP/rnB/Nq+iKlnv4D+CvmFFFFI7QooooAMn1NFFFABk+po3H1NFFABk+poyfWiigAyfWjJ9TRRQAZPrVW70yzv57S4uYFllspDNbsesblSpI/BiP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
    ✓ • 13.01s

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>0 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((940,710));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            print(js("""['.st-key-starters button','[data-testid=stSidebar] [role=radiogroup] label','.st-key-welcome','[data-testid=stChatInput]'].map(s=>document.querySelector(s)?.outerHTML.slice(0,1200))"""))
            width(375);shot()
            width(1440);nav(1);time.sleep(1)
            print(js("""[document.querySelector('[data-testid=stMetricLabel]').outerHTML.slice(0,1000),document.querySelector('.st-key-details').parentElement.outerHTML.slice(0,400)]"""))
            js('document.querySelector(".st-key-details").scrollIntoView()');time.sleep(.5);shot()
            nav(2);time.sleep(1);js('document.querySelector(".st-key-charts").scrollIntoView()');time.sleep(.5);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    ['<button kind="secondary" data-testid="stBaseButton-secondary" class="st-emotion-cache-coapm9 egyamje2"><div class="st-emotion-cache-ztlrr4 egyamje22"><span data-has-shortcut="false" class="st-emotion-cache-o0vne1 egyamje23"><span class="st-emotion-cache-28gi3v e1s3hou2"><span color="inherit" data-testid="stIconMaterial" aria-hidden="true" translate="no" class="st-emotion-cache-1dkvzay e1vmumty0">local_shipping</span></span><span style="display: contents;"><div class="stMarkdownEllipsis st-emotion-cache-m14rk7 e1ctih3t0" data-testid="stMarkdownContainer"><p>Where is my order?</p></div></span></span></div></button>', '<label data-testid="stRadioOption" data-react-aria-pressable="true" class="st-emotion-cache-1x8hyrd ex50key2" data-rac="" data-selected="true"><span style="border: 0px; clip: rect(0px, 0px, 0px, 0px); clip-path: inset(50%); height: 1px; margin: -1px; overflow: hidden; padding: 0px; position: absolute; width: 1px; white-space: nowrap;"><input data-react-aria-pressable="true" tabindex="0" type="radio" name="react-aria2687138237-:rj:" value="0" checked="" title=""></span><div class="st-emotion-cache-19nzcwv ex50key3"><div class="st-emotion-cache-bxlmfk ex50key4"><div class="st-emotion-cache-16jqfj2 ex50key5"></div></div><div class="st-emotion-cache-11sn2ke e1ctih3t0" data-testid="stMarkdownContainer"><p><span role="img" aria-label="forum icon" translate="no" style="display: inline-block; font-family: &quot;Material Symbols Rounded&quot;; font-weight: 400; user-select: none; vertical-align: bottom; white-space: nowrap; overflow-wrap: normal;">forum</span>  Brew Buddy</p></div></div></label>', '<div direction="column" overflow="visible" height="auto" class="stVerticalBlock st-key-welcome st-emotion-cache-1ndq807 e71322m4" data-testid="stVerticalBlock" data-test-wrap="false" data-test-scroll-behavior="normal"><div class="stElementContainer element-container st-emotion-cache-17rxzwy e71322m1" data-testid="stElementContainer" data-stale="false" width="100%" height="auto" overflow="visible"><div class="stMarkdown" data-testid="stMarkdown"><div class="st-emotion-cache-k2h9z6 ef3bkur2"><div class="st-emotion-cache-ifdq9o e1ctih3t0" data-testid="stMarkdownContainer"><p><span role="img" aria-label="coffee icon" translate="no" style="display: inline-block; font-family: &quot;Material Symbols Rounded&quot;; font-weight: 400; user-select: none; vertical-align: bottom; white-space: nowrap; overflow-wrap: normal;">coffee</span>   DAILY BREW ASSISTANT</p></div></div></div></div><div class="stElementContainer element-container st-emotion-cache-17rxzwy e71322m1" data-testid="stElementContainer" data-stale="false" width="100%" height="auto" overflow="visible"><div class="stHeading" data-testid="stHeading"><div data-testid="stMarkdownContainer" class="st-emotion-cache-ifdq9o e1ctih3t0"><di', '<div class="stChatInput st-emotion-cache-1ab1jlb e1lue5k30" data-testid="stChatInput"><div class="st-emotion-cache-16hxpr9 e1lue5k31"><div class="st-emotion-cache-1wp6n47 e1lue5k33"><div class="st-emotion-cache-dx87ye e1lue5k34"><textarea data-testid="stChatInputTextArea" placeholder="Ask about Daily Brew" aria-label="Ask about Daily Brew" rows="1" class="st-emotion-cache-1w7icgb e1lue5k312" style=""></textarea></div><div class="st-emotion-cache-1p0pcv1 e1lue5k310"><div data-testid="stChatInputWaveform" class="st-emotion-cache-1nltouh e1lue5k311"><div></div></div></div><div class="st-emotion-cache-137ctyu e1lue5k35"></div><div class="st-emotion-cache-k1jj38 e1lue5k36"><button disabled="" data-testid="stChatInputSubmitButton" aria-label="Send message" class="st-emotion-cache-4ph068 e1lue5k39"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor" xmlns="http://www.w3.org/2000/svg" color="inherit" class="e1s3hou1 st-emotion-cache-nsoqg8 ex0cdmw0"><path fill="none" d="M0 0h24v24H0V0z"></path><path d="M13 19V7.83l4.88 4.88c.39.39 1.03.39 1.42 0a.996.996 0 000-1.41l-6.59-6.59a.996.996 0 00-1.41 0l-6.6 6.58a.996.996 0 101.41 1.41L11 7.83V19c0 .55.45 1 1 1s1-.45']
    375 []
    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
    ... command output truncated for persistence ...
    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
    ✓ • 15.59s

## Activity

    $ .venv\Scripts\python.exe -c "import streamlit as st,inspect;print(inspect.signature(st.button));print(inspect.signature(st.radio))"; git status --short -uall
    (label: 'str', key: 'Key | None' = None, help: 'str | None' = None, on_click: 'WidgetCallback | None' = None, args: 'WidgetArgs | None' = None, kwargs: 'WidgetKwargs | None' = None, *, type: "Literal['primary', 'secondary', 'tertiary']" = 'secondary', icon: 'str | None' = None, icon_position: 'IconPosition' = 'left', disabled: 'bool' = False, use_container_width: 'bool | None' = None, width: 'Width' = 'content', shortcut: 'str | None' = None, wrap: 'bool | None' = None) -> 'bool'
    (label: 'str', options: 'OptionSequence[T]', index: 'int | None' = 0, format_func: 'Callable[[Any], Any]' = <class 'str'>, key: 'Key | None' = None, help: 'str | None' = None, on_change: 'WidgetCallback | OnChangeMode | None' = 'rerun', args: 'WidgetArgs | None' = None, kwargs: 'WidgetKwargs | None' = None, *, disabled: 'bool' = False, horizontal: 'bool' = False, captions: 'Sequence[str] | None' = None, label_visibility: 'LabelVisibility' = 'visible', width: 'Width' = 'content', bind: 'BindOption' = None, persist_state: 'PersistStateOption' = None) -> 'T | None'
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    ?? views/theme.css
    ✓ • 1.92s

## Assistant

Chrome showed a clipped starter question on desktop and cramped ticket controls at tablet width. I’ll enable wrapping, stack the queue and filters when the workspace gets narrow, and adjust icon styling to match the markup Streamlit actually renders.

## Activity

    file changes: Completed · 4 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\app.py
    @@ -18,3 +18,3 @@
         st.caption("SUPPORT WORKSPACE")
    -    section = st.radio("Workspace", list(sections), label_visibility="collapsed",
    +    section = st.radio("Workspace", list(sections), label_visibility="collapsed", width="stretch",
                            format_func=lambda name: f":material/{icons[name]}:  {name}")
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\buddy.py
    @@ -69,3 +69,3 @@
                         col.button(prompt, on_click=submit, args=(prompt,),
    -                               icon=f":material/{icon}:", width="stretch")
    +                               icon=f":material/{icon}:", width="stretch", wrap=True)
             st.caption(":material/info: Each question stands alone. For order checks, "
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -44,3 +44,4 @@
             st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
    -        st.badge(f"{count} open tickets", color="orange" if count > 1 else "gray",
    +        label = "open ticket" if count == 1 else "open tickets"
    +        st.badge(f"{count} {label}", color="orange" if count > 1 else "gray",
                      icon=":material/flag:" if count > 1 else None)
    @@ -157,3 +158,3 @@
             by_id = {t["ticket"]["ticket_id"]: t for t in batch}
    -        selected = st.radio("Select ticket", list(by_id),
    +        selected = st.radio("Select ticket", list(by_id), width="stretch",
                                 format_func=lambda k: ticket_label(by_id[k]))
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -11,6 +11,6 @@
     h1,h2,h3 { letter-spacing:-.028em; }
    -[data-testid="stMain"] [data-testid="stCaptionContainer"] {color:#475569}
    +[data-testid="stMain"] [data-testid="stCaptionContainer"] p {color:#475569}
     [data-testid="stSidebar"] h2 {font-size:1.55rem; color:white}
    -[data-testid="stSidebar"] h2 [data-testid="stIconMaterial"] {color:var(--mint)}
    -[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    +[data-testid="stSidebar"] h2 [role="img"] {color:var(--mint);margin-right:.3rem}
    +[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
       color:var(--pale); letter-spacing:.035em;
    @@ -26,3 +26,3 @@
     [data-testid="stSidebar"] [role="radiogroup"] p {font-weight:550; color:white}
    -[data-testid="stSidebar"] [role="radiogroup"] [data-testid="stIconMaterial"] {
    +[data-testid="stSidebar"] [role="radiogroup"] [role="img"] {
       margin-right:.4rem; color:var(--pale);
    @@ -43,3 +43,3 @@
     [data-testid="stMetric"], [data-testid="stForm"], .st-key-details, .st-key-queue,
    -[data-testid="stTable"], .st-key-charts [data-testid="stVerticalBlockBorderWrapper"] {
    +[data-testid="stTable"], .st-key-charts > * > [data-testid="stVerticalBlock"] {
       background:var(--paper); box-shadow:var(--lift); border-radius:.9rem;
    @@ -52,3 +52,3 @@
     [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
    -[data-testid="stMetricLabel"] [data-testid="stIconMaterial"] {
    +[data-testid="stMetricLabel"] [role="img"] {
       padding:.42rem; background:var(--wash);color:var(--hover);
    @@ -56,4 +56,4 @@
     }
    -.st-key-overview > :nth-child(5) [data-testid="stIconMaterial"] {color:#b91c1c;background:#fef2f2}
    -.st-key-overview > :nth-child(6) [data-testid="stIconMaterial"] {color:#92400e;background:#fef3c7}
    +.st-key-overview > :nth-child(5) [role="img"] {color:#b91c1c;background:#fef2f2}
    +.st-key-overview > :nth-child(6) [role="img"] {color:#92400e;background:#fef3c7}
     [data-testid="stMetricValue"] {font-size:1.65rem;font-weight:650;letter-spacing:-.035em}
    @@ -66,5 +66,7 @@
     }
    -.st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0}
    -.st-key-welcome [data-testid="stMarkdown"]:first-child p {color:var(--pale)}
    -.st-key-welcome [data-testid="stIconMaterial"] {color:var(--mint)}
    +.st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0 0 .5rem}
    +.st-key-welcome > :first-child p {color:var(--pale);font-size:.82rem;letter-spacing:.09em}
    +.st-key-welcome [role="img"] {
    +  color:var(--mint);font-size:1.5rem; margin-right:.4rem;
    +}
     .st-key-starters button {
    @@ -73,3 +75,7 @@
     }
    -.st-key-starters button [data-testid="stIconMaterial"] {color:var(--hover);font-size:1.35rem}
    +.st-key-starters button [data-testid="stIconMaterial"] {
    +  color:var(--hover);font-size:1.35rem;background:var(--wash);padding:.6rem;border-radius:.75rem
    +}
    +.st-key-starters button [data-has-shortcut] {flex-direction:column;align-items:start;gap:.6rem}
    +.st-key-starters button p {font-weight:550;text-align:left}
     [data-testid="stChatMessage"] {
    @@ -83,4 +89,5 @@
       max-width:56rem; margin-inline:auto; background:white;
    -  box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;
    +  box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;border-radius:1rem;
     }
    +[data-testid="stChatInputSubmitButton"]:enabled {background:var(--hover);color:white}
     [data-testid="stText"] {overflow-wrap:anywhere;line-height:1.55}
    @@ -107,11 +114,21 @@
     }
    -@media (max-width:760px) {
    +@media (min-width:761px) and (max-width:1050px) {
    +  [data-testid="stMain"] [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]) {
    +    flex-direction:column;
    +  }
    +  [data-testid="stMain"] [data-testid="stColumn"] {width:100%;flex:auto}
    +}
    +@media (max-width:1050px) {
       .st-key-charts {grid-template-columns:1fr}
       .st-key-starters button {min-height:3.4rem}
    +  .st-key-starters button [data-has-shortcut] {flex-direction:row;align-items:center}
    +  .st-key-queue [role="radiogroup"] {max-height:16rem;overflow-y:auto;padding:.35rem}
    +}
    +@media (max-width:760px) {
       [data-testid="stMetric"] {padding:.7rem}
       [data-testid="stMetricValue"] {font-size:1.4rem}
    -  [data-testid="stMetricLabel"] [data-testid="stIconMaterial"] {display:block;width:fit-content}
    +  [data-testid="stMetricLabel"] [role="img"] {display:block!important;width:fit-content}
       .st-key-details,.st-key-editor {padding:.7rem}
     }
    -@media (max-width:400px) {
    +@media (max-width:355px) {
       .st-key-overview,.st-key-reductions {grid-template-columns:1fr}

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((790,580));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            shot()
            width(820);shot()
            width(375)
            js('document.querySelector(".st-key-starters button").click()');time.sleep(1);shot()
            width(1440);nav(1);time.sleep(.5);shot()
            width(820)
            js('document.querySelector("[role=tablist]").scrollIntoView({block:"center"})');time.sleep(.5);shot()
            width(375);js('document.querySelector(".st-key-details").scrollIntoView()');time.sleep(.5);shot()
            js('document.querySelectorAll("[role=tab]")[1].click()');time.sleep(.5);shot()
            nav(2);time.sleep(1);width(375);shot()
            width(820);width(1440)
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    IMG/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAYEBAUEBAYFBQUGBgYHCQ4JCQgICRINDQoOFRIWFhUSFBQXGiEcFxgfGRQUHScdHyIjJSUlFhwpLCgkKyEkJST/2wBDAQYGBgkICREJCREkGBQYJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCT/wAARCAIEAxYDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwDxyiiitD5IKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/ZZ/5HbU/+wcf/AEYlfT9fMH7LP/I7an/2Dj/6MSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/AGWf+R21P/sHH/0YlfT9fMH7LP8AyO2p/wDYOP8A6MSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/ZZ/5HbU/wDsHH/0YlfT9fMH7LP/ACO2p/8AYOP/AKMSvp+pZ7uXfwfmFFFFI7wooooAKKKKACigcmvILz9oUWSavfSeC9Vk0XR9QbT7zUYrmIiNwwXOwkMRyPz600ruyF5nr9FYdx458MWk629xr2nw3DSRQiCSYCTfKMxrt65YHIFNi8e+FJ9RvNNi8R6U97ZI0lzAtypeJVGWJGew6+lFmBvUVlQeK9AuZNOjh1mwkfU1L2SrMpN0o6lP7wHtVXU/GmlWnhXVvEdjPDqltpkUzyC1lB3NGMsmegPah6bjWpv0V5f4Z+N41rWNAsNT8J6nosXiKJpdNu5Z4pY5wF3c7TlePX1FdsnjTw1JZ216mvaa1rdz/ZbeYTrslm6eWp7t7U3FoV0bVFeb/FP4yaX4E06dNMvdJ1DXIJ4Y5NNkuPnRHYAkqpzkZq98SvippHgPQtQkTUNLk16C1+0waZPOFeXp/CDnpk/hSs7XH1sd1RXP+G/Gema5pUVw9/ZR3sdjDeXtusozaq8YfLA8hcHqe1a+najZ6vYw3+n3UN3aTruinhbcjj1B7ihpp2Yk7q5ZooopDCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACkJAGScUtNPMgz2GaYB5i+/5Gjevv8AkaZc3MVpA887iONBlmPanRSpNGskTq6NyGU5BoAXevv+Ro3r7/kaiF5btJ5ayAtu2cA4zzxn8DUokQ9HU5Gevb1oEG9ff8jRvX3/ACNBdB1dRkZ69vWjeuQNy5POM0DDevv+Ro3r7/kaN6DOWXjk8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hiMc55CnHatC3uUuldo84SRozn1U4NRR6VYxpGgtYSIo/JUsgJCYxjP5/nUtvZ29qMW8EUQxj5FA4zn+p/OgCaiiikMKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD8+aKKKs+TCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPZ/2Wf8AkdtT/wCwcf8A0YlfT9fMH7LP/I7an/2Dj/6MSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/ZZ/5HbU/+wcf/AEYlfT9fMH7LP/I7an/2Dj/6MSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/AGWf+R21P/sHH/0YlfT9fMH7LP8AyO2p/wDYOP8A6MSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/ZZ/5HbU/wDsHH/0YlfT9fMH7LP/ACO2p/8AYOP/AKMSvp+pZ7uXfwfmFFFFI7wooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA9n/ZZ/wCR21P/ALBx/wDRiV9P18wfss/8jtqf/YOP
    ... command output truncated for persistence ...
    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
    375 [['DIV', 331, 392]]
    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
    820 []
    1440 []
    ✓ • 17.47s

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -21,2 +21,6 @@
     }
    +:is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"],
    +:is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] > div {
    +  width:100%;max-width:100%;flex-wrap:nowrap;
    +}
     [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:var(--hover)}
    @@ -81,2 +85,3 @@
     [data-testid="stChatMessage"] {
    +  width:95%;
       background:white; border:1px solid var(--line); border-radius:1rem;
    @@ -115,4 +120,4 @@
     @media (min-width:761px) and (max-width:1050px) {
    -  [data-testid="stMain"] [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]) {
    -    flex-direction:column;
    +  [data-testid="stMain"] [data-testid="stHorizontalBlock"]:has([data-testid="stColumn"]) {
    +    flex-direction:column!important;flex-wrap:nowrap;
       }
    @@ -124,3 +129,5 @@
       .st-key-starters button [data-has-shortcut] {flex-direction:row;align-items:center}
    -  .st-key-queue [role="radiogroup"] {max-height:16rem;overflow-y:auto;padding:.35rem}
    +  .st-key-queue [data-testid="stRadio"] {max-height:17rem;overflow-y:auto;padding:.35rem}
    +  .st-key-queue [role="radiogroup"] label {flex-shrink:0}
    +  .st-key-starters [data-testid="stColumn"] {min-width:100%}
     }

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((790,580));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            width(820);shot()
            nav(1);time.sleep(.6)
            for w in (820,375,1440):
             width(w)
             js('document.querySelector(".st-key-queue").scrollIntoView({block:"center"})')
             time.sleep(.4)
             print(js("""[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3).slice(-4).map(e=>[e.outerHTML.slice(0,100),e.clientWidth,e.scrollWidth])"""))
             shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    820 []
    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
    ... command output truncated for persistence ...
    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0/uiq/wC8/wCejUfvP+ejUWCy7Fjy0/uijy0/uiq/7z/no1H7z/no1FgsuxY8tP7oo8tP7oqv+8/56NR+8/56NRYLLsWPLT+6KPLT+6Kr/vP+ejUfvP8Ano1FgsuxY8tP7oo8tP7oqv8AvP8Ano1H7z/no1FgsuxY8tP7oo8tP7oqv+8/56NR+8/56NRYLLsWQoXoAKUkAZJwBVX95/z0ajazfeYsPQ0WGKnOT6kmn0gFLQAUUUUAFFFFAH580UUVZ8mFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAez/ss/wDI7an/ANg4/wDoxK+n6+YP2Wf+R21P/sHH/wBGJX0/Us93Lv4PzCkNLRSO8SNgspz/ABAYqeq7KCMHpTdh7O3/AH0aALVFVdrf33/76NG1v77/APfRosFy1RVXa399/wDvo0bW/vv/AN9GiwXLVFVdrf33/wC+jRtb++//AH0aLBctUVV2t/ff/vo0bW/vv/30aLBctUVV2t/ff/vo0bW/vv8A99GiwXLVFVdrf33/AO+jRtb++/8A30aLBctUVV2t/ff/AL6NG1v77/8AfRosFy1RVXa399/++jRtb++//fRosFy1RVXa399/++jRtb++/wD30aLBctUVV2t/ff8A76NGw93Y/wDAjRYLj5GDy8chRigUiqAMDpTqACkxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAmKMUtFACYoxS0UAJijFLRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAHs/wCyz/yO2p/9g4/+jEr6fr5g/ZZ/5HbU/wDsHH/0YlfT9Sz3cu/g/MKKKKR3hSYpaKAExRilooATFGKWigBMUYpaKAExRilooATFGKWigBMUYpaKAExRilooATFGKWigBMUYpaKAExRilooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD2f9ln/AJHbU/8AsHH/ANGJX0/RRUs93Lv4PzCiiikd4UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAH/9k=
    ✓ • 13.78s

## Assistant

The browser recheck confirmed that the starter questions now wrap and the ticket queue stays within the page at 1440, 820, and 375 pixels. I also verified the local order-status reply in Chrome. I’ll rerun the full suite and review the Git changes now.

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v; git diff --check; git diff HEAD; git status --short --untracked-files=all; Select-String -Path views/*.py,views/theme.css,.streamlit/config.toml -Pattern "80472F|653922|B9794B|FFFCF7|unsafe_allow_html"
    test_chat (test_app.WebTests.test_chat) ... 2026-12-15 17:15:10.877 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_drafts (test_app.WebTests.test_drafts) ... 2026-12-15 17:15:12.173 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_errors_and_starter (test_app.WebTests.test_errors_and_starter) ... 2026-12-15 17:15:12.726 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_filters (test_app.WebTests.test_filters) ... 2026-12-15 17:15:12.879 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_missing_files (test_app.WebTests.test_missing_files) ... 2026-12-15 17:15:13.342 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_navigation_and_metrics (test_app.WebTests.test_navigation_and_metrics) ... 2026-12-15 17:15:13.501 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_search (test_app.WebTests.test_search) ... 2026-12-15 17:15:13.821 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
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
    test_cli (test_support.Demo.test_cli) ... ok
    test_delays (test_support.Demo.test_delays) ... ok
    test_failed_first_import (test_support.Demo.test_failed_first_import) ... ok
    test_generation (test_support.Demo.test_generation) ... ok
    test_invalid_and_parameterized (test_support.Demo.test_invalid_and_parameterized) ... ok
    test_missing_and_unrelated_database (test_support.Demo.test_missing_and_unrelated_database) ... ok
    test_no_order (test_support.Demo.test_no_order) ... ok
    test_open_tickets (test_support.Demo.test_open_tickets) ... ok
    test_reference (test_support.Demo.test_reference) ... ok
    test_refresh_and_constraints (test_support.Demo.test_refresh_and_constraints) ... ok
    test_reproduce_and_protect (test_support.Demo.test_reproduce_and_protect) ... ok
    test_rollback (test_support.Demo.test_rollback) ... ok
    test_samples (test_support.Demo.test_samples) ... ok
    test_search (test_support.Demo.test_search) ... ok
    test_templates (test_support.Demo.test_templates) ... ok
    test_tie (test_support.Demo.test_tie) ... ok
    
    ----------------------------------------------------------------------
    Ran 73 tests in 6.955s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpyq713ttr\eval\archive\20261215T114514601157Z
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    diff --git a/requirements.txt b/requirements.txt
    index 52dc311..8971a98 100644
    --- a/requirements.txt
    +++ b/requirements.txt
    @@ -1,2 +1,3 @@
     google-genai==3.9.0
     python-dotenv==1.2.4
    +streamlit==1.68.0
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    ?? views/theme.css
    ✓ • 9.76s

## Assistant

# Daily Brew UI/UX Redesign — Complete

The application has been redesigned with a premium emerald-green SaaS visual identity across all three sections.

**All 73 automated tests pass.** Browser-level inspection was also completed using headless Chrome at desktop, tablet and mobile widths.

## 1. Visual design changes

- Dark forest-green sidebar with branded navigation, icons and highlighted active states.
- Emerald primary actions and soft mint surfaces.
- White cards with subtle shadows, borders and rounded corners.
- Improved typography, spacing and visual hierarchy.
- Semantic colour indicators for statuses and alerts.
- Keyboard-focus indicators and 180ms transitions with reduced-motion support.

The previous brown and beige palette has been removed.

## 2. Section improvements

| Section | Improvements |
|---|---|
| **Brew Buddy** | Gradient welcome hero, coffee-inspired assistant identity, starter-question cards, differentiated chat messages, refined input and response details. |
| **Support Desk** | Responsive metric cards, status badges, enhanced search, organized filters, ticket summaries, priority indicators, customer-message panels and mint-accented draft editor. |
| **Performance Analytics** | Reduction metric cards, emerald and slate comparison charts, labelled measurements, clearer tables and prominent answer-quality limitations. |

Analytics continues to display the actual **15/15 baseline versus 13/15 optimized** results, including both documented answer omissions.

## 3. Files changed

| File | Change |
|---|---|
| `.streamlit/config.toml` | Updated visual theme |
| `app.py` | Redesigned branding and sidebar navigation |
| `views/theme.css` | Created centralized responsive stylesheet |
| `views/buddy.py` | Redesigned assistant presentation |
| `views/desk.py` | Redesigned support workspace |
| `views/analytics.py` | Redesigned evaluation dashboard |

No new dependencies were installed. Existing Streamlit 1.68.0 was retained.

## 4. Browser and responsive verification

Actual rendered application inspection was performed using headless Chrome.

| Viewport | Verification |
|---|---|
| Desktop — 1440px | Passed |
| Tablet — 820px | Passed |
| Mobile — 375px | Passed |

During browser inspection, I identified and corrected three presentation issues:

- Truncated starter-question text.
- Cramped tablet layouts.
- Horizontal overflow in the narrow ticket queue.

The corrected layouts were inspected again. The sidebar, responsive cards, ticket workspace, chat messages and analytics were rendered successfully.

The local deterministic order-status response was also verified in Chrome without calling Gemini.

## 5. Automated testing

Executed the requested command:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Actual final result:

```text
Ran 73 tests in 6.955s

OK
```

| Validation | Result |
|---|---|
| Existing automated tests | 73/73 passed |
| Failed tests | 0 |
| Tests weakened or removed | 0 |
| Application startup | Passed |
| Streamlit health endpoint | HTTP 200 |
| All three sections | Passed |
| Live Gemini requests | 0 |

## 6. Business functionality and Git verification

All existing business functionality remains unchanged, including:

- Optimized assistant integration and deterministic routing.
- Conversation history and duplicate-call prevention.
- SQLite queries and shipment-delay calculations.
- Customer search and ticket filtering.
- Draft persistence, isolation and downloading.
- Evaluation measurements and manual scoring.

Final Git status and diff were reviewed. No protected files were modified or deleted. The existing `requirements.txt` modification from the previous integration task remains unchanged.

No commits or pushes were performed.

## 7. Launch the redesigned application

From the project directory in Windows CMD:

```cmd
.venv\Scripts\activate
python -m streamlit run app.py
```

Open **http://127.0.0.1:8501**.

## 8. Remaining limitations

- Browser verification used emulated viewport widths in Chrome. Physical mobile devices and other browsers were not tested.
- The shared stylesheet uses Streamlit component hooks that may require review after future Streamlit upgrades.
- A full accessibility audit was not performed.

**The UI/UX redesign is complete, browser-inspected and regression-tested.** No live API expenditure was incurred.

## User

# Task: Final Premium UI/UX Refinement — Layout, Typography and Spacing

The current emerald-green colour theme of the Daily Brew Support System is approved. All existing functionality is working correctly, and responsive behaviour is satisfactory.

However, the current application still contains excessive whitespace, oversized containers, inconsistent typography, unnecessary padding and default-looking Streamlit elements.

Refine the entire presentation layer to achieve a compact, polished, modern and professionally designed SaaS product.

Do not simply change colours again. Focus on genuine layout and usability improvements.

## 1. Preserve the Existing Colour Theme

Retain the current forest-green, emerald-green, mint and white colour palette.

Do not return to brown, beige or coffee-coloured backgrounds.

Maintain consistent semantic colours for warnings, errors and order statuses.

Improve secondary text contrast wherever necessary.

## 2. Modern Typography System

Replace the existing generic-looking typography with Inter as the preferred font, provided it can be loaded reliably using the existing application setup.

Use a modern system sans-serif fallback if Inter is unavailable. Avoid introducing unnecessary external dependencies or unreliable remote font requests.

Apply a consistent typography hierarchy:

- Brand name: 22–24px, weight 650–700.
- Main page headings: 28px, weight 600–650.
- Section headings: 18–20px, weight 600.
- Card headings: 14–15px, weight 500–600.
- Metric values: 28–32px, weight 600–700.
- General body text: 14–15px, weight 400.
- Chat messages: 15–16px with comfortable line height.
- Navigation labels: 14px, weight 500.
- Input labels: 13–14px, weight 500.
- Secondary text and captions: 12–13px.
- Table text: 13–14px.

Avoid excessively bold typography.

Use approximately 1.5 line height for normal content and consistent letter spacing.

Ensure all text remains readable and accessible.

## 3. Eliminate Unnecessary Whitespace

This is a major priority.

Inspect the entire application for excessive Streamlit default spacing.

Reduce:

- Excessive top-level page padding.
- Large gaps between headings and content.
- Unnecessary margins between sections.
- Oversized card padding.
- Excessive sidebar spacing.
- Empty space surrounding tables and forms.
- Unnecessarily tall information banners.
- Excessive vertical gaps between widgets.

Use a consistent spacing system based on 4px, 8px, 12px, 16px, 24px and 32px.

Target desktop page padding of approximately 24–32px horizontally and 20–28px vertically, adapting appropriately for smaller screens.

Use compact but comfortable spacing rather than making the interface cramped.

Important content and primary controls should be visible earlier in the viewport.

Do not eliminate useful whitespace that supports readability.

## 4. Sidebar Refinement

The existing sidebar is visually too wide and contains unnecessary vertical space.

Redesign it as a compact professional navigation sidebar.

Requirements:

- Target desktop width of approximately 240–260px where supported.
- Reduce excessive top padding.
- Keep the Daily Brew brand and coffee icon aligned.
- Reduce the gap between branding and navigation.
- Use compact navigation rows approximately 42–46px tall.
- Maintain clear active navigation highlighting.
- Improve icon and label alignment.
- Remove the redundant visible radio-circle appearance if possible without affecting keyboard navigation or accessibility.
- Maintain subtle hover and focus states.
- Position the local demonstration notice neatly near the lower portion of the sidebar.
- Preserve sidebar collapse functionality.

The sidebar should resemble a modern application navigation panel rather than a default Streamlit radio menu.

## 5. Brew Buddy Layout Improvements

The current chat interface has excessive top spacing and unnecessarily wide chat-message containers.

Improve the complete conversational experience.

### Header

Create a compact header containing:

- Brew Buddy title.
- A short, subtle assistant description.
- Clear conversation button aligned to the right.

Move lengthy capability explanations into a compact information row or expandable help section while keeping the limitations accessible.

### Welcome State

When no conversation exists:

- Display a compact, attractive welcome section.
- Use an emerald-themed assistant icon.
- Present a short welcoming headline.
- Display useful starter-question cards.
- Avoid excessive hero height.
- Maintain a balanced layout.

### Active Conversation

When conversation history exists:

- Use a centered, appropriately constrained conversation width.
- Target a readable desktop chat width of approximately 850–1,000px.
- Keep user messages right-aligned where practical.
- Keep assistant messages left-aligned.
- Avoid stretching every short message across the entire available width.
- Use natural-width message bubbles where supported.
- Reduce unnecessary message padding.
- Use consistent avatar sizes and alignment.
- Maintain comfortable spacing between turns.
- Make response details compact and visually secondary.
- Keep long responses readable.

### Chat Input

Redesign the chat input as a clean modern composer.

- Align its width with the conversation area.
- Use a clearly visible emerald accent for supported active states.
- Improve border, padding and submit-button styling.
- Keep it conveniently accessible near the bottom of the viewport.
- Avoid excessive bottom margins.
- Do not allow the composer to overlap conversation content.

An empty region below a short conversation is acceptable. Do not fill it with unnecessary decorative widgets or fake conversation messages.

Preserve all existing chat functionality.

## 6. Support Desk Layout Improvements

The current dashboard consumes too much vertical space before the actual customer support controls become visible.

Create a more efficient operations workspace.

### Dashboard Header

- Reduce top padding.
- Use a compact title and subtitle.
- Reduce the height of the synthetic demonstration-data banner.
- Keep all important disclosure information visible.

### Metric Cards

Redesign the six existing metric cards.

- Reduce card height and internal padding.
- Target approximately 85–105px height where practical.
- Use a consistent compact icon container.
- Improve numerical typography.
- Align labels and values consistently.
- Use subtle borders and restrained shadows.
- Maintain the appropriate semantic accent for delayed shipments and multiple-ticket alerts.

On sufficiently wide desktop screens, consider displaying all six metrics in a compact row. Otherwise, use a balanced three-column layout.

Preserve responsive wrapping for smaller screens.

### Order Status Overview

Replace excessive gaps between order-status labels with a compact, visually organized status summary.

Consider a small segmented distribution bar or compact status chips using actual database values.

Do not fabricate or hard-code statistics.

### Ticket and Customer Order Navigation

Bring the Open Tickets and Customer Orders tabs closer to the dashboard metrics.

Ensure the ticket queue and search controls become visible earlier without requiring excessive scrolling.

### Filters

- Use compact filter controls.
- Align filter labels and inputs consistently.
- Group related filters logically.
- Reduce unnecessary gaps around checkboxes.
- Maintain usability on narrow screens.

### Ticket Workspace

Where desktop width permits, use a balanced two-panel layout:

- Left panel: searchable and paginated ticket queue.
- Right panel: selected ticket details, latest order, alerts and suggested reply editor.

Avoid unnecessarily tall ticket cards.

Make ticket identifiers, customer names and statuses easy to scan.

Preserve all existing ticket filters, pagination, selection and draft functionality.

### Customer Order Search

Improve customer order information using compact summary cards and readable history tables.

Keep the latest order clearly distinguishable.

Do not remove any existing order information or shipment alerts.

## 7. Performance Analytics Layout Improvements

The current analytics page displays the KPI cards and a large manual-review section, which pushes comparison charts and tables further down.

Redesign the page to prioritize the most important information.

Recommended content order:

1. Compact page title and evaluation description.
2. Four compact performance KPI cards.
3. Compact baseline-versus-optimized comparison table.
4. Comparison charts.
5. Answer-quality comparison and manual review observations.
6. Measurement assumptions and limitations.

Keep the difference between 15/15 and 13/15 good answers clearly visible. Do not hide the answer-quality trade-off.

Reduce the height of the avoided-LLM-calls banner.

Present the two manual review observations in compact rows or cards instead of large padded containers.

Where desktop space permits, arrange compatible charts side by side.

Use clear chart labels, consistent heights, professional legends and readable axes.

Keep all evaluation data dynamically loaded from the existing artifacts.

Do not change any measured results.

## 8. Professional Visual Consistency

Apply the following design principles throughout the application:

- Consistent border radius of approximately 8–12px.
- Subtle borders.
- Restrained shadows.
- Consistent icon sizes.
- Clear button hierarchy.
- Compact forms.
- Modern tab styling.
- Well-aligned metric cards.
- Consistent typography.
- Visible keyboard-focus states.
- Lightweight hover transitions.
- Accessible colour contrast.

Avoid excessive rounded corners, gradients, oversized cards, decorative emojis and unnecessary animation.

The application should resemble a carefully designed professional support workspace, not a generic AI-generated dashboard.

## 9. Responsive Behaviour

The existing responsive functionality is satisfactory and must be preserved.

Verify the refined layout at approximately:

- 1920px desktop.
- 1440px desktop.
- 1280px laptop.
- 768px tablet.
- 375px mobile.

Ensure compact spacing on desktop does not produce cramped layouts on mobile.

Prevent overlapping controls, clipped text, inaccessible navigation and unnecessary horizontal scrolling.

Keep all application functionality accessible at smaller viewport sizes.

## 10. Implementation Approach

Inspect the existing application styling and presentation files before making changes.

Centralize reusable design tokens, typography, spacing and component styles.

Use supported Streamlit theme configuration and native components wherever possible.

Avoid fragile generated CSS selectors and unnecessary DOM manipulation.

Do not hide essential native controls to achieve a visual effect.

Do not use unsafe HTML for customer-provided or AI-generated content.

Do not introduce new frontend frameworks or unnecessary dependencies.

## 11. Strict Restrictions

This is a presentation-layer refinement task only.

- Preserve the approved emerald-green colour theme.
- Preserve all existing functionality.
- Preserve the existing application architecture.
- Do not modify baseline.py or optimized.py.
- Do not modify Gemini integration.
- Do not modify retrieval or intent routing.
- Do not modify business logic or database services.
- Do not modify the knowledge base or synthetic datasets.
- Do not modify the SQLite database.
- Do not modify evaluation results or manual scores.
- Do not remove existing features.
- Do not make live Gemini API requests.
- Do not modify AGENTS.md, AI_NOTES.md, README.md or existing AI logs.
- Do not weaken automated tests.
- Do not commit or push changes.

## 12. Final Validation

Run the complete automated test suite:

.venv\Scripts\python.exe -m unittest discover -s tests -v

All existing 73 automated tests must continue to pass.

Perform application startup verification.

If browser inspection is available, inspect the rendered pages at multiple viewport sizes and correct visible spacing, typography, alignment and responsiveness issues.

Do not claim actual visual verification unless performed.

Review the final Git diff and confirm that protected files remain unchanged.

## Expected Final Result

The final Daily Brew Support System should have:

- A compact emerald-green sidebar.
- Modern and consistent typography.
- Significantly reduced unnecessary whitespace.
- Natural and readable chat messages.
- Compact dashboard metric cards.
- Efficient ticket navigation.
- Professionally organized analytics.
- Clear visual hierarchy.
- Preserved responsive behaviour.
- No functional regressions.

The application should be polished enough for a professional software engineering portfolio and assignment demonstration.

Provide a concise final report describing the layout improvements, typography changes, spacing refinements, modified files, actual test results and remaining limitations.

Stop after completing this refinement.

## Assistant

I’ll inspect the current layout and Streamlit settings, then tighten the shared spacing and typography. I’ll check the rendered pages at all five requested widths and rerun the full test suite.

## Activity

    $ git status --short -uall; Get-Content AGENTS.md | Measure-Object -Line; Get-Content .streamlit/config.toml,app.py,views/theme.css -Encoding UTF8; Get-Content views/*.py -Encoding UTF8 | Select-String 'st\.|^def '; .venv\Scripts\python.exe -c "import streamlit as s,inspect;print(inspect.signature(s.set_page_config));print(inspect.signature(s.chat_message));print([k for k in s.config.get_config_options() if 'sidebarwidth' in k.lower()])"
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    ?? views/theme.css
    
    (page_title: 'str | None' = None, page_icon: 'PageIcon | None' = None, layout: 'Layout | None' = None, initial_sidebar_state: 'InitialSideBarState | None' = None, menu_items: 'MenuItems | None' = None) -> 'None'
    (name: "Literal['user', 'assistant', 'ai', 'human'] | str", *, avatar: "Literal['user', 'assistant'] | str | AtomicImage | None" = None, width: 'Width' = 'stretch') -> 'DeltaGenerator'
    []
    Lines Words Characters Property
    ----- ----- ---------- --------
      192
    [server]
    address = "127.0.0.1"
    
    [browser]
    gatherUsageStats = false
    
    [client]
    showErrorDetails = "none"
    toolbarMode = "minimal"
    
    [theme]
    base = "light"
    primaryColor = "#047857"
    backgroundColor = "#F8FAFC"
    secondaryBackgroundColor = "#FFFFFF"
    textColor = "#0F172A"
    borderColor = "#E2E8F0"
    font = "sans-serif"
    baseRadius = "0.85rem"
    buttonRadius = "0.65rem"
    chartCategoricalColors = ["#64748B", "#059669"]
    showWidgetBorder = true
    headingFontSizes = ["1.85rem", "1.35rem", "1.08rem", "1rem", "1rem", "1rem"]
    
    [theme.sidebar]
    backgroundColor = "#064E3B"
    secondaryBackgroundColor = "#047857"
    primaryColor = "#34D399"
    textColor = "#FFFFFF"
    borderColor = "#047857"
    """Local Daily Brew workspace."""
    from pathlib import Path
    
    import streamlit as st
    
    from views import analytics, buddy, desk
    
    st.set_page_config(page_title="Daily Brew", page_icon=":material/coffee:", layout="wide")
    st.html(Path(__file__).parent / "views" / "theme.css")
    sections = {
        "Brew Buddy": buddy.render,
        "Support Desk": desk.render,
        "Performance Analytics": analytics.render,
    }
    icons = dict(zip(sections, ("forum", "support_agent", "monitoring")))
    with st.sidebar:
        st.header(":material/coffee: Daily Brew", anchor=False)
        st.caption("SUPPORT WORKSPACE")
        section = st.radio("Workspace", list(sections), label_visibility="collapsed", width="stretch",
                           format_func=lambda name: f":material/{icons[name]}:  {name}")
        st.divider()
        st.caption(":material/laptop_windows: Local demo · No access controls")
    
    sections[section]()
    /* Scoped to the workspace and Streamlit's named component hooks. */
    :root {
      --forest:#064E3B; --emerald:#059669; --hover:#047857; --mint:#34D399;
      --wash:#ECFDF5; --pale:#D1FAE5; --canvas:#F8FAFC; --paper:#FFF;
      --ink:#0F172A; --slate:#64748B; --line:#E2E8F0;
      --lift:0 2px 4px #0f172a05, 0 5px 18px #0f172a04;
    }
    [data-testid="stMainBlockContainer"] {
      max-width: 86rem; padding: 4.4rem clamp(1rem,4vw,3.5rem) 3rem;
    }
    h1,h2,h3 { letter-spacing:-.028em; }
    [data-testid="stMain"] [data-testid="stCaptionContainer"] p {color:#475569}
    [data-testid="stSidebar"] h2 {font-size:1.55rem; color:white}
    [data-testid="stSidebar"] h2 [role="img"] {color:var(--mint);margin-right:.3rem}
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
      color:var(--pale); letter-spacing:.035em;
    }
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] label {
      padding:.68rem .62rem; border-radius:.7rem; margin:0; width:100%;
      align-items:center; min-height:2.85rem;
    }
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"],
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] > div {
      width:100%;max-width:100%;flex-wrap:nowrap;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:var(--hover)}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(:checked) {
      background:var(--hover); box-shadow:inset 3px 0 var(--mint);
    }
    [data-testid="stSidebar"] [role="radiogroup"] p {font-weight:550; color:white}
    [data-testid="stSidebar"] [role="radiogroup"] [role="img"] {
      margin-right:.4rem; color:var(--pale);
    }
    button, [role="radiogroup"] label, [data-baseweb="input"], [data-testid="stChatInput"] {
      transition:background-color .18s, box-shadow .18s, border-color .18s;
    }
    button:focus-visible, label:has(input:focus-visible), summary:focus-visible,
    [data-baseweb="input"]:focus-within, [data-testid="stChatInput"]:focus-within {
      outline:3px solid var(--emerald); outline-offset:2px;
    }
    [data-testid="stSidebar"] :focus-visible,
    [data-testid="stSidebar"] label:has(input:focus-visible) {outline-color:var(--mint)}
    [data-testid="stBaseButton-secondary"]:hover {background:var(--wash);color:var(--forest)}
    :is([data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primaryFormSubmit"]):hover {
      background:var(--forest);
    }
    [data-testid="stMetric"], [data-testid="stForm"], .st-key-details, .st-key-queue,
    [data-testid="stTable"], .st-key-charts > * > [data-testid="stVerticalBlock"] {
      background:var(--paper); box-shadow:var(--lift); border-radius:.9rem;
    }
    .st-key-overview,.st-key-reductions,.st-key-charts {display:grid!important;gap:.85rem}
    .st-key-overview {grid-template-columns:repeat(3,minmax(0,1fr))}
    .st-key-reductions {grid-template-columns:repeat(4,minmax(0,1fr))}
    .st-key-charts {grid-template-columns:repeat(2,minmax(0,1fr))}
    [data-testid="stMetric"] {height:100%;font-variant-numeric:tabular-nums}
    [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
    [data-testid="stMetricLabel"] [role="img"] {
      padding:.42rem; background:var(--wash);color:var(--hover);
      border-radius:.58rem; margin-right:.35rem;
    }
    .st-key-overview > :nth-child(5) [role="img"] {color:#b91c1c;background:#fef2f2}
    .st-key-overview > :nth-child(6) [role="img"] {color:#92400e;background:#fef3c7}
    [data-testid="stMetricValue"] {font-size:1.65rem;font-weight:650;letter-spacing:-.035em}
    .st-key-reductions [data-testid="stMetricValue"] {color:var(--forest)}
    .st-key-conversation {max-width:56rem;margin-inline:auto}
    .st-key-welcome {
      background:linear-gradient(112deg,var(--forest),var(--hover));
      border-radius:1.3rem; padding:clamp(1.35rem,4vw,3rem);
      color:white; gap:.5rem; box-shadow:var(--lift);
    }
    .st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0 0 .5rem}
    .st-key-welcome > :first-child p {color:var(--pale);font-size:.82rem;letter-spacing:.09em}
    .st-key-welcome [role="img"] {
      color:var(--mint);font-size:1.5rem; margin-right:.4rem;
    }
    .st-key-starters button {
      background:white; min-height:7rem; justify-content:flex-start; text-align:left;
      padding:1rem;box-shadow:var(--lift);
    }
    .st-key-starters button [data-testid="stIconMaterial"] {
      color:var(--hover);font-size:1.35rem;background:var(--wash);padding:.6rem;border-radius:.75rem
    }
    .st-key-starters button [data-has-shortcut] {flex-direction:column;align-items:start;gap:.6rem}
    .st-key-starters button p {font-weight:550;text-align:left}
    [data-testid="stChatMessage"] {
      width:95%;
      background:white; border:1px solid var(--line); border-radius:1rem;
      padding:1rem; box-shadow:var(--lift); margin-right:5%;
    }
    [class*="st-key-customer_"] [data-testid="stChatMessage"] {
      background:var(--wash); border-color:var(--pale); margin:0 0 0 5%;
    }
    [data-testid="stChatInput"] {
      max-width:56rem; margin-inline:auto; background:white;
      box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;border-radius:1rem;
    }
    [data-testid="stChatInputSubmitButton"]:enabled {background:var(--hover);color:white}
    [data-testid="stText"] {overflow-wrap:anywhere;line-height:1.55}
    .st-key-queue [role="radiogroup"] label:hover {background:var(--canvas)}
    .st-key-queue [role="radiogroup"] label:has(:checked) {
      background:var(--wash);box-shadow:inset 3px 0 var(--emerald)
    }
    .st-key-queue [role="radiogroup"] p {font-size:.86rem;line-height:1.55}
    .st-key-message,.st-key-quality {padding:1rem;border-radius:.8rem}
    .st-key-message {background:var(--canvas);border-left:3px solid var(--emerald);gap:.25rem}
    .st-key-editor {background:var(--wash);padding:1rem;border-radius:.9rem}
    .st-key-editor textarea {background:white;line-height:1.6}
    .st-key-quality {background:#fffbeb;border:1px solid #fde68a;gap:.55rem}
    .st-key-quality h3 {padding:0;color:#92400e}
    .measure {font-size:.9rem;color:#475569;font-variant-numeric:tabular-nums}
    .measure b {float:right;color:var(--ink)}
    .measure div {background:#f1f5f9;border-radius:5px;margin-top:.4rem}
    .measure i {display:block;height:.64rem;background:var(--slate);border-radius:5px}
    .measure.Optimized i {background:var(--emerald)}
    [data-testid="stTable"] {overflow-x:auto; font-variant-numeric:tabular-nums}
    [data-testid="stTable"] th {background:var(--wash);color:var(--forest)}
    @media (max-width:1150px) {
      .st-key-reductions,.st-key-overview {grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    @media (min-width:761px) and (max-width:1050px) {
      [data-testid="stMain"] [data-testid="stHorizontalBlock"]:has([data-testid="stColumn"]) {
        flex-direction:column!important;flex-wrap:nowrap;
      }
      [data-testid="stMain"] [data-testid="stColumn"] {width:100%;flex:auto}
    }
    @media (max-width:1050px) {
      .st-key-charts {grid-template-columns:1fr}
      .st-key-starters button {min-height:3.4rem}
      .st-key-starters button [data-has-shortcut] {flex-direction:row;align-items:center}
      .st-key-queue [data-testid="stRadio"] {max-height:17rem;overflow-y:auto;padding:.35rem}
      .st-key-queue [role="radiogroup"] label {flex-shrink:0}
      .st-key-starters [data-testid="stColumn"] {min-width:100%}
    }
    @media (max-width:760px) {
      [data-testid="stMetric"] {padding:.7rem}
      [data-testid="stMetricValue"] {font-size:1.4rem}
      [data-testid="stMetricLabel"] [role="img"] {display:block!important;width:fit-content}
      .st-key-details,.st-key-editor {padding:.7rem}
    }
    @media (max-width:355px) {
      .st-key-overview,.st-key-reductions {grid-template-columns:1fr}
    }
    @media (prefers-reduced-motion:reduce) {
      button,[role="radiogroup"] label,[data-baseweb="input"],[data-testid="stChatInput"] {
        transition:none;
      }
    }
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    ✓ • 1.36s

## Activity

    $ Get-Content views/desk.py,views/buddy.py,views/analytics.py -Encoding UTF8 | Select-String 'st\.|^def |    with |    for '; .venv\Scripts\python.exe -c "import streamlit as s;print([k for k in s.config.get_config_options() if 'padding' in k.lower()])"
    
    def overview(db, queue, now):
        with st.container(key="overview"):
            for icon, (label, number) in zip(icons, metrics.items()):
                st.metric(f":material/{icon}: {label}", f"{number:,}", border=True)
        with st.container(horizontal=True, vertical_alignment="center"):
            st.markdown("**Order status**", width="content")
            for stage, color in STATUS_COLORS.items():
                st.badge(f"{stage.title()}  {counts[stage]}", color=color)
            st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
        st.caption("Delays use more than seven days since shipment. Counts change "
                   f"with time. Checked {now:%d %b %Y, %H:%M} IST.")
    def customer(person, count):
        with st.container(horizontal=True, vertical_alignment="center"):
            st.text(f"{person['customer_name']}  ·  {person['customer_phone']}")
            st.badge(f"{count} {label}", color="orange" if count > 1 else "gray",
    def order_card(order, late, latest=True):
        with st.container(border=True):
            with st.container(horizontal=True, vertical_alignment="center"):
                st.markdown(f":material/inventory_2: **{prefix}**", width="content")
                st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
            st.text(f"{order['order_id']}   ·   {order['created_at']}")
            st.text(f"{order['items']}   ·   ₹{order['total']:,}")
            st.text(f"Courier   {order['courier'] or '—'}   ·   AWB   {order['awb'] or '—'}")
                st.text(f"Shipped   {order['shipped_at']}")
                st.warning("Delayed shipment · More than seven days in transit",
                st.warning("Shipment time missing · Delay unknown")
                st.caption("Within seven days of shipment")
    def search(db, now):
        with st.form("lookup"):
            st.subheader("Find a customer", anchor=False)
            st.caption("Enter one complete identifier to see the customer's full order history.")
            field, action = st.columns([4, 1], vertical_alignment="bottom")
                st.session_state.lookup_value = value.strip()
        key = st.session_state.get("lookup_value")
            st.info("Enter a phone number, order ID or AWB using letters and digits.")
            st.info("No orders found. Check the identifier and try again.",
        st.caption(f"{len(orders)} orders · Newest first")
        for index, order in enumerate(orders):
    def save_draft(identifier, widget):
        st.session_state.drafts[identifier] = st.session_state[widget]
    def editor(item):
        drafts = st.session_state.setdefault("drafts", {})
        st.subheader(":material/edit_note: Suggested reply", anchor=False)
        controls = st.container(horizontal=True, vertical_alignment="center")
            st.session_state[widget] = original
        if widget not in st.session_state:
            st.session_state[widget] = drafts[identifier]
        draft = st.text_area("Reply draft · Not sent", key=widget, height=175,
        st.caption("Downloading saves a text file. No message is sent.")
    def status(item):
    def queue_view(queue):
        left, middle, right = st.columns(3)
        first, second = st.columns(2)
        late = first.checkbox("Delayed shipments only")
            st.info("No open tickets match. Try clearing a filter.", icon=":material/filter_alt_off:")
        if st.session_state.get("filters") != filters:
            st.session_state.filters = filters
            st.session_state.queue_page = 1
        nav, detail = st.columns([1, 2], gap="medium")
        with nav.container(border=True, key="queue"):
            page = st.selectbox(f"{len(matches)} tickets · Page", range(1, pages + 1),
            selected = st.radio("Select ticket", list(by_id), width="stretch",
        with detail.container(border=True, key="details"):
            st.text(f"{selected}   ·   {ticket['channel']}   ·   {ticket['created_at']}")
            with st.container(key="message"):
                st.caption(":material/chat_bubble: Customer message")
                st.text(ticket["message"])
                st.info("No order on file.")
            with st.container(key="editor"):
    def ticket_label(item):
    def render():
        st.title("Support Desk", anchor=False)
        st.info("Demonstration data · Synthetic orders and tickets. No replies are sent.",
            st.warning("Support database missing. Initialize it from the project folder.")
            st.code("python -m scripts.init_database", language="shell")
            with closing(database.connect(database.DB)) as db:
                tickets, orders = st.tabs([":material/inbox: Open tickets",
                with orders:
                with tickets:
            st.error("Could not read the support snapshot. Check the database and try again.")
    def submit(question):
        st.session_state.pending = question
    def ask():
        submit(st.session_state.question)
    def response(question):
                            for key in ("input_tokens", "output_tokens"))
    def show_answer(result):
        with st.chat_message("assistant", avatar=":material/coffee:"):
                st.warning("I couldn't get an answer. Please try again later or "
            st.text(result["answer"])
            with st.expander("Response details", icon=":material/data_usage:"):
                st.caption(f"{scope} · {result['latency_s']:.6f} s · "
    def render():
        state = st.session_state
        with st.container(key="conversation"):
            with st.container(horizontal=True, vertical_alignment="center"):
                st.title("Brew Buddy", anchor=False, width="stretch")
                if st.button("Clear conversation", disabled=not history,
                    st.rerun()
                with st.container(key="welcome"):
                    st.markdown(":material/coffee:   DAILY BREW ASSISTANT")
                    st.header("What can I help you with?", anchor=False)
                    st.write("Ask about our coffee, brewing tips or delivery.")
                with st.container(key="starters"):
                    st.subheader("Try a question", anchor=False)
                    for col, prompt, icon in zip(st.columns(3), starters, icons):
            st.caption(":material/info: Each question stands alone. For order checks, "
            for index, (question, result) in enumerate(history):
                with st.container(key=f"customer_{index}"):
                    st.chat_message("user", avatar=":material/person:").text(question)
        st.chat_input("Ask about Daily Brew", key="question", on_submit=ask)
                st.info("Please enter a question.")
            st.chat_message("user", avatar=":material/person:").text(question)
            with st.spinner("Checking your question…"):
            st.rerun()
        "Est. INR / 1,000 questions": "estimated_cost_per_1000_inr",
    def number(value):
    def comparison():
        for version in ("baseline", "optimized"):
            for label, key in MEASURES.items():
    def observations(good):
        st.subheader("Manual review", anchor=False)
            with (EVAL / "manual_scores.csv").open(encoding="utf-8-sig", newline="") as file:
            for row in misses:
                with st.container(border=True):
                    st.text(f"{row['question_id']}   {row['question']}")
                    st.text(row["optimized_notes"])
            st.warning("Manual scoring notes are missing or inconsistent.")
    def chart(label, rows, digits):
        with st.container(border=True):
            st.markdown(f"**{label}**")
            for row in rows:
                st.html(f'<div class="measure {row["Version"]}">'
    def render():
        st.title("Performance Analytics", anchor=False)
        st.caption(":material/experiment: Brew Buddy · Saved evaluation on 15 questions")
            st.warning("Cannot load the comparison. Check eval/summary.json.")
        st.subheader("Reductions from baseline", anchor=False)
        with st.container(key="reductions"):
            for icon, (label, value) in zip(icons, savings.items()):
                st.metric(f":material/{icon}: {label}", f"{value:.2f}%", border=True)
        st.success(f"**{avoided} LLM calls avoided** through local order-status replies.",
        with st.container(key="quality"):
            st.markdown(f"**Good answers**　 Baseline **{baseline}/15**　 "
        st.subheader("Per-measure comparison", anchor=False)
        st.caption("Each chart starts at zero and uses its own scale.")
        with st.container(key="charts"):
            for label, key in MEASURES.items():
        st.subheader("Evaluation comparison", anchor=False)
        for row in rows:
            for label, key in MEASURES.items():
        st.table(table)
        st.caption("Recorded latency covers the LLM call or local routing. "
        st.caption("Paid-tier costs project measured token usage to 1,000 questions "
    ['theme.paddingTop', 'theme.sidebar.paddingTop', 'theme.light.paddingTop', 'theme.dark.paddingTop', 'theme.light.sidebar.paddingTop', 'theme.dark.sidebar.paddingTop', 'theme.paddingBottom', 'theme.sidebar.paddingBottom', 'theme.light.paddingBottom', 'theme.dark.paddingBottom', 'theme.light.sidebar.paddingBottom', 'theme.dark.sidebar.paddingBottom']
    
    
    ✓ • 3.36s

## Activity

    $ .venv\Scripts\python.exe -c "import streamlit as st;print(st.config.get_config_options()['theme.paddingTop'].description)"; Get-Content views/desk.py -Encoding UTF8 | Select-Object -Skip 76 -First 19; Get-Content views/analytics.py -Encoding UTF8 -Tail 35
    
            The gap under the header to the first widget in the main content area
            or sidebar.
    
            Set this as a quoted string in "rem" or "px" (for example "1rem",
            "16px", or "16"). A numeric string without a unit is treated as
            pixels ("16" is 16px; "1.5" is 1.5px). Zero is allowed ("0", "0rem",
            "0px"). An integer or float without quotes is ignored. Negative
            values, percentages, and other CSS units are rejected and fall back to
            the default.
    
            Prefer rem (for example "1.5rem") so spacing scales with font size.
    
            Main area: The value is the gap below any visible header chrome
            (toolbar, logo, expand button, top nav). Streamlit adds the header
            height automatically so content clears the overlay. A value of "0"
            places the first widget flush under that chrome (not flush to the top
            of the viewport). Embed options such as show_padding / show_toolbar
            do not override a configured value. In a bare embed with no header
            chrome, the configured value is used alone � very small values
            (including "0") can clip the first element's overlay toolbar. Leave
            this unset for compact embeds that need the default clearance, or use
            a small non-zero gap. Print uses the configured value with no header
            reservation. If unset, Streamlit uses its built-in defaults
            (typically 6rem, or 8rem with top nav).
    
            Sidebar: The same gap under the sidebar's own chrome (the logo and
            collapse row, plus page navigation when it is shown). Streamlit does
            not add the main header height on top of this value. With page
            navigation, the gap is from the nav to the first widget. Without page
            navigation, the gap is from the header row to the first widget. If
            unset, Streamlit uses its built-in sidebar spacing.
    
            if action.form_submit_button("Find orders", type="primary", width="stretch",
                                         icon=":material/search:"):
                st.session_state.lookup_value = value.strip()
        key = st.session_state.get("lookup_value")
        if key is None:
            return
        if not order_service.normalize(key):
            st.info("Enter a phone number, order ID or AWB using letters and digits.")
            return
        orders = order_service.search_orders(db, key)
        if not orders:
            st.info("No orders found. Check the identifier and try again.",
                    icon=":material/search_off:")
            return
        customer(orders[0], ticket_service.open_count(db, orders[0]["customer_phone"]))
        st.caption(f"{len(orders)} orders · Newest first")
        for index, order in enumerate(orders):
            order_card(order, order_service.delayed(order, now), index == 0)
    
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
        with st.container(key="quality"):
            baseline, optimized = (row["Good answers / 15"] for row in rows)
            st.markdown(f"**Good answers**　 Baseline **{baseline}/15**　 "
                        f"Optimized **{optimized}/15**")
            observations(optimized)
        st.subheader("Per-measure comparison", anchor=False)
        st.caption("Each chart starts at zero and uses its own scale.")
        with st.container(key="charts"):
            for label, key in MEASURES.items():
                chart(label, rows, 2 if "tokens" in key else 4)
        st.subheader("Evaluation comparison", anchor=False)
        table = []
        for row in rows:
            formatted = dict(row)
            for label, key in MEASURES.items():
                digits = 2 if "tokens" in key else 4
                formatted[label] = f"{row[label]:.{digits}f}"
            table.append(formatted)
        st.table(table)
        st.caption("Recorded latency covers the LLM call or local routing. "
                   "It excludes knowledge retrieval and interface time.")
        st.caption("Paid-tier costs project measured token usage to 1,000 questions "
                   "using the evaluation's rates. They do not show actual API spending.")
    ✓ • 3.26s

## Assistant

I’ll use locally installed Inter when available, with a system sans-serif fallback and no remote font requests. I’ll also move the analytics table above the charts, keep the latest order prominent, and put older orders in a compact history table.

## Activity

    file changes: Completed · 5 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\.streamlit\config.toml
    @@ -18,9 +18,13 @@
     font = "sans-serif"
    -baseRadius = "0.85rem"
    -buttonRadius = "0.65rem"
    +baseRadius = "0.625rem"
    +buttonRadius = "0.5rem"
    +paddingTop = "0.25rem"
    +paddingBottom = "1rem"
     chartCategoricalColors = ["#64748B", "#059669"]
     showWidgetBorder = true
    -headingFontSizes = ["1.85rem", "1.35rem", "1.08rem", "1rem", "1rem", "1rem"]
    +headingFontSizes = ["1.75rem", "1.25rem", "1.125rem", "1rem", "1rem", "1rem"]
     
     [theme.sidebar]
    +paddingTop = "0rem"
    +paddingBottom = "1rem"
     backgroundColor = "#064E3B"
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\app.py
    @@ -20,4 +20,4 @@
                            format_func=lambda name: f":material/{icons[name]}:  {name}")
    -    st.divider()
    -    st.caption(":material/laptop_windows: Local demo · No access controls")
    +    with st.container(key="local_notice"):
    +        st.caption(":material/laptop_windows: Local demo · No access controls")
     
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\analytics.py
    @@ -59,3 +59,3 @@
             for row in misses:
    -            with st.container(border=True):
    +            with st.container(gap="xxsmall"):
                     st.text(f"{row['question_id']}   {row['question']}")
    @@ -94,12 +94,2 @@
                    icon=":material/call_split:")
    -    with st.container(key="quality"):
    -        baseline, optimized = (row["Good answers / 15"] for row in rows)
    -        st.markdown(f"**Good answers**　 Baseline **{baseline}/15**　 "
    -                    f"Optimized **{optimized}/15**")
    -        observations(optimized)
    -    st.subheader("Per-measure comparison", anchor=False)
    -    st.caption("Each chart starts at zero and uses its own scale.")
    -    with st.container(key="charts"):
    -        for label, key in MEASURES.items():
    -            chart(label, rows, 2 if "tokens" in key else 4)
         st.subheader("Evaluation comparison", anchor=False)
    @@ -113,2 +103,12 @@
         st.table(table)
    +    st.caption("Each bar starts at zero. Scales are independent across measures.")
    +    with st.container(key="charts"):
    +        for label, key in MEASURES.items():
    +            chart(label, rows, 2 if "tokens" in key else 4)
    +    with st.container(key="quality"):
    +        baseline, optimized = (row["Good answers / 15"] for row in rows)
    +        st.markdown(f"**Good answers** · Baseline **{baseline}/15** · "
    +                    f"Optimized **{optimized}/15**")
    +        observations(optimized)
    +    st.subheader("Measurement notes", anchor=False)
         st.caption("Recorded latency covers the LLM call or local routing. "
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\buddy.py
    @@ -32,3 +32,3 @@
     def show_answer(result):
    -    with st.chat_message("assistant", avatar=":material/coffee:"):
    +    with st.chat_message("assistant", avatar=":material/coffee:", width="content"):
             if not result:
    @@ -57,6 +57,6 @@
                     st.rerun()
    +        st.caption("Daily Brew coffee and delivery help · Each question stands alone.")
             if not history:
                 with st.container(key="welcome"):
    -                st.markdown(":material/coffee:   DAILY BREW ASSISTANT")
    -                st.header("What can I help you with?", anchor=False)
    +                st.header(":material/coffee: What can I help you with?", anchor=False)
                     st.write("Ask about our coffee, brewing tips or delivery.")
    @@ -70,8 +70,7 @@
                                    icon=f":material/{icon}:", width="stretch", wrap=True)
    -        st.caption(":material/info: Each question stands alone. For order checks, "
    -                   "contact support with your order ID. This chat cannot look up "
    -                   "orders or transfer you.")
    +        st.caption(":material/info: For order checks, contact support with your "
    +                   "order ID. This chat cannot look up orders or transfer you.")
             for index, (question, result) in enumerate(history):
                 with st.container(key=f"customer_{index}"):
    -                st.chat_message("user", avatar=":material/person:").text(question)
    +                st.chat_message("user", avatar=":material/person:", width="content").text(question)
                 show_answer(result)
    @@ -84,3 +83,3 @@
                 return
    -        st.chat_message("user", avatar=":material/person:").text(question)
    +        st.chat_message("user", avatar=":material/person:", width="content").text(question)
             with st.spinner("Checking your question…"):
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -26,3 +26,3 @@
             "Open tickets": len(queue), "Closed tickets": closed,
    -        "Delayed shipments": ages[True], "Customers with 2+ open tickets": len(multiple),
    +        "Delayed shipments": ages[True], "Repeat tickets": len(multiple),
         }
    @@ -37,4 +37,4 @@
             st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
    -    st.caption("Delays use more than seven days since shipment. Counts change "
    -               f"with time. Checked {now:%d %b %Y, %H:%M} IST.")
    +    st.caption("Repeat tickets counts customers with 2+ open tickets. Delays exceed "
    +               f"7 days since shipment and change over time · {now:%d %b %Y, %H:%M} IST")
     
    @@ -49,7 +49,6 @@
     
    -def order_card(order, late, latest=True):
    -    with st.container(border=True):
    +def order_card(order, late):
    +    with st.container(border=True, gap="xxsmall"):
             with st.container(horizontal=True, vertical_alignment="center"):
    -            prefix = "Latest order" if latest else "Order"
    -            st.markdown(f":material/inventory_2: **{prefix}**", width="content")
    +            st.markdown(":material/inventory_2: **Latest order**", width="content")
                 st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
    @@ -92,4 +91,20 @@
         st.caption(f"{len(orders)} orders · Newest first")
    -    for index, order in enumerate(orders):
    -        order_card(order, order_service.delayed(order, now), index == 0)
    +    order_card(orders[0], order_service.delayed(orders[0], now))
    +    if len(orders) > 1:
    +        st.subheader("Earlier orders", anchor=False)
    +        history = []
    +        for order in orders[1:]:
    +            late = order_service.delayed(order, now)
    +            alert = "—"
    +            if order["status"] == "shipped":
    +                alert = {True: "Delayed · Over 7 days", False: "Within 7 days",
    +                         None: "Shipment time missing · Delay unknown"}[late]
    +            history.append({
    +                "Order ID": order["order_id"], "Created": order["created_at"],
    +                "Status": order["status"].title(), "Shipment alert": alert,
    +                "Items": order["items"], "Total": f"₹{order['total']:,}",
    +                "Courier": order["courier"] or "—", "AWB": order["awb"] or "—",
    +                "Shipped": order["shipped_at"] or "—",
    +            })
    +        st.dataframe(history, hide_index=True, width="stretch")
     
    @@ -113,3 +128,3 @@
             st.session_state[widget] = drafts[identifier]
    -    draft = st.text_area("Reply draft · Not sent", key=widget, height=175,
    +    draft = st.text_area("Reply draft · Not sent", key=widget, height=116,
                              on_change=save_draft, args=(identifier, widget))
    @@ -152,3 +167,3 @@
             st.session_state.queue_page = 1
    -    nav, detail = st.columns([1, 2], gap="medium")
    +    nav, detail = st.columns([1, 2], gap="small")
         with nav.container(border=True, key="queue"):
    @@ -190,3 +205,3 @@
         st.title("Support Desk", anchor=False)
    -    st.info("Demonstration data · Synthetic orders and tickets. No replies are sent.",
    +    st.info("Order and ticket workspace · Synthetic demonstration data · No replies are sent.",
                 icon=":material/database:")

## Activity

    $ .venv\Scripts\python.exe -c "from services.database import connect; from services.order_service import search_orders;print([o['order_id'] for o in search_orders(connect(),'DB10231')]);import streamlit as st,inspect;print(inspect.signature(st.container))"
    ['DB10233', 'DB10231']
    (*, border: 'bool | None' = None, key: 'Key | None' = None, width: 'Width' = 'stretch', height: 'Height' = 'content', horizontal: 'bool' = False, wrap: 'bool' = True, horizontal_alignment: 'HorizontalAlignment' = 'left', vertical_alignment: 'VerticalAlignment' = 'top', gap: 'Gap | None' = 'small', autoscroll: 'bool | None' = None) -> 'DeltaGenerator'
    ✓ • 2.02s

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -26,3 +26,3 @@
             "Open tickets": len(queue), "Closed tickets": closed,
    -        "Delayed shipments": ages[True], "Repeat tickets": len(multiple),
    +        "Delayed shipments": ages[True], "Customers at risk": len(multiple),
         }
    @@ -37,3 +37,3 @@
             st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
    -    st.caption("Repeat tickets counts customers with 2+ open tickets. Delays exceed "
    +    st.caption("Customers at risk have 2+ open tickets. Delays exceed "
                    f"7 days since shipment and change over time · {now:%d %b %Y, %H:%M} IST")
    @@ -94,17 +94,14 @@
             st.subheader("Earlier orders", anchor=False)
    -        history = []
    -        for order in orders[1:]:
    -            late = order_service.delayed(order, now)
    -            alert = "—"
    -            if order["status"] == "shipped":
    -                alert = {True: "Delayed · Over 7 days", False: "Within 7 days",
    -                         None: "Shipment time missing · Delay unknown"}[late]
    -            history.append({
    -                "Order ID": order["order_id"], "Created": order["created_at"],
    -                "Status": order["status"].title(), "Shipment alert": alert,
    -                "Items": order["items"], "Total": f"₹{order['total']:,}",
    -                "Courier": order["courier"] or "—", "AWB": order["awb"] or "—",
    -                "Shipped": order["shipped_at"] or "—",
    -            })
    -        st.dataframe(history, hide_index=True, width="stretch")
    +        with st.container(key="order_history", border=True):
    +            for order in orders[1:]:
    +                with st.container(horizontal=True, vertical_alignment="center"):
    +                    st.text(order["order_id"], width="content")
    +                    st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
    +                    st.text(order["created_at"], width="content")
    +                    st.text(f"{order['items']} · ₹{order['total']:,}", width="content")
    +                    st.text(f"Courier {order['courier'] or '—'} · AWB {order['awb'] or '—'}",
    +                            width="content")
    +                    if order["shipped_at"]:
    +                        st.text(f"Shipped {order['shipped_at']}", width="content")
    +                    shipment_alert(order, order_service.delayed(order, now))
     

## Activity

    $ Get-Content views/desk.py -Encoding UTF8 | Select-Object -Skip 51 -First 20
            with st.container(horizontal=True, vertical_alignment="center"):
                st.markdown(":material/inventory_2: **Latest order**", width="content")
                st.badge(order["status"].title(), color=STATUS_COLORS[order["status"]])
            st.text(f"{order['order_id']}   ·   {order['created_at']}")
            st.text(f"{order['items']}   ·   ₹{order['total']:,}")
            st.text(f"Courier   {order['courier'] or '—'}   ·   AWB   {order['awb'] or '—'}")
            if order["shipped_at"]:
                st.text(f"Shipped   {order['shipped_at']}")
            if late:
                st.warning("Delayed shipment · More than seven days in transit",
                           icon=":material/schedule:")
            elif late is None:
                st.warning("Shipment time missing · Delay unknown")
            elif order["status"] == "shipped":
                st.caption("Within seven days of shipment")
    
    
    def search(db, now):
        with st.form("lookup"):
            st.subheader("Find a customer", anchor=False)
    ✓ • 334ms

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\desk.py
    @@ -26,3 +26,3 @@
             "Open tickets": len(queue), "Closed tickets": closed,
    -        "Delayed shipments": ages[True], "Customers at risk": len(multiple),
    +        "Delayed shipments": ages[True], "2+ open tickets": len(multiple),
         }
    @@ -37,3 +37,3 @@
             st.badge(f"Shipped with unknown age  {ages[None]}", color="gray")
    -    st.caption("Customers at risk have 2+ open tickets. Delays exceed "
    +    st.caption("“2+ open tickets” counts customers. Delays exceed "
                    f"7 days since shipment and change over time · {now:%d %b %Y, %H:%M} IST")
    @@ -59,9 +59,13 @@
                 st.text(f"Shipped   {order['shipped_at']}")
    -        if late:
    -            st.warning("Delayed shipment · More than seven days in transit",
    -                       icon=":material/schedule:")
    -        elif late is None:
    -            st.warning("Shipment time missing · Delay unknown")
    -        elif order["status"] == "shipped":
    -            st.caption("Within seven days of shipment")
    +        shipment_alert(order, late)
    +
    +
    +def shipment_alert(order, late):
    +    if late:
    +        st.warning("Delayed shipment · More than seven days in transit",
    +                   icon=":material/schedule:")
    +    elif late is None:
    +        st.warning("Shipment time missing · Delay unknown")
    +    elif order["status"] == "shipped":
    +        st.caption("Within seven days of shipment")
     

## Activity

    $ Get-Content views/theme.css -Raw
    /* Scoped to the workspace and Streamlit's named component hooks. */
    :root {
      --forest:#064E3B; --emerald:#059669; --hover:#047857; --mint:#34D399;
      --wash:#ECFDF5; --pale:#D1FAE5; --canvas:#F8FAFC; --paper:#FFF;
      --ink:#0F172A; --slate:#64748B; --line:#E2E8F0;
      --lift:0 2px 4px #0f172a05, 0 5px 18px #0f172a04;
    }
    [data-testid="stMainBlockContainer"] {
      max-width: 86rem; padding: 4.4rem clamp(1rem,4vw,3.5rem) 3rem;
    }
    h1,h2,h3 { letter-spacing:-.028em; }
    [data-testid="stMain"] [data-testid="stCaptionContainer"] p {color:#475569}
    [data-testid="stSidebar"] h2 {font-size:1.55rem; color:white}
    [data-testid="stSidebar"] h2 [role="img"] {color:var(--mint);margin-right:.3rem}
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
      color:var(--pale); letter-spacing:.035em;
    }
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] label {
      padding:.68rem .62rem; border-radius:.7rem; margin:0; width:100%;
      align-items:center; min-height:2.85rem;
    }
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"],
    :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] > div {
      width:100%;max-width:100%;flex-wrap:nowrap;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:var(--hover)}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(:checked) {
      background:var(--hover); box-shadow:inset 3px 0 var(--mint);
    }
    [data-testid="stSidebar"] [role="radiogroup"] p {font-weight:550; color:white}
    [data-testid="stSidebar"] [role="radiogroup"] [role="img"] {
      margin-right:.4rem; color:var(--pale);
    }
    button, [role="radiogroup"] label, [data-baseweb="input"], [data-testid="stChatInput"] {
      transition:background-color .18s, box-shadow .18s, border-color .18s;
    }
    button:focus-visible, label:has(input:focus-visible), summary:focus-visible,
    [data-baseweb="input"]:focus-within, [data-testid="stChatInput"]:focus-within {
      outline:3px solid var(--emerald); outline-offset:2px;
    }
    [data-testid="stSidebar"] :focus-visible,
    [data-testid="stSidebar"] label:has(input:focus-visible) {outline-color:var(--mint)}
    [data-testid="stBaseButton-secondary"]:hover {background:var(--wash);color:var(--forest)}
    :is([data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primaryFormSubmit"]):hover {
      background:var(--forest);
    }
    [data-testid="stMetric"], [data-testid="stForm"], .st-key-details, .st-key-queue,
    [data-testid="stTable"], .st-key-charts > * > [data-testid="stVerticalBlock"] {
      background:var(--paper); box-shadow:var(--lift); border-radius:.9rem;
    }
    .st-key-overview,.st-key-reductions,.st-key-charts {display:grid!important;gap:.85rem}
    .st-key-overview {grid-template-columns:repeat(3,minmax(0,1fr))}
    .st-key-reductions {grid-template-columns:repeat(4,minmax(0,1fr))}
    .st-key-charts {grid-template-columns:repeat(2,minmax(0,1fr))}
    [data-testid="stMetric"] {height:100%;font-variant-numeric:tabular-nums}
    [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
    [data-testid="stMetricLabel"] [role="img"] {
      padding:.42rem; background:var(--wash);color:var(--hover);
      border-radius:.58rem; margin-right:.35rem;
    }
    .st-key-overview > :nth-child(5) [role="img"] {color:#b91c1c;background:#fef2f2}
    .st-key-overview > :nth-child(6) [role="img"] {color:#92400e;background:#fef3c7}
    [data-testid="stMetricValue"] {font-size:1.65rem;font-weight:650;letter-spacing:-.035em}
    .st-key-reductions [data-testid="stMetricValue"] {color:var(--forest)}
    .st-key-conversation {max-width:56rem;margin-inline:auto}
    .st-key-welcome {
      background:linear-gradient(112deg,var(--forest),var(--hover));
      border-radius:1.3rem; padding:clamp(1.35rem,4vw,3rem);
      color:white; gap:.5rem; box-shadow:var(--lift);
    }
    .st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0 0 .5rem}
    .st-key-welcome > :first-child p {color:var(--pale);font-size:.82rem;letter-spacing:.09em}
    .st-key-welcome [role="img"] {
      color:var(--mint);font-size:1.5rem; margin-right:.4rem;
    }
    .st-key-starters button {
      background:white; min-height:7rem; justify-content:flex-start; text-align:left;
      padding:1rem;box-shadow:var(--lift);
    }
    .st-key-starters button [data-testid="stIconMaterial"] {
      color:var(--hover);font-size:1.35rem;background:var(--wash);padding:.6rem;border-radius:.75rem
    }
    .st-key-starters button [data-has-shortcut] {flex-direction:column;align-items:start;gap:.6rem}
    .st-key-starters button p {font-weight:550;text-align:left}
    [data-testid="stChatMessage"] {
      width:95%;
      background:white; border:1px solid var(--line); border-radius:1rem;
      padding:1rem; box-shadow:var(--lift); margin-right:5%;
    }
    [class*="st-key-customer_"] [data-testid="stChatMessage"] {
      background:var(--wash); border-color:var(--pale); margin:0 0 0 5%;
    }
    [data-testid="stChatInput"] {
      max-width:56rem; margin-inline:auto; background:white;
      box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;border-radius:1rem;
    }
    [data-testid="stChatInputSubmitButton"]:enabled {background:var(--hover);color:white}
    [data-testid="stText"] {overflow-wrap:anywhere;line-height:1.55}
    .st-key-queue [role="radiogroup"] label:hover {background:var(--canvas)}
    .st-key-queue [role="radiogroup"] label:has(:checked) {
      background:var(--wash);box-shadow:inset 3px 0 var(--emerald)
    }
    .st-key-queue [role="radiogroup"] p {font-size:.86rem;line-height:1.55}
    .st-key-message,.st-key-quality {padding:1rem;border-radius:.8rem}
    .st-key-message {background:var(--canvas);border-left:3px solid var(--emerald);gap:.25rem}
    .st-key-editor {background:var(--wash);padding:1rem;border-radius:.9rem}
    .st-key-editor textarea {background:white;line-height:1.6}
    .st-key-quality {background:#fffbeb;border:1px solid #fde68a;gap:.55rem}
    .st-key-quality h3 {padding:0;color:#92400e}
    .measure {font-size:.9rem;color:#475569;font-variant-numeric:tabular-nums}
    .measure b {float:right;color:var(--ink)}
    .measure div {background:#f1f5f9;border-radius:5px;margin-top:.4rem}
    .measure i {display:block;height:.64rem;background:var(--slate);border-radius:5px}
    .measure.Optimized i {background:var(--emerald)}
    [data-testid="stTable"] {overflow-x:auto; font-variant-numeric:tabular-nums}
    [data-testid="stTable"] th {background:var(--wash);color:var(--forest)}
    @media (max-width:1150px) {
      .st-key-reductions,.st-key-overview {grid-template-columns:repeat(2,minmax(0,1fr))}
    }
    @media (min-width:761px) and (max-width:1050px) {
      [data-testid="stMain"] [data-testid="stHorizontalBlock"]:has([data-testid="stColumn"]) {
        flex-direction:column!important;flex-wrap:nowrap;
      }
      [data-testid="stMain"] [data-testid="stColumn"] {width:100%;flex:auto}
    }
    @media (max-width:1050px) {
      .st-key-charts {grid-template-columns:1fr}
      .st-key-starters button {min-height:3.4rem}
      .st-key-starters button [data-has-shortcut] {flex-direction:row;align-items:center}
      .st-key-queue [data-testid="stRadio"] {max-height:17rem;overflow-y:auto;padding:.35rem}
      .st-key-queue [role="radiogroup"] label {flex-shrink:0}
      .st-key-starters [data-testid="stColumn"] {min-width:100%}
    }
    @media (max-width:760px) {
      [data-testid="stMetric"] {padding:.7rem}
      [data-testid="stMetricValue"] {font-size:1.4rem}
      [data-testid="stMetricLabel"] [role="img"] {display:block!important;width:fit-content}
      .st-key-details,.st-key-editor {padding:.7rem}
    }
    @media (max-width:355px) {
      .st-key-overview,.st-key-reductions {grid-template-columns:1fr}
    }
    @media (prefers-reduced-motion:reduce) {
      button,[role="radiogroup"] label,[data-baseweb="input"],[data-testid="stChatInput"] {
        transition:none;
      }
    }
    
    ✓ • 377ms

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -5,17 +5,48 @@
       --ink:#0F172A; --slate:#64748B; --line:#E2E8F0;
    -  --lift:0 2px 4px #0f172a05, 0 5px 18px #0f172a04;
    +  --font:Inter,"Segoe UI",system-ui,sans-serif;
    +  --muted:#475569; --radius:10px; --measure:58rem;
    +  --xs:4px; --sm:8px; --md:12px; --lg:16px; --xl:24px;
    +  --lift:0 2px 5px #0f172a06;
     }
     [data-testid="stMainBlockContainer"] {
    -  max-width: 86rem; padding: 4.4rem clamp(1rem,4vw,3.5rem) 3rem;
    +  max-width:96rem; padding:var(--xl) clamp(16px,2vw,32px);
    +}
    +[data-testid="stAppViewContainer"],.stApp :is(h1,h2,h3,p,label,input,textarea,button,table,[data-testid="stText"],[data-testid="stMetricValue"]) {
    +  font-family:var(--font);
    +}
    +.stApp :is(p,input,textarea,[data-testid="stText"]) {font-size:14px;line-height:1.5}
    +.stApp :is(h1,h2,h3) {padding:0;font-weight:600;letter-spacing:-.02em;line-height:1.3}
    +.stApp h1 {font-size:28px}
    +.stApp h3 {font-size:18px}
    +.stApp strong {font-weight:600}
    +.stApp label p {font-size:13px;font-weight:500}
    +.stApp [data-testid="stCaptionContainer"] p {font-size:13px;color:var(--muted)}
    +[data-testid="stMain"] [data-testid="stVerticalBlock"] {gap:var(--md)}
    +[data-testid="stMain"] [data-testid="stHorizontalBlock"] {gap:var(--sm) var(--md)}
    +[data-testid="stMain"] [data-testid="stAlertContainer"] {padding:var(--sm) var(--md)}
    +[data-testid="stAlert"] p {font-size:13px}
    +[data-testid="stTabs"] [role="tab"] {height:38px;padding:0 var(--sm)}
    +[data-testid="stTabs"] [role="tab"] p {font-weight:500}
    +[data-testid="stTabs"] [aria-selected="true"] {background:var(--wash);border-radius:8px 8px 0 0}
    +[data-testid="stSidebar"] h2 {font-size:23px;font-weight:650;color:white}
    +[data-testid="stSidebar"] h2 [role="img"] {color:var(--mint);margin-right:4px}
    +[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:var(--pale);font-size:12px}
    +[data-testid="stSidebarUserContent"] > [data-testid="stVerticalBlock"] {
    +  min-height:calc(100dvh - 88px);gap:var(--md);
    +}
    +[data-testid="stLayoutWrapper"]:has(> .st-key-local_notice) {
    +  margin-top:auto; padding-top:var(--lg);border-top:1px solid #ffffff38;
    +}
    +/* Leave the native radio input, accessible label and focus behaviour intact. */
    +[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child:not([data-testid]) {
    +  display:none;
     }
    -h1,h2,h3 { letter-spacing:-.028em; }
    -[data-testid="stMain"] [data-testid="stCaptionContainer"] p {color:#475569}
    -[data-testid="stSidebar"] h2 {font-size:1.55rem; color:white}
    -[data-testid="stSidebar"] h2 [role="img"] {color:var(--mint);margin-right:.3rem}
    -[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    -  color:var(--pale); letter-spacing:.035em;
    +@media (min-width:1060px) {
    +  [data-testid="stSidebar"][aria-expanded="true"] {width:256px!important;min-width:256px!important}
    +  [data-testid="stHeader"] {background:transparent; pointer-events:none}
    +  [data-testid="stHeader"] button {pointer-events:auto}
     }
     :is([data-testid="stSidebar"],.st-key-queue) [role="radiogroup"] label {
    -  padding:.68rem .62rem; border-radius:.7rem; margin:0; width:100%;
    -  align-items:center; min-height:2.85rem;
    +  padding:8px 12px; border-radius:8px; margin:0; width:100%;
    +  align-items:center; min-height:44px;
     }
    @@ -29,3 +60,3 @@
     }
    -[data-testid="stSidebar"] [role="radiogroup"] p {font-weight:550; color:white}
    +[data-testid="stSidebar"] [role="radiogroup"] p {font-size:14px;font-weight:500; color:white}
     [data-testid="stSidebar"] [role="radiogroup"] [role="img"] {
    @@ -48,5 +79,5 @@
     [data-testid="stTable"], .st-key-charts > * > [data-testid="stVerticalBlock"] {
    -  background:var(--paper); box-shadow:var(--lift); border-radius:.9rem;
    +  background:var(--paper); box-shadow:var(--lift); border-radius:var(--radius);
     }
    -.st-key-overview,.st-key-reductions,.st-key-charts {display:grid!important;gap:.85rem}
    +.st-key-overview,.st-key-reductions,.st-key-charts {display:grid!important;gap:var(--md)}
     .st-key-overview {grid-template-columns:repeat(3,minmax(0,1fr))}
    @@ -54,6 +85,6 @@
     .st-key-charts {grid-template-columns:repeat(2,minmax(0,1fr))}
    -[data-testid="stMetric"] {height:100%;font-variant-numeric:tabular-nums}
    +[data-testid="stMetric"] {height:100%;padding:10px 12px;min-height:88px;font-variant-numeric:tabular-nums}
     [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
     [data-testid="stMetricLabel"] [role="img"] {
    -  padding:.42rem; background:var(--wash);color:var(--hover);
    +  padding:5px; background:var(--wash);color:var(--hover);
       border-radius:.58rem; margin-right:.35rem;
    @@ -62,18 +93,14 @@
     .st-key-overview > :nth-child(6) [role="img"] {color:#92400e;background:#fef3c7}
    -[data-testid="stMetricValue"] {font-size:1.65rem;font-weight:650;letter-spacing:-.035em}
    +[data-testid="stMetricValue"] {font-size:28px;font-weight:650;letter-spacing:-.035em}
     .st-key-reductions [data-testid="stMetricValue"] {color:var(--forest)}
    -.st-key-conversation {max-width:56rem;margin-inline:auto}
    +.st-key-conversation {max-width:var(--measure);margin-inline:auto}
     .st-key-welcome {
       background:linear-gradient(112deg,var(--forest),var(--hover));
    -  border-radius:1.3rem; padding:clamp(1.35rem,4vw,3rem);
    -  color:white; gap:.5rem; box-shadow:var(--lift);
    +  border-radius:var(--radius);padding:20px var(--xl);color:white;
     }
    -.st-key-welcome h2 {color:white;font-size:clamp(1.45rem,3vw,2rem);padding:0 0 .5rem}
    -.st-key-welcome > :first-child p {color:var(--pale);font-size:.82rem;letter-spacing:.09em}
    -.st-key-welcome [role="img"] {
    -  color:var(--mint);font-size:1.5rem; margin-right:.4rem;
    -}
    +.st-key-welcome h2 {color:white;font-size:20px}
    +.st-key-welcome [role="img"] {color:var(--mint);margin-right:4px}
     .st-key-starters button {
    -  background:white; min-height:7rem; justify-content:flex-start; text-align:left;
    -  padding:1rem;box-shadow:var(--lift);
    +  background:white;min-height:80px;justify-content:flex-start;text-align:left;
    +  padding:var(--md);box-shadow:var(--lift);
     }
    @@ -82,15 +109,21 @@
     }
    -.st-key-starters button [data-has-shortcut] {flex-direction:column;align-items:start;gap:.6rem}
    +.st-key-starters button [data-has-shortcut] {align-items:center;gap:8px}
     .st-key-starters button p {font-weight:550;text-align:left}
     [data-testid="stChatMessage"] {
    -  width:95%;
    -  background:white; border:1px solid var(--line); border-radius:1rem;
    -  padding:1rem; box-shadow:var(--lift); margin-right:5%;
    +  width:fit-content;max-width:min(85%,46rem);
    +  background:white;border:1px solid var(--line);border-radius:var(--radius);
    +  padding:var(--md);box-shadow:var(--lift);
     }
    +[data-testid="stChatMessage"] [data-testid="stText"] {font-size:15px;line-height:1.55}
    +[data-testid="stChatMessage"] details {border:0}
    +[data-testid="stChatMessage"] summary {padding:0;min-height:24px;color:var(--muted)}
    +[data-testid="stChatMessage"] summary p {font-size:12px}
     [class*="st-key-customer_"] [data-testid="stChatMessage"] {
    -  background:var(--wash); border-color:var(--pale); margin:0 0 0 5%;
    +  background:var(--wash);border-color:var(--pale);margin-left:auto;
     }
    +[class*="st-key-customer_"] {align-items:flex-end}
    +[data-testid="stBottomBlockContainer"] {padding:8px clamp(16px,2vw,32px) 16px}
     [data-testid="stChatInput"] {
    -  max-width:56rem; margin-inline:auto; background:white;
    -  box-shadow:0 3px 16px #064e3b12; border:1px solid #94a3b8;border-radius:1rem;
    +  max-width:var(--measure);margin-inline:auto;background:white;
    +  box-shadow:0 3px 16px #064e3b12;border:1px solid #94a3b8;border-radius:12px;
     }
    @@ -103,5 +136,16 @@
     .st-key-queue [role="radiogroup"] p {font-size:.86rem;line-height:1.55}
    -.st-key-message,.st-key-quality {padding:1rem;border-radius:.8rem}
    +.st-key-message,.st-key-quality,.st-key-editor,.st-key-details,.st-key-queue {
    +  padding:var(--md);border-radius:var(--radius);
    +}
    +.st-key-order_history [data-testid="stHorizontalBlock"] {padding-block:8px;border-bottom:1px solid var(--line)}
    +[data-testid="stMain"] :is(.st-key-quality,.st-key-details,.st-key-editor,.st-key-charts,.st-key-message) [data-testid="stVerticalBlock"],
    +[data-testid="stMain"] :is(.st-key-quality,.st-key-details,.st-key-editor,.st-key-message,.st-key-welcome) {
    +  gap:var(--sm);
    +}
    +.st-key-charts > * > [data-testid="stVerticalBlock"] {padding:var(--md)}
    +.st-key-quality [data-testid="stText"] {font-size:13px}
    +.st-key-quality h3 {font-size:15px}
    +.st-key-queue [role="radiogroup"] label {padding:6px 8px}
     .st-key-message {background:var(--canvas);border-left:3px solid var(--emerald);gap:.25rem}
    -.st-key-editor {background:var(--wash);padding:1rem;border-radius:.9rem}
    +.st-key-editor {background:var(--wash)}
     .st-key-editor textarea {background:white;line-height:1.6}
    @@ -109,3 +153,3 @@
     .st-key-quality h3 {padding:0;color:#92400e}
    -.measure {font-size:.9rem;color:#475569;font-variant-numeric:tabular-nums}
    +.measure {font-size:13px;color:var(--muted);font-variant-numeric:tabular-nums}
     .measure b {float:right;color:var(--ink)}
    @@ -116,3 +160,7 @@
     [data-testid="stTable"] th {background:var(--wash);color:var(--forest)}
    -@media (max-width:1150px) {
    +[data-testid="stTable"] :is(th,td) {font-size:13px;padding:6px 10px}
    +@media (min-width:1440px) {
    +  .st-key-overview {grid-template-columns:repeat(6,minmax(0,1fr))}
    +}
    +@media (max-width:1050px) {
       .st-key-reductions,.st-key-overview {grid-template-columns:repeat(2,minmax(0,1fr))}
    @@ -133,4 +181,8 @@
     }
    +@media (max-width:1059px) {
    +  [data-testid="stMainBlockContainer"] {padding-top:60px}
    +}
     @media (max-width:760px) {
    -  [data-testid="stMetric"] {padding:.7rem}
    +  [data-testid="stChatMessage"] {max-width:100%}
    +  [data-testid="stMetric"] {padding:10px}
       [data-testid="stMetricValue"] {font-size:1.4rem}

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -45,4 +45,4 @@
       [data-testid="stSidebar"][aria-expanded="true"] {width:256px!important;min-width:256px!important}
    -  [data-testid="stHeader"] {background:transparent; pointer-events:none}
    -  [data-testid="stHeader"] button {pointer-events:auto}
    +  [data-testid="stHeader"] {background:transparent;height:0}
    +  [data-testid="stAppViewContainer"]:has([data-testid="stSidebar"][aria-expanded="false"]) [data-testid="stMainBlockContainer"] {padding-top:60px}
     }

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v
    test_chat (test_app.WebTests.test_chat) ... 2026-12-15 17:37:56.538 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_drafts (test_app.WebTests.test_drafts) ... 2026-12-15 17:37:58.235 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_errors_and_starter (test_app.WebTests.test_errors_and_starter) ... 2026-12-15 17:37:58.906 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_filters (test_app.WebTests.test_filters) ... 2026-12-15 17:37:59.073 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_missing_files (test_app.WebTests.test_missing_files) ... 2026-12-15 17:37:59.616 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_navigation_and_metrics (test_app.WebTests.test_navigation_and_metrics) ... 2026-12-15 17:37:59.875 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_search (test_app.WebTests.test_search) ... 2026-12-15 17:38:00.391 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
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
    test_cli (test_support.Demo.test_cli) ... ok
    test_delays (test_support.Demo.test_delays) ... ok
    test_failed_first_import (test_support.Demo.test_failed_first_import) ... ok
    test_generation (test_support.Demo.test_generation) ... ok
    test_invalid_and_parameterized (test_support.Demo.test_invalid_and_parameterized) ... ok
    test_missing_and_unrelated_database (test_support.Demo.test_missing_and_unrelated_database) ... ok
    test_no_order (test_support.Demo.test_no_order) ... ok
    test_open_tickets (test_support.Demo.test_open_tickets) ... ok
    test_reference (test_support.Demo.test_reference) ... ok
    test_refresh_and_constraints (test_support.Demo.test_refresh_and_constraints) ... ok
    test_reproduce_and_protect (test_support.Demo.test_reproduce_and_protect) ... ok
    test_rollback (test_support.Demo.test_rollback) ... ok
    test_samples (test_support.Demo.test_samples) ... ok
    test_search (test_support.Demo.test_search) ... ok
    test_templates (test_support.Demo.test_templates) ... ok
    test_tie (test_support.Demo.test_tie) ... ok
    
    ----------------------------------------------------------------------
    Ran 73 tests in 8.392s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmp6_qrq0_2\eval\archive\20261215T120801201986Z
    ✓ • 12.42s

## Assistant

The first test run passed all 73 tests. I’ll now inspect the compact layout in Chrome, especially the sidebar controls, chat bubble alignment, and how much of the ticket workspace fits above the fold.

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((850,600));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            shot()
            print(js("""[...document.querySelectorAll('[data-testid*=Sidebar],[data-testid*=Bottom],h1')].map(e=>[e.dataset.testid,e.clientWidth,e.clientHeight,e.getBoundingClientRect().top])"""))
            js('document.querySelector(".st-key-starters button").click()');time.sleep(1);shot()
            nav(1);time.sleep(1);width(1440);shot()
            nav(2);time.sleep(1);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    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UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAH580UUVZ8mFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAH2x8JP+SZ+G/wDrxT+tddXI/CT/AJJn4b/68U/rXXVJ9PR/hx9EFFFFI1CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA+2PhJ/yTPw3/ANeKf1rrq5H4Sf8AJM/Df/Xin9a66pPp6P8ADj6IKKKKRqFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB9sfCT/kmfhv/AK8U/rXXVyPwk/5Jn4b/AOvFP6111SfT0f4cfRBRRRSNQooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPtj4Sf8kz8N/8AXin9a66uR+En/JM/Df8A14p/WuuqT6ej/Dj6IKKKKRqFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB9sfCT/kmfhv/rxT+tddXI/CT/kmfhv/AK8U/rXXVJ9PR/hx9EFFFFI1CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA+2PhJ/yTPw3/14p/WuurkfhJ/yTPw3/wBeKf1rrqk+no/w4+iCiiikahRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAfnzRRRVnyYUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAfbHwk/wCSZ+G/+vFP6111cj8JP+SZ+G/+vFP6111SfT0f4cfRBRRRSNQooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPtj4Sf8AJM/Df/Xin9a66uR+En/JM/Df/Xin9a66pPp6P8OPogooopGoUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAH580UUVZ8mFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAH2x8JP+SZ+G/wDrxT+tddXI/CT/AJJn4b/68U/rXXVJ9PR/hx9EFFFFI1CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA+2PhJ/yTPw3/ANeKf1rrq5H4Sf8AJM/Df/Xin9a66pPp6P8ADj6IKKKKRqFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB9sfCT/kmfhv/AK8U/rXXVyPwk/5Jn4b/AOvFP6111SfT0f4cfRBRRRSNQooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPtj4Sf
    ... command output truncated for persistence ...
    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IsnnK7wqxEmAN4JH3sADPXgVboopAZc/hjRri3Fs2mWiwCYXDRJEqpI4zywAw3XvVo6XYMctY2pOwR5MK/dAIC9OgBIx7mrVFO7FYgextZDl7WBuSfmjB5JBP6gH8BVaLw/o0CxpFpGnxrFJ5sYS2QBH4+YYHB4HPtWhRRdjK9tp9lZPLJa2dvbvMd0jRRqhc5zkkDk8nr61WuPDuj3UckcumWmJITbsyxBW8s9U3DBCnJ4B71o0UXYFW60ywvkKXVja3CFPL2yxK425B28jpkA49hViONIo1jjRURAFVVGAoHQAU6ilcAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigApi/ff6j+Qp9MX77/UfyFVD4kJ7D6KKK6zMKKKKAPz5oooqz5MKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPtj4Sf8kz8N/9eKf1rrq5H4Sf8kz8N/8AXin9a66pPp6P8OPohifef/e/oK4jxDqklrrl15VtZT3kUsbwWTwAy3KrET54br8hJGRwMEdWFdun3n/3v6CmT2dtcyQyz28UskDb4ndATG3qp7GuJWu793+Z1Xa2PPdMe3u9XsYTpejXcE5a3WWG3QGWEK6s+N2QoG1eAQeRkcCtrxJa6Z/bVtDeWlhFFIjTiSa3V2uZsovlKT/EVA9zgY+6a67NFD5ew1KXc82ttfsYr6O+g0PTYEIMjypjYJC8WGaTblTH50m4Y45/B8mria20N9Q07T7tdRjkuZ4mTaZZ/MijVo/l5bYx44yBXo2T60ZNP3duUXNLe556viqITmSXwrbqZLeLUpnEibiApwwUgM5RRjgcHim/2tDH4eS+svCyQm11GOP7JHEGYsRh9oIGPlbG4dia9EzRk0e72HzS7nCWXi6fSYmtvsNmlisrx2squY4YIlZQN/y8L83B78dKktfHWoM7M+lO6NKGKElZIkYwKFAC/M2ZieccD8u3yfWjJpqS7E2Zw7eO9Qn0Oz1aHSZE33whkt0dZWMflMxztzs2sBu7jaeOcVI/je8u9K1O6t7OOzNlcwxLJNMrKymcIxYDJQbfmyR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
    ✓ • 13.84s

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.45)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((850,600));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            nav(1);time.sleep(.8)
            print(js("""['[data-testid=stSidebar]','[data-testid=stSidebarUserContent]','[data-testid=stMetric]','[data-testid=stMetricValue]','[data-testid=stMetricLabel]','h3'].map(s=>document.querySelector(s).outerHTML.slice(0,410))"""))
            print(js("""['.st-key-local_notice','h3','[data-testid=stMetricValue] [data-testid=stMarkdownContainer]','[data-testid=stMetric]'].map(s=>{let e=document.querySelector(s),r=[];for(let i=0;e&&i<6;i++,e=e.parentElement){let c=getComputedStyle(e);r.push([e.dataset.testid,c.height,c.padding,c.margin,c.gap,c.fontSize,c.width,c.minWidth,c.maxWidth])}return r})"""))
            js('document.querySelector("[data-testid=stSidebarCollapseButton] button").click()');time.sleep(.7);print(js("document.querySelector('[data-testid=stSidebar]').outerHTML.slice(0,300)"));shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    ['<section class="stSidebar st-emotion-cache-ok0w5i effy0yf0" data-testid="stSidebar" aria-label="Sidebar" data-collapsed="false" id="stSidebar" style="position: relative; user-select: auto; width: 300px; height: auto; box-sizing: border-box; flex-shrink: 0;"><div data-testid="stSidebarContent" class="st-emotion-cache-1e2j9e0 effy0yf2"><div data-testid="stSidebarHeader" class="st-emotion-cache-4p11g8 effy0yf4', '<div data-testid="stSidebarUserContent" class="st-emotion-cache-13pxefn effy0yf1"><div class="st-emotion-cache-8atqhb eksftaj6"><div direction="column" height="auto" class="stVerticalBlock st-emotion-cache-1a7fwqm e71322m4" data-testid="stVerticalBlock"><div class="stElementContainer element-container st-emotion-cache-17rxzwy e71322m1" data-testid="stElementContainer" data-stale="false" width="100%" height=', '<div class="stMetric st-emotion-cache-1a6nqkv e1cukady0" data-testid="stMetric"><div class="st-emotion-cache-ocy457 e1cukady1"><label data-testid="stMetricLabel" visibility="0" class="st-emotion-cache-1kakagc e1cukady3"><div class="st-emotion-cache-zilg2u e1cukady8"><div class="stMarkdownEllipsis st-emotion-cache-z9n3rx e1ctih3t0" data-testid="stMarkdownContainer"><p><span role="img" aria-label="package_2 i', '<div data-testid="stMetricValue" class="st-emotion-cache-xwo9k1 e1cukady4"><div class="stMarkdownEllipsis st-emotion-cache-1guu8ay e1ctih3t0" data-testid="stMarkdownContainer"><p>1,000</p></div></div>', '<label data-testid="stMetricLabel" visibility="0" class="st-emotion-cache-1kakagc e1cukady3"><div class="st-emotion-cache-zilg2u e1cukady8"><div class="stMarkdownEllipsis st-emotion-cache-z9n3rx e1ctih3t0" data-testid="stMarkdownContainer"><p><span role="img" aria-label="package_2 icon" translate="no" style="display: inline-block; font-family: &quot;Material Symbols Rounded&quot;; font-weight: 400; user-sel', '<h3 id="edit-note-suggested-reply"><span data-heading-text="" class="st-emotion-cache-0 e1ctih3t3"><span role="img" aria-label="edit_note icon" translate="no" style="display: inline-block; font-family: &quot;Material Symbols Rounded&quot;; font-weight: 400; user-select: none; vertical-align: bottom; white-space: nowrap; overflow-wrap: normal;">edit_note</span> Suggested reply</span></h3>']
    [[['stVerticalBlock', '18px', '0px', '0px', '16px', '16px', '260px', '16px', '100%'], ['stLayoutWrapper', '35px', '16px 0px 0px', '0px', 'normal', '16px', '260px', '16px', '100%'], ['stVerticalBlock', '246.891px', '0px', '0px', '16px', '16px', '260px', '16px', '100%'], [None, '246.891px', '0px', '0px', 'normal', '16px', '260px', '0px', 'none'], ['stSidebarUserContent', '262.891px', '0px 0px 16px', '0px', 'normal', '16px', '260px', '0px', 'none'], ['stSidebarContent', '940px', '0px 10px', '0px', 'normal', '16px', '300px', '0px', 'none']], [[None, '23.3906px', '0px', '0px', 'normal', '18px', '658.938px', '0px', 'none'], ['stHeadingWithActionElements', '23.3906px', '0px', '0px', 'normal', '16px', '658.938px', '0px', 'none'], ['stMarkdownContainer', '23.3906px', '0px', '0px 0px -16px', 'normal', '16px', '658.938px', '0px', '100%'], ['stHeading', '23.3906px', '0px', '0px', 'normal', '16px', '658.938px', '0px', 'none'], ['stElementContainer', '7.39062px', '0px', '0px', 'normal', '16px', '658.938px', '16px', '100%'], ['stVerticalBlock', '230.891px', '12px', '0px', '8px', '16px', '682.938px', '16px', '100%']], [['stMarkdownContainer', '37px', '0px', '0px', 'normal', '28px', '112.734px', '0px', '100%'], ['stMetricValue', '41px', '0px 0px 4px', '0px', 'normal', '28px', '112.734px', '0px', 'none'], [None, '102px', '15px', '0px', 'normal', '16px', '142.734px', '0px', 'none'], ['stMetric', '124px', '10px 12px', '0px', 'normal', '16px', '168.734px', '0px', 'none'], ['stElementContainer', '124px', '0px', '0px', 'normal', '16px', '168.734px', '16px', '100%'], ['stVerticalBlock', '145px', '0px', '0px', '12px', '16px', '1072.41px', '16px', '100%']], [['stMetric', '124px', '10px 12px', '0px', 'normal', '16px', '168.734px', '0px', 'none'], ['stElementContainer', '124px', '0px', '0px', 'normal', '16px', '168.734px', '16px', '100%'], ['stVerticalBlock', '145px', '0px', '0px', '12px', '16px', '1072.41px', '16px', '100%'], ['stLayoutWrapper', '145px', '0px', '0px', 'normal', '16px', '1072.41px', '16px', '100%'], ['stVerticalBlock', '1168.45px', '0px', '0px', '12px', '16px', '1072.41px', '16px', '100%'], ['stMainBlockContainer', '1216.45px', '24px 28.8px', '0px', 'normal', '16px', '1130px', 'auto', '1536px']]]
    <section class="stSidebar st-emotion-cache-1ya0ytk effy0yf0" data-testid="stSidebar" aria-label="Sidebar" data-collapsed="true" id="stSidebar" style="position: relative; user-select: auto; width: 300px; height: auto; box-sizing: border-box; flex-shrink: 0;"><div data-testid="stSidebarContent" class=
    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2sersR9aLBcAcs5HQtUlufkI7hjTAABgUhXnIJB9jQBYoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLliq68liOhY0m1jwXYj604DAxQA+A/u8dwTn86kquV5yCQfY0Yb++350WC5Yoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRtY9XbH1osFwBy7kdCaktz8pHcMaYAAMCkK85BIPqDQBYoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLlioM5kcjpn+lJtY9Xb86UAKMCgB1ueGHfdUtVyuTkEg+oow399vzoAsUVXw399vzow399vzosFyxRVfDf32/OjDf32/OiwXLFFV8N/fb86MN/fb86LBcsUVXw399vzow399vzosFyxRVfDf32/OjDf32/OiwXLFFV8N/fb86MN/fb86LBcsUVXw399vzo2sertj60WC4A5dyOhP9Kktz8rDuGNMAAGBSFcnIJB9RQBYoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLliiq+G/vt+dGG/vt+dFguWKKr4b++350Yb++350WC5Yoqvhv77fnRhv77fnRYLlioDzK5Hr/AEpNrd3b86UAKMCgBaKKKACiiigAooooAwJPG2lxaq1g0d5sW4Fm955P+jJORxGXz97kDOMZIGc8VJdeM9AtjZgaraXD3s0cECW8ySM5dtoIAPKgnk9qp3HgWC4vpZG1K9FhLdi/fTwE8s3Awd+7buxuAbbnG4fhWe/wq01ktIV1C8S3gitIniVY/wB99nzsO7blchjnbj1qlYXU6eLxBo9w0Sw6tp8pmkMUYS4Ri7jGVGDyRkcD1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UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUwk5o596VzN1BxUEgkDI6H0pajyfU0ZPqaLi9oSUVHk+poyfU0XD2hJRUeT6mjJ9TRcPaElFNU5p1M0TurhRRg0UDCiiigAooooAKaUUsGKgsvQ45FOooAKKKKACiiigAprIr4DKGwcjIzg+tOooAKKKKACiiigBMDO7AzjGe9LRRQAUUUUAFFFFABTPKjMol8tPMAxv2jdj0zT6KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAMjxRDcXGgahDaRtLO8LBEU4LH0/GsPQI55PEEM0fh1tIt47eVZWGQJGJTH8IyODjv14Fad54z0iyupbab+0fMiYo2zTrh1yPRlQg/UGov+E80T/qKf8Agruv/jdLU86o6bldyWnoYN5faxp32i9T+0zqNvJdS3InD/Y/s6q5Tb/B2jxt+brnvU3/AAkviphD5GnJLFJLgXD2kiBhtQ7SvJUZZxv6fLWtJ440GWNo5E1J0cFWVtKuSGB6gjy6UeO9DUAAamAOABpV1x/5DoRk+XpUt8xmiaj4gvY7lL+BYXe082Flt2Ty5N7rsOSdxwqt261laZrHiNPsv2mK52yxW6z3MllI5R9jlh5QIwSwALDjueorZ/4TzRP+op/4K7r/AON0f8J5on/UU/8ABXdf/G6Cm4ae/t5nPQa94usrJoRpszSLcOqyTwSSfu8uVYkcnJAXGPlAB5yK0LXV/EkGpiC4jkmje/ZHAs3PlxEJt2vwpUZbJJzx0PStH/hPNE/6in/gruv/AI3R/wAJ5on/AFFP/BXdf/G6Fp0F7v8Az8/E6NO9OrN0fXbLWUle0+1YjIDedayw9fTeoz+FaG9ff8qaPRpyTimjlfFvhzVdSvPt2nC1mkSFFh8+Z43tnVyxeMgEZYEKc4+6M5GRUni+4vptI06aKHVILSS5jOoR2at9qjgKtkDZlvv7A2znGcV029ff8qPMX3/I07lnn7+J9fs5jp+l6bePbK5NtPe2dy/7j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
    ... command output truncated for persistence ...
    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avXXh/Tb24a4nty8rYy3mMOnsDir3mJ/fX86PMT++v50agOAwMCim+Yn99fzo8xP76/nSAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAdRTfMT++v50eYn99fzoAF/1j/hUR/1z/h/KpU5LN2PSoj/rn/D+VMQtFFFABRRRQAUUUUAOt/8AVD6n+dSMwUZJwBUdv/qh9T/OllUsvHJBzj1oAFlVjjBB7ZHWuZ8caddXk+hta3Gqwg6hHFOLK4kjBhKsW3hCOMheT0/GuiALkAKRggkkYqjq/iS00a+sLGaK6muL8uIUgiL8LjcTjoBuFC3Vg6M84uLrXYLnULWSfXptP+3s82oWv2nzFRhOUhRGGV2sIgWjypBXPeum8JWery68t3qM2qRtb6ZALmKaZ/Jmu5FBcqhOwbAoHyjGXPpXUx63pU0gij1OyeQttCrOpJOM4xnrjmql34u0azEDm7WaOdlRJIP3iEtKkQGVyPvyKPz9Kab2Bo5r4gXfihYdEfS4LyB3Mx1CKyYyMkXl/NsOADIBnZnGWx3qlL4/8Q2+o3i2Wh3l3pNlGrgyWMyzyKHCEKSTvYhg4JAOAePTvda1e10DS7jU70yC3t13P5aFm644A6nJqrp3ivStRjkbzzaSRTC2khvFMEiSEAqpVsckEEYzkHihPyBnIS+N/FNpJe2Nzp8DXljHE80lpaSTLmbZ5YC7wcA+duOeAqnvTtf1rxZrfhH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
    ✓ • 19.75s

## Assistant

Chrome exposed two Streamlit defaults that the tests didn’t catch. The metric cards had a second layer of padding, and a negative heading margin caused the reply controls to crowd their heading. I’ll correct both and recheck the collapsed sidebar and smaller screens.

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -18,2 +18,3 @@
     .stApp :is(h1,h2,h3) {padding:0;font-weight:600;letter-spacing:-.02em;line-height:1.3}
    +[data-testid="stHeading"] [data-testid="stMarkdownContainer"] {margin:0}
     .stApp h1 {font-size:28px}
    @@ -33,5 +34,6 @@
     [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:var(--pale);font-size:12px}
    -[data-testid="stSidebarUserContent"] > [data-testid="stVerticalBlock"] {
    -  min-height:calc(100dvh - 88px);gap:var(--md);
    +[data-testid="stSidebarUserContent"] > div > [data-testid="stVerticalBlock"] {
    +  min-height:calc(100dvh - 84px);gap:var(--md);
     }
    +[data-testid="stSidebarHeader"] {height:44px;padding-block:8px}
     [data-testid="stLayoutWrapper"]:has(> .st-key-local_notice) {
    @@ -44,5 +46,6 @@
     @media (min-width:1060px) {
    -  [data-testid="stSidebar"][aria-expanded="true"] {width:256px!important;min-width:256px!important}
    +  /* Narrow the initial 300px width only. Respect the native resize handle. */
    +  [data-testid="stSidebar"][data-collapsed="false"][style*="width: 300px"] {width:256px!important}
       [data-testid="stHeader"] {background:transparent;height:0}
    -  [data-testid="stAppViewContainer"]:has([data-testid="stSidebar"][aria-expanded="false"]) [data-testid="stMainBlockContainer"] {padding-top:60px}
    +  .stApp:has([data-testid="stSidebar"][data-collapsed="true"]) [data-testid="stMainBlockContainer"] {padding-top:60px}
     }
    @@ -85,3 +88,6 @@
     .st-key-charts {grid-template-columns:repeat(2,minmax(0,1fr))}
    -[data-testid="stMetric"] {height:100%;padding:10px 12px;min-height:88px;font-variant-numeric:tabular-nums}
    +[data-testid="stMetric"] {height:100%;min-height:88px;font-variant-numeric:tabular-nums}
    +[data-testid="stMetric"] > div {padding:10px 12px}
    +[data-testid="stMetricValue"] p {font-size:28px;line-height:1.25;font-weight:650}
    +[data-testid="stMetricLabel"] p {display:flex;align-items:center;gap:4px}
     [data-testid="stMetricLabel"] p {color:#475569;font-weight:550;white-space:normal}
    @@ -124,2 +130,3 @@
     [class*="st-key-customer_"] {align-items:flex-end}
    +[class*="st-key-customer_"] [data-testid="stChatMessage"] {width:max-content;max-width:100%}
     [data-testid="stBottomBlockContainer"] {padding:8px clamp(16px,2vw,32px) 16px}
    @@ -186,3 +193,3 @@
       [data-testid="stChatMessage"] {max-width:100%}
    -  [data-testid="stMetric"] {padding:10px}
    +  [data-testid="stMetric"] > div {padding:8px}
       [data-testid="stMetricValue"] {font-size:1.4rem}

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.36)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((665,490));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            for i in range(3):
             if i:
              width(1440);nav(i);time.sleep(.8)
             for w in (1920,1440,1280,768,375):
              width(w)
              print(js("""[document.querySelector('[data-testid=stSidebar]').clientWidth,document.querySelector('h1').getBoundingClientRect().top,[...document.querySelectorAll('[data-testid=stMetric]')].map(e=>e.clientHeight)]"""))
              shot()
              if i==0 and w==1440:
               js('document.querySelector(".st-key-starters button").click()');time.sleep(.85);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    1920 []
    [256, 25.796875, []]
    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tWjRRcCjcHUi7CFYVQEYY9SO/FKz6gqoqpEz7cu2MDOfr6VdoouBTD6gY2JihDZAVc5+p6/Soy2rbxhLfbgZz0B/OtCii4FVftYujuwYc8dOn881DjU0PBjlGf4sA/pitCii4FGZtSEjtEkLJ0VW+vXOfTFDvqSxoEjid8DcTwM857/AEq9RRcCgzarggLb5IIBHb360521FXYIkTJngnr/AD/z+lXaKLgUDJqSW8f7mN5ejkHIHPbkdqdI2o7jsjhxgfy5xz61doouBRgbUty+ekG3ODtPJHr1+nalzqRiJ2wrICMDHUc5zz9Ku0UXAz92qnd+7gXkgY649etOjfUVibzEhLghUAzzzgk/hzV6ii4FW3e8LgTxIFxyynofpmrVFFAwooopAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAHoa+6/A//ACJegf8AYOt//Ra18KHoa+6/A/8AyJegf9g63/8ARa0menlnxSNuiiipPZCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAD0Nfdfgf/kS9A/7B1v8A+i1r4UPQ191+B/8AkS9A/wCwdb/+i1pM9PLPikbdFFFSeyFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAHoa+6/A//Il6B/2Drf8A9FrXwoehr7r8D/8AIl6B/wBg63/9FrSZ6eWfFI26KKKk9kKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD8+aKKKs+TCiiigAooooAKKKKACiiigAPQ191+B/+RL0D/sHW/8A6LWvhQ9DX3X4H/5EvQP+wdb/APotaTPTyz4pG3RRRUnshRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAfnzRRRVnyYUUUUAFFFFABRRRQAUUUUAB6GvuvwP8A8iXoH/YOt/8A0WtfCh6GvuvwP/yJegf9g63/APRa0menlnxSNuiiipPZCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAD0Nfdfgf8A5EvQP+wdb/8Aota+FD0Nfdfgf/kS9A/7B1v/AOi1pM9PLPikbdFFFSeyFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQB+fNFFFWfJhRRRQAUUUUAFFFFABRRRQAHoa+6/A/8AyJegf9g63/8ARa18KHoa+6/A/wDyJegf9g63/wDRa0menlnxSNuiiipPZCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/PmiiirPkwooooAKKKKACiiigAooooAD0Nfdfgf/AJEvQP8AsHW//ota+FD0Nfdfgf8A5EvQP+wdb/8AotaTPTyz4pG3RRRUnshRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAfnzRRRVnyYUUUUAFFFFABRRRQAUUUUAB6GvuvwP/wAiXoH/AGDrf/0WtfCh6GvuvwP/AMiXoH/YOt//AEWtJnp5Z8UjboooqT2QooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAPz5opRjPPSnfu/V/yFWfJjKKf+79X/ACFH7v1f8hQAyin/ALv1f8hR+79X/IUAMop/7v1f8hR+79X/ACFADKKf+79X/IUfu/V/yFADD0Nfdfgf/kS9A/7B1v8A+i1r4UfHOM496+6/A/8AyJegf9g63/8ARa0menlnxSNuiiipPZCiiigAooooAKKKKACiiigAooooAKKKKACikY4GaiVbmZFkjMSqwyNwJOKYiaiovIvP+ekH/fJ/xo8i8/56Qf8AfJ/xoAloqLyLz/npB/3yf8aPIvP+ekH/AHyf8aAJaKi8i8/56Qf98n/GjyLz/npB/wB8n/GgCWiovIvP+ekH/fJ/xo8i8/56Qf8AfJ/xoAloqLyLz/npB/3yf8aPIvP+ekH/AHyf8aAJaKi8i8/56Qf98n/GjyLz/npB/wB8n/GgCWiovIvP+ekH/fJ/xo8i8/56Qf8AfJ/xoAloqLyLz/npB/3yf8aPIvP+ekH/AHyf8aAJaKi8i8/56Qf98n/GjyLz/npB/wB8n/GgCWiovIvP+ekH/fJ/xo8i8/56Qf8AfJ/xoAloqLyLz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
    1440 []
    [256, 25.796875, []]
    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
    ... command output truncated for persistence ...
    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
    375 [['DIV', 331, 404]]
    [0, 60, [86, 86, 86, 92]]
    IMG/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAYEBAUEBAYFBQUGBgYHCQ4JCQgICRINDQoOFRIWFhUSFBQXGiEcFxgfGRQUHScdHyIjJSUlFhwpLCgkKyEkJST/2wBDAQYGBgkICREJCREkGBQYJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCQkJCT/wAARCAHqAMMDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD6jooqpqeoppVobuaOR4UI81oxny17uR6DvjtTEW6Ko6brFvqjzxx7kmgYB42xnaeVcY4KsOQR/Sr1MQUUUUhhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAVWv9Pt9TgFvdKzw7gzIGwHx2b1X1HerNFAFWx02207zjAh3zuZJHY5Zz7n0A4A6AVaoooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigArzHWvi5q2kXfiW4TwpHd6J4buVgvrtL8LPtKK5dYimDgOON3avTq8r034Vxa94r8YXfiSPVRp13qsc0FmLtktb2NYo/meNT8/zKRz6VUbX1/rVCe39eZ6FD4l0We9gsE1Wx+3TxLNHaGdRMyEZB2Z3dPasLxh8T/DvhTw5qOrLqmm3s9pE7x2cd5GHmdW27Bzn73B44wa830/4ca5H4lnstTtNaZT4g/tWHULKCzMJTzNyM0zfvl2qNpQdhgcGp1+Gt6vwg8Y2g8Np/wAJDqV3evEDGhmlRp8x4bsNvIGadlv/AF0/r5Ar3sekaL40sl8O6dqXiPWvDlpNeglHtr5Tbyc9EdyNxHQ+4NbF34h0awnSC71bT7eZ1V0jluEVmVm2qQCeQW4HqeK811Xw3eaL4vvNUufBD+KdPvtJt7K1igWFjYugbzIykhAVXLAllz05qp4B+GGoaV4s8PP4j0yG9i0vw2LdZ5MSxwXP2lnEak9SiNgNjtwabSv/AF5/18xXdv68j0+Hxb4duJRDDr+kySlHlCLdxliikhmxnoMHJ7YNO/4SjQf7KGr/ANt6Z/ZpO0Xn2pPJz6b84z+NeOaR8LLlfC3gqK88Lx/b7fxJJdajvjQuLZnmO5znlSDHxz24q1deF/E+i32sQ6X4elGj3XiZrphZ29vJMkBtlAkgSX5FzJuBOMjnFLlXf+tP8/wHf+vv/wAvxPWpPE+hQ21vdSa3piW9yjSQStdIElVRlmU5wQB1I6U9/EOjR6UNXfVtPXTWGReG4QQkf7+dv614r4L+HGtR6p4UTWvD0xsbHWNYuJUu/LkWGORV8lmC/KcnONoxnsKltvAmtaRNY30vhWTVNI0zxDqlx/YyeXlopseTPGjEIwX5sKSMbiRRyruK7/r5nsE3irw/bW1pdT67pcVveHFtK93GqT/7hJw34VpvIkcbSO4VFBZmJ4AHJNeGeJ/B2tah4hl1VfDWrW+kappK2UdjZWtlNLZHe5eN0lO2MPuDbkPXr0rt/Feja5a/CeLw1oUV5c6hPawaX5sjqZII2ASSV2Bwdqbskd+lJx003GnrqTfDn4oW/j2LVXl09tK+wlZoxNKD59o4Jjn6DAYK3HbHWumsPEuh6rc/ZbDWdNvLjyhN5UFyjv5Z6PgHO0+vSvLp/h54o8J6/Y3Vnfz+ILO50ifQ7hY7SK3+zRLGWgJCkbgH+XJ5G6q+i/D/AFfQ9L+Gtxpnh2G31XTbK6S/JRV2ytakKszA5IMmAetU1Hdf1v8A18xK56NrfjnSrXw/ruoaPqWmand6RZzXL28NyrlWRSQHCkkAkYqz4e8VWGs+HodVlvLKJktYp71VmXbaM0YchyT8uAc/NjjmvEY/BfjHUJRdzeHtUhnk8M6jYXCvFawxC4eMbYokhx8hb7pYnPt30NY8L39rqvh7wxBGIl8YaTZ2msQhhvgFoEMrkD+9GTHn1xRyLa/9a/5Bfr/XQ9Fn+KugXU2u6foupaXdappNuJgtxexxQTEqW4kyflXHzHGFzXQzeJNJ0+OyXVNV0yxuLxVMUct0i+axA4TJG8ZPBHWvK/GHhDVxqHxHtNP8MT3EWvaRGmn3Vusflh0hZWjOSGViSMcYPerem+HtR8P+Lb281XwTN4jj1O2sY7S6QQv9hEcSo8LiRhsUNl8rnOfUUkkwbf8AXyPTrfX9Iu9Sm0u21Wwm1CAEy2sdwjSxgdSyA5HUdRV+vKvh3oGr6D4xngsdFv7Tw4y3M0ratDB50M7ybsQSxsXkRjknf0GOe1eq0mthhRRRUjCiiigAooooAKKKxodcSTxDJp/nAoEwq+Wfvjr83507CNmisn+2nS5miaEOEcqu04OBuJz17L7dfxoj8QJJ5QNtIDJjbzwcnA/XA/GizC5rUVmNrBhv5oJVQRIQobOCPu8nnp83t+NRDXw7grGgQpkbpACDkfe9ByfrxRYLmxRVGx1I3cWTCwdEUvt55PTH4c1De6yLCaZZRGVQAooPzN0zzzj6EfjRYDUorLfXkSRU+zSsSxU47EdR7nBB/GkGt4tZblogyrIqKqNnqoPJH1osFzVorJm19IwB5DBt2whjyD/kqfxpG8QxRW6vIgMm3LKGx+n6iizC5r0VkJrpBYSQqGDEYD8YBYdT3wvSp49WD28sxgKbNuAXGCGJAJPbkc+lFguaFZlp4a0ax1m71u2022j1O8AWe7C/vJAMYGT0HA4HpUlnqn2ufyxAVU5G/cDkgAn8OetMj1GYzwxusIDyPG205OQxAwM5xxycGgDSorLbXYUkkV0ACbud47buCOxO0/mKYdfBR2S2YYZkUu2ASAeOmc5H/wBeizC5r0VkDX1WMs0O4qCxCuPf7vqOOvarVrqX2i48hovLfDHls8g4OOP8KLBcu0UUUhhRRRQAUUUUAFFFebaf8Xl/t3VbXVI7CLT9Pkukllt5Xea2EUojQyqRj94ThQDnP6NK4j0gKoJIABPU4oCqBgKAPYVweq/FrSjo5udCM15dZjyrW0hSANOIj5pHCZO7GTzjPSth/iJ4eS3jn+0TlZY2kiVYHZ5Nswh2qoGSxkIAHfOafKwudHsU5yq89eOtGxTn5V568da4r/hZ1o2r3FhJZXWnR209vHJPfwOgZZI2cgDHysAv8XHBq2vxO8PuiYGp+bK8axW5sZRLMHR3RkTGSrCN8H25xSswudSkSRlii4Lncxz1NKUU5yqnPXjrWFoHjjRfE941rpUs9wyQJcO/ksqIrqGUEkcNgjj6+hrndF+LFlJFcS64lxZkzXTQxpYy/u7eGTyyztzk7sDOBywUAnq7O9gv1PQCoPUA856Umxcbdq4PbHFcnc/FLw7Zxs1x/aUUkfmmW3axl82ERqruzpjKgI6tnpg0ap8QLX/hFNb1nSA7zaWBvjuoHj5IVlO04JUqwII65pWYHWlVPVQce1IUU9VX8q5a6+J3hyxt/PvJby2Vbn7JKs1q6NC+FI3qRkAh1IPcHPrUV18WPCtnaNdzXdwsInkt1b7O371o87yo7hccn6eooswudftX+6OuenejAIxgYNcLYfE62+03n9oNGLeO4kigFtBI8kg+0LDEcDIOSw98npir0XxS8LS3djZ/bZUub1/LWJ4GVon8xowsgIyh3qy8+npzT5WF0dYAB0AFG0ZzgZHfFLRUjGeTH5hk2LvIwTjrS7FznaueucU6igBNq8fKOOnFG0A5wM+uKWigAooooAKKKKACiiigArmL74ceHNQiMc9tPzLPMWSdlbdM+9+Qc43hWA7FQR0rp6FRnG4EKD04zTvYDlrr4caJelGuJdUlcIkcrG9kzcBJPMTzOfm2sSRnpnHSmf8ACsPDm+Z/LvgZN2zF3J/o+ZRNmLn5CJBuGP5cV1vlN/fH/fP/ANejym/vj/vn/wCvRzeYWOYl+Hmh3F39quhe3UjeV5nn3LOszRqyqzg9W2uwJ7il074faHplxb3MS3ks9tIjwy3F08rIER0RAWP3FEj4Hqc103lN/fH/AHz/APXo8pv74/75/wDr0cwrHO6L4E0XQdQt7+zW6M1rbG1gEs7OsUZxkKD67R/k0jeAdAeKaKS1keOaGeB1aVuVml818c8HfyCOR2ro/Kb++P8Avn/69HlN/fH/AHz/APXouOxy6/DrQdkwlW8uJbiKeGeee5d5ZVmRY33MTk/KigemOKtz+DNHuLDU7CSKbyNUWNLkCVgWCIqLgjlflUdK3fKb++P++f8A69HlN/fH/fP/ANei4rHG3fwo8M325rlNQllkL+dO97IZJw+zIds8geWgA7BR71K3wy0A3smoBtSW/klMpvEvHWbldpXcD93HGPYegrrfKf8Avj/vn/69N5DFW6/zp8zCxzv/AAr/AEH7Y155E/nNOLgnzm++JhNn/vtQfpxS2ngLRbDVBqdoLy3uDI0knl3Lqs5aRpMOucMAzsQO2cdK6JQzkhcADqTS+U398f8AfP8A9eldoLCUUvlN/fH/AHz/APXo8pv74/75/wDr0hiUUvlN/fH/AHz/APXo8pv74/75/wDr0AJRS+U398f98/8A16PKb++P++f/AK9ACUUvlN/fH/fP/wBejym/vj/vn/69ACUUhBQgNg56EUtABRRRQAh6U7JFumO4H8qaelO2lrdMdgP5UMT2OdsvGFle3i2scNwHLKhOYzsLZ27gHJGSpHSt+7vYrCwmvbgkRQRmRyBkhQMnisa28L2FtcpcIbpnRlYB52YErnbkd8ZOM1sX1hHqOnT2M5YR3ETROUOCARg4pGGH5teYjbW9LQPv1KzTyzhw0yjYeeDzweD+RpLrXdLsYPPuNQtY4shdxkHUlR/Nl/MVjX3gW1muLee1uZreSO4aZn+UkhmZjjIxnLcZzxSp8P8AS4l2RT3scYUKiB1IjP7o7hlc5zCnXI68c1WhvqbEuu6Xb3E1tNqFtFLAiPKskgXYrZ2k59cGmx6/pj+fuvYIvIkMb+a4TB4556jkc1W1Lwta6lem9e5uopyqDMZXAKhwDgqecSOPx9Rms5vhtouJAj3cayMjlRICMquwdQf4SR+PrikrdRu5vHWdMUyA6jZgxsFcGZfkJOADzwcgj8KuVzkngLSnVQj3MRUsQY2UFcyF+Dt4OTgEcgcV0dDsAVDJ/rf+A/1qaoZP9d/wH+tCBixHCyH0P9BXP6l4rtdMmnSeGTZA6xtIZYkBYhTgBnBPDDtXQRDKyD1P9BWLe+HLW8mneSW5UTuryRqw2lgAAcEHHCjp6Unuc+I5re6bkJJU57ViR+N9HkjuZBJMFtiwcmI/whySPX/Vv+XvW3CCFOe9c3/wr3SSswaW7Pms5OGUY3CQHovP+tbk5PTnAxTVupvG9kaTeKdISye7a7RUQOSh4fCuUY7euMg81KviDS2leMX1uAiI/mFwEIcsFw3QnKNx7Vj3Hw80u6bMl1qG0CQKnmrtUuWLEDb/ALR/IUs/w80i5JeaS7eRmLu5ZfnJMhbI24581sjHpjFPQNTfn1GytZRDcXlvDIVLhJJFVio6nBPTg81BLr+kwXRtZdRtY5gpcq0gGAG2nP4kCqOreDdO1meWS5e4CyoqvGjAKxVWVW6ZBAduhx6g1Uu/AsMkamC/uluPOEryybG3/vklORtxnKccY55zSVhu5tXGvaVaWj3k2o2q26LvaTzARjbuzx145+lXVZXUMpDKwyCOhFcz/wAK+0rY0YnvRG6OrJvXDMyFC/3fvYY+3tXTIuxFUsWwAMnqaHboCuMn6p9f6U2nT9U+v9KbQAUUUUAIelSIypCrMwUBRkk4qM9K5z4g+G77xV4VGm2H2cyNLFIyzttVlU5IyVYZ+qsPbuExN2TaOp3p83zL8vJ56U3z4sZ8xMY3Z3Dp615RpPwt17TU1iOY2dxFqFibJkS6KM+4Aly5ibOCNqhg2FY88YMdr8KNdbU7a61AaRLHDZeTttz5IDBW2phYwMbipJGFOD+7zzTsYqrP+U9eBBzgg460VzngnQtU8PWlzZahPb3EYk3RSoDvk9WfPf7o6nGOuMAdHQzaLbV2rBRRRSKCiiigAqGT/Xf8B/rU1Qyf67/gP9aaEx0PAcn+9/QU4SRtt2up3cjB61TvYpptMvYreKCaZ43WOOckRuxXgNjnaT19q8z0j4Ya9pur6TqkUOnW8lnvlmijucoXzIdkWIh5UbeZyBxhRkEjNHUznNxtZXPWRIh6OvXb17+lCuj42srZ5GDXluj/AAr1K1SA3f2DzIdStrjMUr/vFjDCSY8D97IGGRz90fNXQeEvCWqeHNZml8y2OnSowEe4tJENxKoDgcc7j05Y8dDRYUakna8Ts6KKKRsFFFFABRRRQBHP1T6/0ptOn6p9f6U2mIKKKKAEPSpISDEuOwwaZTGCZ5IB+tAFmiquI/7w/OjEf94fnRYLlqiquI/7w/OjEf8AeH50WC5aoqriP+8PzoxH/eH50WC5aoqriP8AvD86MR/3h+dFguWqhcgynHYYNR4j/vD86eoAHHSiwDoSMuvfOalquwU8tgU3Ef8AeH50WC5aoqriP+8PzoxH/eH50WC5aoqriP8AvD86MR/3h+dFguWqKq4j/vD86MR/3h+dFguWqKq4j/vD86MR/wB4fnRYLksxBZB3BzSU1QoHy4p1ABRRRQAU6PakQY9SMn3ph6Up/wCPeP6D+VDE3ZXF88f3alGCMiuZ0/Tr+PxNf3c9zdfZWQCCEylomzyWxj5SMYx6HOea1Ndku4vD1/JY7/ta20hh8tdzb9pxgYOTmpM6U3Ju5pUVxTa54gitkgtoJJNsMUhuHtZZGJ80BwchD90nAC54PpRH4h8VJCSulBwm/wD1sUm9sIXHTA5xtHHUjr0N8przHa0Vxdx4o8RtdyG20iYW8E5UK1q4adfLlwuc8fOiDd0+ccDuReIfEl7Np8b6c9qrzxGRkt5D5iGQhuoxHgAZz13cGjlYcx2lFctqHiPWreS6WHTciOdo0BtpXwoUlWyvDbyABj7ueaS11zX7nWLeGaxNra/aWjlxbuwKmMlfnz13DBOMZxyaVgudVULgLIQOARmpqhk/13/Af60IGLCASzEcg4FSZUdxUcRwkh9/6Cue1TxFLY3pSKyae2gz9qlDYKfKG+Ud8AgnOOOmTxSZnUqqCuzpqr2uoWd80q2t3b3DRNtkEUgYofQ46Hg1JCflI9DXGP8AD+/jVxbaw0fmOXkIyrY3yMFDDoo8wNj+8vvw0WndXO3pskscIDSOiAsFBY4yScAfUmuTm8IarIpUauc+bI3ml5NzbjlXOGxuQcAD5TnpUdz4H1Cf7OBqxOyQSl3LsyuJi+5RuxnBVeRxsGKLId2dhLLHCu+V0jXIXLHAyTgD8SQKdXExeBdTCWiz6w1wIZI5GErOwBWRHJUAgZbaQQc4zx3rtqGkCYUUUUhkUoAZSOCTg+9JTp+qfX+lNpiCiiigBD0qRFDQoD/dFRnpWb4l1i48P+HptUtre3uDbR+Y6TzmIFQOcEKxJ6ADHJNDE7W1NTyP9r9KlAwMCuG0f4jXmqX+q6ZLof2S/sLVrgQvM7ZKkBlbbGSASQVKhtw5wDxUFt8ULy6Fh5WghzfWLXUYW4bKsjhXQ5jAOOTgEsADlVpWMo1aa2PQKKxPCnii38VWL3cCrFtbHlb9zqvYtxxkhvXp65A26GrG0ZKSugooooGFFFFABUMn+u/4D/Wpqhk/13/Af600JixDKyD1P9BWddaJaXVyZ5opCx271WRgkmOm9QcNj3rSg6P/AL39BUlJkTpqe4yJSq8964abxjrsFt9njsHluhFLI00lu4CFXOOAORsHbvXeUU0WlZWONbxnrTm4EOgn908gUuzDIRJG6AE/NsXH++Pxnbxffh1/4lgXzbn7JHExYOjnOwtlcbSATkZwMV1dRvbwyyxyvFG8kWTG7KCUyMHB7cUXXYLMkooopDCiiigCOfqn1/pTadP1T6/0ptMQUUUUAIelJNZ21/Zrb3cEc8LbWKSLkEggjj2IB/CnUiSNGNu3cB0OaAM+48IeH7uS5ln0eykkum3zu0QJkOCMk9+CfzpIPB3h22cvDothGxg+y5WEA+V0KfQ+lafnn/nmfzo88/8APM/nQLljvYjs9MstPeaS0tYYGnbfKY1A3n1P6/nVmovPP/PM/nR55/55n86Bqy2JaKi88/8APM/nR55/55n86LDuS0VF55/55n86PPP/ADzP50WC5LUMn+u/4D/Wl88/88z+dNyWYswx2A9KBMVFZ4pVRyjEkBgASpx15rzbTdd8c2lx4dGo6fqk2npJcDULpYEaSbmULujX5lChUI2r82ePQ+lRMFLKTgk5HvUu4eoo6kThzbOx52sHiyBlng1XWXhfXUt1iuII3b7KPlZ2xGCELZYH0281oeEb/wARLrMtjrEd5cW/lt5Fy0WxCAx+ZuOpPAyQcBTjnNdpuHqKNw9RQhKnZ3uFFG4eoo3D1FI1CijcPUUbh6igAoo3D1FG4eooAjn6p9f6U2iVgzKAc4OTRTEFFFFABSZApaj6mhsluw/I9aMj1rlY/iLoUlhBfK135M179hX9wdwk9SvUL7+nPSt+/vYtNtZLmdZWjj5YRRtI35KCaVyFVT2LeR60ZHrWa+uaeiBzcZU2hvgQpIMIxlv1HHWq9z4r0azkuI57zy2trMahICjcQHIDDjnp0HPTjmi4e0RtZHrRketVF1C0aKCU3ESLcJ5kW9gpdcZyAeenPtVQ+JNJF2tp9ti8xlDBhymCrNnf93GEbv2ouHtEa2R60ZHrVV760iEbSXVugkG5C0igOMZyOeRjmkl1GzgJEl1CGAY7N4LHaMnA6nAouPnLeR60ZHrWb/bumfaBbm9hWXyTcEM2NifLyx/h++vB9akOq2P2+OwFzE1zJG0ojVskKuMk46feHXrRcXtC6dp64NJsT0FZ1rr+lXu77PqFtIFQSE+YACp/iGeo9+1WkvbWRmRLmB2XGQsgJGRkZ57ii4+e5PsT0FGxPQVSuNY0+0GZr23XBVT+8B27iACfQHI5PFPl1G0gdVluI03RmYMzYXYCBnd06sPzouHOWtiego2J6Cqz6hZRHEl5bIcBsNKo4PQ9eh7Ui6jaGDzzcRxxeY0W+Rtg3hipHPuDRcOctbE9BRsT0FU59VsLYqJbuAM0ohChwWLkgbcDnOSPpmpY721mZViuYJGfIULICWx1xg8470XDnJ9iego2J6CkoouHMPAAHGKWmL1p9NFp3CiiigYVHUlR0mRIzo9JWPXp9UXyws1rHAyBeSysx3E/RsfhTtb0oa1p72TXU1sjspdogpLqDkqQQQVPcdxV+s/W31COx3aajPcb1+VQuSueRluB9cH6UjNpJMrah4bTUJUkN9cQ4s3sZBGiYkjbGeq8HjtiqM/gKyvHjkvL28uJUjSLedi7kQMApCqAR8wP1RarXQ8WiL7Lbm6O77TuuGMWRkyGPbx2/d4+vtxZmuvE20pFazfIfvlYsyDfwOuAdvU46/mDczfLu0y3ceFIJjE0d7dQNHZfYdyBCSgHBBKnawznIxnvWbH8NNLjhMX2u7fJJJfa3J8ztj/pq35Cr+tt4jW4kbTNph3Rqq7UOBtYs3PJ+baCPTOPUZzy+JNRjd40kZY55QAQkanaZVAXByy42Z3d8UCajfY0NQ8GWmqLpsd1eXkkNgqqImZSs+3HL8ck4wfqaqD4c6YIkjN3eMNgWVmKF5SCxVi23IILnpjIABqSC48VLcBri33Ri5OY4lj5j56Me2Me+c8iumUllVipUkAlT1HtQUoxl0ORk+GmmSDb9svQFB2Y2AqS6uSSFy3KDgngHA7Vf0fwZY6JqMd5azTYjR0SJgu1d4QNzjcf9WuATgc10FFFxqnFO9jn/wDhCtPMAhaWZgCuGwucKrKB06YanzeE7eSZ5ku54n3vJGVVP3RZizDkfNkk9c47Vu0UD5InL2fgwQagjyTBrO3wYEOGdm3oxLHaOMoOMnr2q/L4YtpILKNJ5o2soxHCwCnGGUgkEYP3RWzRRcFCJzk3gm2ksZbFL67it5cblUJknYFPzYzggDjoD7cVbuPDNvPZRWgnmQRPK4fCsSJN24EEY6McHqK2KKA5EYMvg6ycIqzzogfcygKd/wC98wDJGR83cckU7S/CNhpalUeeTMRiLFyrFcr/ABDnPygcEVuUUByR3sIBgADoOKWiigoVetPpi9afTRpHYKKKKZQU0rzTqxtH8V6frl9d2lpHe5tJXgeaW2dIXkRtrKjkYYgg9PSi1xNdzW2GjYao6zr1joelXmpXEnmRWcLTyJCQz7B1wM1d8+LbuMsYGCclh26/lRYXKhdho2Gs+68R6Za3LWn2gTXawrcfZ4BvkMbPsDgDqM/yJq+Z4QXHnR5Q4b5h8p9D6UWDlQuw0bT60edH5XneYnl43b9w249c9KT7RDnHnRZ278bx931+nvRYOVC7DRsNILiBuk0R6nhx26/lSG5gC7jPFt3bc7xjd6fX2osHKh2w0bDUMuoQQ3MNuSzNKWGUGVj2gk7z/D0PXvUq3ELFAs0RMgymHHzj29aLByoXYaNhojljlz5ciPjrtYHFPosHKhmw0bDT6KLByoZsNGw0+iiwcqGbDRsNPoosHKhmw0bDT6KLByoaFxTqKKBpBRRRQMK80X4X6lC+tS202jW95c3zalZagsUhnjm87egkBOCoBZTjqDXpdIWApp2E/M8mv/grfTXR+y6rZx26WklpEWhYSFWt/LIcjhvny+TknPbFXrz4Ya5K86W+raaluGvjAHt2ZmFzcRzOr5JGPkZcgZ5B6ivSt496N496fOxaHlVl8GLuyijRbzTGc25t3kMDb4wLw3CbGJJxtOw59BViL4PzmWMXN1pjwxSx7yluwe/QXSTFrgk/M+EKjr95j0OK9N3j3o3j3o52GhxU/wAPZv8AhFINEt5bArbanJfx288JNrJGZXdYHQfwgOOnAKjjHFY+qfCS81OW8IutJthc+ZIs0VswnjLWxh+zhs/6gZyF9OMd69N3ijePelcLo8w1b4Sra22p3mmRWSzl3nhjgg2uU+wNA0Sn/bkO89j35rOuPg1q+qaK0Iu9H0/7Vbxxy2kVqyxqywFFlJBz5u5stjGQACTivYN496N496fOw00PNrj4QmW2cGWwluJrm7muJHV1M6yxlFVnX5vlyT+J45NJa/CjUo7mzkudR0uZozas9ytnsntvIkLbLcrhVVwcNwM5Y4OcD0rePejePejnYKyOP8D+AB4Nniljktcf2ZDZziCPZ50yO7GU+uQ+OeeK7Km7x70bx70m77hdDqKbvHvRvHvSHdDqKbvHvRvHvQF0Oopu8Ubx70BdDqKbvHvRvHvQF0OopAc0tAwooooAQ0ynnpTKTMqgUUUUjIKKKKAEHQUtZmvx6lPppg0r5biVlXzPM8vyl6ls4PPGOh61ganq/iWxsjPcItsx+VFjEbvJIULAAE8gNheOTjIoRMpWOyopBnAz1xzS0FFHV9Vi0XTpL2ZS4TAVFIBdicADPHeqkni3SkXcsk03yltsURY7du7d9NuT7gVc1KTT44oTqXkeWZQEMwBUPg468DjPJrG1HT/Dl1v0omOzZsF/LjC5VVYAbiCANoYZ9OKCZN9DpEcSIrryrAEfQ06qKaxpwzEl1GTFIkBVTkhmxt/A7hz0q3HLHPGJIpEkRujIwIP4igpMcOlLWTr0V7IdPNoJyi3AM4iYglNrdcOpIzjufoaq6MdcGpeZqK3TwPGYwv7oIrB2O8gcjK7RjJ980ITdmdBRXKSWviVJZJI5JnWSVEMZlX5E8xjvXn+7gEdwR6VZ06DV7XSRZXTztdSzqgnDlwiFQWYEkkYAYcn7x44xQLm8joT0rN1XX7TR7m0guNxa5JA24+UDAzjqcsVUY7tWkapX1tpcknmX0doZNnDTbchVOeCegB5zQU9tCC38S6ddXMdvA0shkYIHWM7AxBIBPuFb8q1axP7H0aLUrW5SWCBrTCRwIyKoZg23PfPztgZ7mtGTVLGJ442u4d8jFFAcEkgEn8sHNAk31LQPIqSq8VzBK6LHNE7Mu8BXBJX+99PerFUjop7BRRRQWIelZ2r6omj2i3kyj7OrgTOTjy1PG7352j8a0T0qJ0WRCjqrqeoYZBpMyq7HNW3jYTkxf2TemdSysqgAblViwBOMkbSMDrkUq+OLTDt5EkiJhmKFflUhcYycsctjgcd/foDZ2zNIxtoC0v3yYxl+Mc+vHFH2O2+T/RoPk+5+7Hy8Y49OOPpSMLS7lfSNUGrWpm+zyW7K21o5CCR8oYcgkdGFXqaqKgwqhR7DFOoKXmZmu6zHoVil3KjyLu2lUAJOEZsDJGPu1nN43t4ZXilsriNo/ll+dDsbLjGM8j923PTp+GxqN9ZWMUBvioSaVYU3JuG8g4z6d+azV1Tw4+oNMHtmluIDmZgMMik5Xn2JJ45HJoRMt9yzpWujVb+8t44AsNuqlZvMB8wl3U8DoMp1961ayItd0CE4ivLONljHCAAhc8DAHqfu9fatYEMAR0PNA0/Mo6vpS6vbRwtMYjHKsqsEV+QCOQwIPWskeBbOPcYby6iJXaCNpxww9PRjWrrK37WajTzIJPMG/wAooH2YOdpf5c5x17Z71h3sXih/LZmkQWzGV2t3QCbjgAdSBk5BxnHGeKCZJdUOi+H1ikJga8uWjwAMBVYHCA/MBk5Ea/TmtzRtKi0XT0s4nZwpLF2zliTnJ5NYFuviq4slR2mAuIx+8kaJZIeBuJwO5JxgZAxnBrpNNSaLTbWO4MhnWFFkMjAsWAGckcE59KYRSvoiPVb6TT7aOaOJJN08UTBmK4DuFyODkjPSsjUfFc1pqUlnFBbEbzEjySldrAISz8cKQ+AfUe9bV/fWVhAsl9NFDGTgGTpkc/pjPtiqjXWgwxrG72ISQLGAwB3AEhQfUAq3XgYNJDfqQeH/ABG+uSsDbrChiEqAPl1+YqQ4xwcjI9q3Kx08RaIl20cU8KySKJXkC7VZfmG4scBvuH14HpUv/CS6PkD+0bcEoZMFsHaM5z6fdbjrwaAT7s0j0rJ1rw1ba2xkmlljk8tY1ZP4cOH+vUcjNaiOssauhyrAEHGOKwfEdtrpuvtGjA7zCI871G07iejcEdM9/wCVHUcthF8F2yIsSXUixKWwvloSFYfMMkZ7cHOVqO58CWVxEIftM8ce3BCKoJPz4O7GR/rDnHXA981o7HxdCwhjvJBEA/zuY3YkyMc5PT5Su3g9CDUsh8SWuVeeV5WlEMJAjMbqcruYAZDj75PC4XHfFMjTsamjeHotFmLwzMyuoDKyj73dgxy3OOmcZya2qiUYKjJOO571LTR1U1aNkFFFFBoIelMp56UgjcgHb+tJmc03sNop3lP/AHf1o8p/7v60jPlfYbRTvKf+7+tHlP8A3f1oDlfYp3+nW+qWywXKsyBg+FbHI/pgkfjWZJ4M0mc7pknlkMbQtI8pLOjAAqT3GFUf8BFbwifA+X9aXyn/ALv60CcG90YY8I6Wtq1usciq3UqQMnaVzjGOhPb361sRxrFGka52ooUZOTge561J5T/3f1o8p/7v60AoNbIy9bv7nTba3mto0k3XEccgfP3CcHGO/QDtzXP/APCb3onR/wCzvMgNvI/7okqXAVgoYqDv5K44GQee1doI3x939aPLk9D+dMThJ7HIp4xv3t2uDpUIjCZ3G5GC2GIOcbduF9c5IFdPbTC4topgCBIivggjqM9Dz+dT+XJ6H86DE/8Ad/WgFCS3M3WNHi1m0MLyywuFYJJG2Cu5Sp+oIPSqTeDdKklSWRJZHjcOm9twXljgAggDLH/Gt8RPj7v60eU/939aQ3TvujCPhDSnBDrO4O7IMpAOd3YYxje2MY61J/wjGn7ZN3nu8pBeR33M7YcZORgnEjdsdPStnyn/ALv60eU/939aA9n5Fe2t47O2it4t3lxKqLuOTgcDJPWsrXNdm0m5VUijeMRB2Dtgtlwvy+uBngcnIrcMT4+7+tBtyXDmMb1BAbjIB68/gKAcHayKWk3cl7YpNLtL7nQlBgNtcrkfXGfxq5QluY0CJGEVRgKuAAKd5T/3f1oBRY0feFSUwoykEjHNPqkbQVkFFFFBYh6VleIPETaC1gi2vnrcMQ7FmHlqNuW4Uj+LOWIHHWtU9KbPY2d6IWurSCdoSHjMsYYo3quRwfcUAc83xG0pElkaC8EcTOhfapVmUKQFIbDFg4IA7ZJwBUcfxBha4kQ2F22SoihWMCVsojfNuYAY3H8s5rfXQtIQELpVioIYHFuoyG+9279/WpU0zT4ipSxtkKgBdsKjGBgY49ABRoBR0DxTZeJHuBZR3ISAgeZJHtV+SDtPsVIIOD+BrYqC2srSzaR7a1hgaUguY4wpfHAzgc1Pn2P5UPyAoanqT6b9i2wCVbi4S3Yl9uzd/F0Oee3FYreNpEuI7ZtOxK0k0bYlJUFZDGgDbersAOcAZ610rJHKqeZGH2kMNy5wR0I96hl0zT52VpbG2kZC5UvCpKlvvY479/WheYHPzeN2t9Ot7qSxTzcSNdQiU7oQkioyjK/MwLDjgHB56VreH9afWreaSS3SB4nVSEk3qQ0ayKc4HOHGRjrnr1qdNH0yPydmm2i+QQYtsCjyyM4K8cYyenqantbW2sYvJtbeK3jyW2RRhVyepwKNAKWtau+jw20qwLMkkyRPlipUMQMjCkd/4io7ZyQKyIvGtxNo9xfJpg821nEc8RkYeUmwOznKBjtBwQFPIOM10U1na3TQvcW0UzwtviaSMMY29VJ6H6VC2i6U0axNplmY1O5VNuuAc5yBj15+tCAi0rWG1G8v7Z4Uj+ysuxlZj5iMCQ2Co9D0yD2J5rTPSoLe0tbMyG2tooDKxeQxxhd7HucdT71MTx0P5UMZmavrD6VNZIIY3iuJPLeR3KCM44OdpHXjkj2z0qm/ia4i0m3vpbGNWecRunmtgRl9okU7PunqNwUe/TOvcWFleOklzZwTuilVaSIMVBGCASOAR1qGPQ9IiEYj0qxQRMGjC26jYRkgjjg8n8zQrdRGM3jC6W4WE6dCQZtgkW4Ox0LpGrJlPm+aTB7fKcE8VsaHqFxqmni6ubeKAs7hBFIXVlBIDAlVPOM9OmKdBomk2xjMGl2URicyIUt1XYxGCwwOCRxmrkaJDGscaBEQBVVVwFA7AUdAHN0/EVjaj4h/szUmtpoAYBaSXIkDEMSmMqAVwTg9mJ9QMg1sE8dD19Krvp1jLcNcyWVu87AK0rRAsQDkAnGeCAaQzmoPHjSXhsprKGCWMESytOTCrFWZAH2dwpySBjHetLTNc1C+vra3m06KBJbYzyHzmLxfNtX5Sg4bkjJBwDkDpV06FpBjSI6VYmNEaNV+zrhVb7ygY4B7jvVi2s7WyUJa20MChQoEUYUAAkgcdsk/maq6ESTdF+tMp0pyB1602kAUUUUAIelVNS1ZrBre3gtJLu4mVnWNGVcIuNxyxx/EBj3+tWz0qK+0my1aGJLyAShOVOSpGRg8jBwRwR3oBGKfiDpLJC0MV7L5zqi4gYDnGTk9Qu5c4z170q+P9GYEB5wwQtuMEgjOAT97b0ypGcde1XIPCGjwNcMbUSNcS+aSx+6cggLj7oGB09Oc1P8A8I1o/l+V/Z1vsxjbt4xz/ifzp6BqZ8vj3Q7WQRXc8tq5do/3sbKDgLkg9x8yjI7n61paNrCazFcSJBNCIZjFtmUqx+VWzg9PvVFF4V0aHbsshhWdgDIxHz/eGCfunuvT2q3p2l2ekwGCygEMbNvIBJLNgDJJ5JwB+VLQNRmoakum/Yw0EkguZ0g3IRhC3QnJ6fTNUrPxKLme2hewniM9xLbb96MisiFs5B5BAI46EEHpWrNaw3SRrPGsgRg6huzDoaqQeH9MtrVLSO2/cx7tis7NsypU4JJIG0kYHrSQGSfH2nvd3EFvBNOttN5ckqMu3Z8gMg55AMgHqcHHHXpqzP8AhF9FE4nXTLVJPMEpZE27mAABOOvQdfQeladN2GUNU1Q6XHbv9nedZZViOxgCuTjIB+964HYE9qyYvG8E+knUIrGdz5zRCEMu44jMhOc4+4Dx6jHvWzd6VZ6i9vLcxF3tyTGwdlK569CMg46Gqv8AwieieSYf7Pi2EgkZPYYHOemOMdMcdOKFYCTSNYbVZrtPsjwxwMgWQuGEm5d3bkEAqSD/AHhWkelRwW0NsHEMaxh2Ltjux6mpD0oYGXqHiC307UrLT3R2kuud2DtjXIUEnHGWIA9TVA+M45DOLSxluPJuVt8bwjPlym5Q3UblYZB/hPpWtfaNYam8Ul5apM8QIQtnjP8APoD7EA9abb6FplrM08NnGkjSeaW5+9gjPt95uPViepoVhGFa/EXT7q6gtxbujSzCHJlT5dxQL35bLrlRyvOeldZVCPQtOieN1thujlMwLOxy5/iOTyeBjPTHGKv0Owwbp+IrNu9cSx1BraeBxEts9y04IIVV65HUex74NaR6fjVCbQtOuLuS7lt98soUSZdtrhemVzg4+lIDOsvF8d8luY7GcNOkzAOyrsKAHa24gqSCD0xjvTtL8WRandwW4sriHzQRvcrgSBd+3g5I24IboauDw1pAtPsgsY/J2uu3Jzhxhuc55AA69hUlroenWdyt1DbgTqnliRnZm2/Uk89s9ccdKrQWpbm6L9aZT5ui/WmUgCiiigApVlKjBXOKSoY7yCTGJAMsVG4FdxHXGev4UAWPO/2T+dHnf7J/Oq0V7bTTGGOeN3AzgMDke3r0oivrWaNZEnj2scDLAHPp9faiwXLPnf7J/Ojzv9k/nVaS9tYYvOkuIljwWDbhggdcetJJf2kUbSPdQqifeJcccZ/lRYLlrzv9k/nR53+yfzqD7TBsZ/Oi2L95twwv19KaL61KNJ9oi2I+xmLgAN6ZosFyz53+yfzo87/ZP51Abq3Gc3EIwSDlxwR1okuYY4RMXBjOACvzbs9MY60WC5P53+yfzo87/ZP51XN3bqcGeMNwNpYA5PQY9aEvLeRFZZ48MFIBYA89OPeiwXLHnf7J/Ojzv9k/nULXECsUaaIMCAQWGQT0pDcwhBJ5qFCSN4YY49/wosFyfzv9k/nR53+yfzqs19bKyKZ4suCwww6Yzn6cdad9rt+f9Ih+Ubj844Hr9KLBcn87/ZP50ed/sn86rveWyK7NcRAIMt844oF5bYBM8QzjhnAPPIH1osFyx53+yfzo87/ZP51XS8t5I1kSeMozFA24YLZxj65oN5bDObmEbc5/eDiiwXLHnf7J/Ojzv9k/nUIuIC20TRbs4xuGc9cVJRYAZy+OMAUUUUAFFFFABWa2hwNgGWXYJDJtXaASTnnA5+taVZD6bqIDmO9YM2fvSMRznt2/h+mKaEW4NMjhkSUyO7pjBYAdAQOg9GNVzoEBRUM8+FI7gZA6A4H+c1GthqgcE3QKgKMGVuSCOvH16YzTnsdSk3f6UEIQqm2RuT6nj0z9KYFmbS4poooi7qsUZjG3AJUjHPFRjQ4DJLI8s0jSAqSxHAII449zT7G3vLeQ+dIJUKqCWkJIIHbjH9avUrgUm0tGgmh8+YCZgxK4GPoMd+9C6WiW32ZJpFTeH6Kc4xwcjpxV2ii4GamhW0e7a8mTnB4yMkH07EVOdPU2r25lcqxySVU85yeMY681boouBnSaLFIoQ3FxsD79uRyevJxk8+tJFoNvC26OSUEMrA5GRj0OOM1pUUXCxQk0eCa6e5kklYt/CSMDgjj86QaNbi0S2LOVRi2eMkkY549K0KKLgZsuhW8pbMkqqzF9oxwx79M/hUY8PwkOryvt3BowuBtOFGenX5fpWtRRdhYzjoduFUI8kZXdgrjuMHqPSmpoFqjMcyHdnqQcZBB7e5rToouFijLpMU1uluZpgiSF8AgZyc4PHSkGkRqBiaXcoUI2FyoUkjtz171foouBQi0eKCRHSWUBGDBRjHAx6d+/rV+iigAooopDCiiigApM56An6CipYf8AVJ9BQBFz/cb8qOf7jflUqSJICUdXAJBKnPI4IpWdUXc7BR6k4FFwsQ8/3G/Kjn+435VPRRcLEHP9xvyo5/uN+VT0iOsi7kYMvqDkUXCxDz/cb8qOf7jflU9FFwsQc/3G/Kjn+435VPRRcLEHP9xvyo5/uN+VT0UXCxBz/cb8qOf7jflU9FFwsQc/3G/Kjn+435VPRRcLEHP9xvyo5/uN+VT0UXCxBz/cb8qOf7jflU9FFwsQZ5xgg+hpadN1Q++P0ptABRRRQAh6US+f9hf7L5f2jyj5XmEhd2OM47ZoPSnq6x24dyFVUySegGKGCPPdJ+H/AIn0VEtrXxFGts8olnaNWjZiyqZSFGQWLxqc55EsnTjMnhvRvE9/oOq22oTXEUsk1sIGvJnkzsCGVwGGVDMGwMYGeOMGu6ttQtLyISwXEUiNnBDenWlmv7aDZvmX5yFUL8xJIJHA9gafMwsedXXhPxvB9js4dbubjzo282c3sqiGYQkbycZK79pCdDg5xk1fPg/xTcajay32rR3FvZXiTxqLqVDKollYlgBgEJIiheQdmOBXdCaI8CROu3qOvp9afRzO9wtpY4TVfB3iN9W1O60vVfs8N7P5yj7ZMhjbyURWwAQQjIx2fdfdg42iqNp4D8Y2NvFaweIo4oUvZJz5Mrxny2YsFA2kfKSTjo285+6K9Joo5mFjhLHwl4ss57Bn197hIpoJZ1lu5SHwuJeMZIPBVchQeSD0ru6KKTdx2CiiikAUUUUAFFFFABRRRQAUVR1HXNO0m4sba+u0gmv5vItkYEmWTGcDHsPpVO/8Z6Bpk1/Bd6lFHLp0cclym1maMSHCDAByWPAUZJyOORQBtUVk2nivR76a8ihunDWMay3LSQyRpEpUNyzKBnaQSM5HcCqen/EPwtqlxYW1nrEMs2oFxbpsdSxXOQcgbT8pwGwTg4zTswub0/VPr/Sm06fqn1/pTaBBRRRQAh6Urwi4szCSQJI9hI7ZGKQ9KZdtcppczWSq90IGMKt0L7flB9s4oYIwj4HRkgV71nWIONjR/KSylf72cc55J5HGKX/hB4GaVnvZnaQglyPm+6VPfGOc8AYryx9a+K+9sx60DnkLZDA+ny03+2vit/c1z/wCH/xFbeyfdGfOux6x/wAITZrc286TOPJcOy4wHO4tk7SPmzjnnpXR14J/bXxW/ua5/wCAQ/8AiKP7a+K39zXP/AIf/EUexfdB7Rdj3uivBP7a+K39zXP/AACH/wARR/bXxW/ua5/4BD/4il7F90P2i7HvdFeCf218Vv7muf8AgEP/AIij+2vit/c1z/wCH/xFHsX3Qe0XY97orwT+2vit/c1z/wAAh/8AEUf218Vv7muf+AQ/+Io9i+6D2i7HvdFeCf218Vv7muf+AQ/+Io/tr4rf3Nc/8Ah/8RR7F90HtF2Pe6K8E/tr4rf3Nc/8Ah/8RR/bXxW/ua5/4BD/AOIo9i+6D2i7HvdFeCf218Vv7muf+AQ/+Io/tr4rf3Nc/wDAIf8AxFHsX3Qe0XY9o13RF1pbEmZomsrtLxMDIZkBwp9ua5/xH8OU8W28z6pfmO8uLS1hkaCIeWskMjSb1Vs5BLkYJ6e9eb/218Vv7muf+AQ/+Io/tr4rf3Nc/wDAIf8AxFNUWuqD2i7HoNn8KoLJ9QCazeGLULSOxnUouZIlTYxc/wAUhAHznkDiotH+EVrperWepya1fXU0couLoPHGq3cqF/LY4Hy7d54XrgZrg/7a+K39zXP/AACH/wARW54L1X4kz+JLOPUodQaxZsT/AGq2EaBMcnO0c+lDhJa3Fzp6WPW5+qfX+lNp0/VPr/Sm1iaBRRRQAh6VIjrHAruwVVXJJOABioz0pzQpcWhhlG6OSPYw9QRg0MEVYtd02UZ+1xx8gATZiLZ6YDYyD2I60Ra/pcyeYt/beWSVDtIoBYEggZPXKms+58JrczQPJf3Em1WjkZwm5o9pUIPlwB8xycZ5608+ELAuzM87ZBABK4ALFsdPVjRoGpojV9PLqhvLcF8GPMq/vBjPy888UDVrF5oIEuoZJLjJjVHDbgATnjtweazX8IWbh0+0XIikDh4srg7l2k/dyCASAQe5qWw8MWun3MU8U858ti5Q7druVKljxnOGPQ4o0DU2KKKKQwooooAKKKKACiiigAooooAKKKKACsHUfGuk6Zc6layi+ln0yCO4uI4LSSQ7HJAK4HzdDnGcY5rermvE/gOx8UNePPfahaPeQQ20rWzoMxxyM4XDKwIJYhgQQRxihbgXtI8WaTrt5Pa2E8kjwW8N0zNEyKY5VLIwZgA2QD06VnWPxL8M6le2NpaX0kr30kkcLrC/l7ld05bGF3NG4XP3tpxmrE/guyuZLh5bu9Ju7SGyuQrKomhj3/KcKNu7zGyVx2xisnSPhD4d0LULO8sZdTVbWVphBJcmSORt7sm7cCxCGR9uCOvOTzVLluJ3sdlP1T6/0ptOn6p9f6U2kAUUUUAIelRX/wBr/se4+wbftn2dvI3dPM2nbn8cVNQkpjUKVJxwCKBNXVj50kk+K+9t3/CVbsnO1ZMZ9scflVvRZPir/a1p/wAjER5q7vtIfysZ53buMYr6B+0D+4/6f40faB/cf9P8aDwY5FaSftpfeRnzsnG/FJ++/wBupftA/uP+n+NH2gf3H/T/ABp3PfIv33+3R++/26l+0D+4/wCn+NH2gf3H/T/Gi4WIv33+3R++/wBupftA/uP+n+NH2gf3H/T/ABouFiL99/t0fvv9upftA/uP+n+NH2gf3H/T/Gi4WIv33+3R++/26l+0D+4/6f40faB/cf8AT/Gi4WIv33+3R++/26l+0D+4/wCn+NH2gf3H/T/Gi4WIv33+3R++/wBupftA/uP+n+NH2gf3H/T/ABouFiL99/t0fvv9upftA/uP+n+NH2gf3H/T/Gi4WIv33+3To/N3jO7HfNP+0D+4/wCn+NH2gf3H/T/Gi4Cz9U+v9KbSM5kYHBAHrS0gCiiigAoVXcZUDHv3pD0qWL/VJ/uigBnlyf7FHlyf7FUdM8TaRq8Ek9pfRMkcjxMXOw5VgCcNjIyy4PQ7hjqKdc+ItJtrCe/a/ge2t2VJZInEgQlgoB25xyRRqBc8uT/Yo8uT/YrJvvGmhacR596CrJvV40LqwwTkFQQeAasSeJtGivYLN9RtvOnMioBICNyFQyk9A2XXg880agXvLk/2KPLk/wBiq2na5p2qJE1rdxu0qsyRk7XKqxUnaecZBGcVIuracxkC39ofKZlfEy/IVGSDzwQOT6UBYl8uT/Yo8uT/AGKp23iTRbxikGq2UjCVoNomXPmKcMuM8kGnvr2lJd2to2o2v2i7JEEYkBMuF3cf8BwfpRqBZ8uT/Yo8uT/Yqlb+JNGulLQanaSfvZIQFlGTJGcOoHUkY5Ap1n4h0m+tba5h1C28u5jEkQeQKzKVD/dPIIUgkdgaNQLflyf7FHlyf7FRQ6tp1y0SQX9pK0u4RhJlYvt+9jB5x39KtUAReXJ/sUeXJ/sVLRRcLEXlyf7FHlyf7FS0UXCxF5cn+xR5cn+xUtFFwsReXJ/sUeXJ/sVLRRcLEBypwwHPQilp03VPr/Sm0AFFFFACHpRLCbmxeASvCZIigkjxuTIxkZ7ig9Kc0qwWhmYErHHuIHXAGaGNHIRfCfQLd4fJe+WKJo28lpy6vtQLglsnB2REgEcxLjHOYdC+G7W2happep3gK37QKptwpMccKoqDJQBj8nOV/PrW/B4w0yS1iuJneAS79oZd2doyeVyOnvRc+LtNhkMSSiSRWAdSCNg2lsnjtjBx0zVXkToYv/CqNHPmM15fs8u4yMCg3MxcscBcDmRuBwOKhb4RaXJcTTy6pqk0lwXEzSNGxdWCBlyU44jUZGCOcGukHivR/MSM3RV3fy1Dxsu45xkZHTPGela9K73HZHK6P8OdK0XW49XgmupJo1ICysCoJ3fMOODhyOKoS/CTSZIGiXUdRiJiNurp5eVgKSIY/uYPErfMct05ruaKV2Oxw0/wutZ9b+1PezfYG3u0GE3F2nWbAbbkJuXPB3ds4q9o3w7sdEurS6h1C+lltHVkMnl/cWEQhDhRxsA565HWuroo5nawrHIP8M9MkvXuTeXm2Sdp3i/d4OZjMFB25AEhJ4IJBwSQBVG3+DWg28NvAt1qDRW8LQojup+U85+7yQxLZPrjoAB3tFF2M5fTPh7pmk6zDqtpPcxyREny12BWBjWPacLkrhQcZ+9zXUUUUNt7iSCiiikMKKKKACiisjxb4gPhbw9eaz9l+1LaJ5jReZsyuecHB5oA16K4nRvinY6zrmp6TFYXCSWNmbxSXVmlVVQsNoJK/wCsXaTw3JHSm6H8T49YuPD0R05Y11sTKrR3SyGB4wxKsMDnC89wTjHeq5WK6O0n6p9f6U2nT9U+v9KbSAKKKKAEPSniNZbcRuNysm0j1BFMPSq2sO0fh6+dGZXW0kKspwQdh5FAEI8P6Mjq4ixIgID+e+7kEcndknBIBPTtSroOiohjW3iCHB2eYduQu3OM4zg9e9fK+9m+ZmJJ5JJ60uT6mun6v5mPtfI+q/7I0oSxSiKNZIfuMshBHJOODyMnp0q/50f/AD0T8xXyLk+poyfU0fV/MPbeR9dedH/z0T8xR50f/PRPzFfIuT6mjJ9TR9X8w9t5H1150f8Az0T8xR50f/PRPzFfIuT6mjJ9TR9X8w9t5H1150f/AD0T8xR50f8Az0T8xXyLk+poyfU0fV/MPbeR9dedH/z0T8xR50f/AD0T8xXyLk+poyfU0fV/MPbeR9dedH/z0T8xR50f/PRPzFfIuT6mjJ9TR9X8w9t5H1150f8Az0T8xR50f/PRPzFfIuT6mjJ9TR9X8w9t5H1150f/AD0T8xVHWdL03X7CTT9RAmtpMbkWZkzj3Ug49s818p5PqaMn1NL6v5h7byPp2Pwd4ahuZbmKyiimlWNGeOZlIVBtVVw3yqB/CMD2pNP8EeGrC5sri0sEEtjvMBMzvsZs7nwWILnc3znLc9a+Y8n1NdL8NppYvHOj7JHTdPtbaxGQQeD7USotK9xqrd2sfSc/VPr/AEptOn6p9f6U2uc1CiiigD//2Q==
    ✓ • 20.88s

## Activity

    $ Select-String -Path views/analytics.py,views/theme.css -Pattern 'row =|Good answers|MetricValue|MetricLabel.*min-height'
    
    views\analytics.py:32:        row = {"Version": version.title()}
    views\analytics.py:38:        row["Good answers / 15"] = good
    views\analytics.py:109:        baseline, optimized = (row["Good answers / 15"] for row in rows)
    views\analytics.py:110:        st.markdown(f"**Good answers** · Baseline **{baseline}/15** · "
    views\theme.css:14:[data-testid="stAppViewContainer"],.stApp
    :is(h1,h2,h3,p,label,input,textarea,button,table,[data-testid="stText"],[data-testid="stMetricValue"]) {
    views\theme.css:91:[data-testid="stMetricValue"] p {font-size:28px;line-height:1.25;font-weight:650}
    views\theme.css:100:[data-testid="stMetricValue"] {font-size:28px;font-weight:650;letter-spacing:-.035em}
    views\theme.css:101:.st-key-reductions [data-testid="stMetricValue"] {color:var(--forest)}
    views\theme.css:195:  [data-testid="stMetricValue"] {font-size:1.4rem}
    
    
    ✓ • 470ms

## Activity

    file changes: Completed · 2 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\analytics.py
    @@ -31,3 +31,3 @@
                 raise ValueError
    -        row = {"Version": version.title()}
    +        row = {"Version": version.title(), "Good answers / 15": good}
             for label, key in MEASURES.items():
    @@ -37,3 +37,2 @@
                 row[label] = value
    -        row["Good answers / 15"] = good
             rows.append(row)
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\views\theme.css
    @@ -90,3 +90,5 @@
     [data-testid="stMetric"] > div {padding:10px 12px}
    -[data-testid="stMetricValue"] p {font-size:28px;line-height:1.25;font-weight:650}
    +.stApp [data-testid="stMetricValue"] p {font-size:28px;line-height:1.25;font-weight:650}
    +.stApp [data-testid="stMetricValue"] {padding-bottom:0}
    +.stApp [data-testid="stMetricLabel"] [role="img"] {margin:0;flex-shrink:0}
     [data-testid="stMetricLabel"] p {display:flex;align-items:center;gap:4px}
    @@ -122,3 +124,3 @@
     }
    -[data-testid="stChatMessage"] [data-testid="stText"] {font-size:15px;line-height:1.55}
    +.stApp [data-testid="stChatMessage"] [data-testid="stText"] {font-size:15px;line-height:1.55}
     [data-testid="stChatMessage"] details {border:0}
    @@ -170,2 +172,3 @@
       .st-key-overview {grid-template-columns:repeat(6,minmax(0,1fr))}
    +  .st-key-overview [data-testid="stMetric"] > div {padding-inline:8px}
     }
    @@ -194,3 +197,3 @@
       [data-testid="stMetric"] > div {padding:8px}
    -  [data-testid="stMetricValue"] {font-size:1.4rem}
    +  .stApp [data-testid="stMetricLabel"] p {min-height:40px}
       [data-testid="stMetricLabel"] [role="img"] {display:block!important;width:fit-content}

## Assistant

I’ve inspected all three sections at the five requested widths. The desktop sidebar measures 256px. On mobile, the comparison table needs horizontal scrolling, so I moved the good-answer counts next to the version names to keep the quality trade-off visible immediately.

## Activity

    $ @'
        import sys,subprocess,tempfile,json,time,urllib.request,base64,io
        from websockets.sync.client import connect
        from PIL import Image
        def launch(*args):
         return subprocess.Popen(args,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        def get(url):
         for i in range(40):
          try:return urllib.request.urlopen(url,timeout=1).read()
          except OSError:time.sleep(.2)
         raise RuntimeError(url)
        def send(method,**args):
         ws.send(json.dumps(dict(id=1,method=method,params=args)))
         while True:
          d=json.loads(ws.recv(timeout=10))
          if d.get('id'):return d['result']
        def js(expr):
         return send('Runtime.evaluate',expression=expr,returnByValue=True)['result'].get('value')
        def width(w):
         send('Emulation.setDeviceMetricsOverride',width=w,height=940,deviceScaleFactor=1,mobile=False)
         time.sleep(.36)
         print(w,js('''[...document.querySelectorAll('[data-testid="stMain"] *')].filter(e=>e.clientWidth>10 && e.scrollWidth>e.clientWidth+3 && !e.closest('table')).map(e=>[e.dataset.testid||e.tagName,e.clientWidth,e.scrollWidth]).slice(0,10)'''))
        def shot():
         im=Image.open(io.BytesIO(base64.b64decode(send('Page.captureScreenshot')['data'])))
         im.thumbnail((665,490));out=io.BytesIO();im.convert('RGB').save(out,'JPEG',quality=82)
         print('IMG'+base64.b64encode(out.getvalue()).decode())
        def nav(i):
         js('document.querySelectorAll("[data-testid=stSidebar] input")['+str(i)+'].click()')
         time.sleep(1)
        url='http://127.0.0.1:18543'
        srv=launch(sys.executable,'-m','streamlit','run','app.py','--server.headless=true','--server.port=18543')
        try:
         print(get(url+'/_stcore/health'))
         with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
          chrome=launch(r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-background-networking','--disable-sync','--disable-extensions','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--remote-debugging-port=19243','about:blank')
          try:
           addr=json.loads(get('http://127.0.0.1:19243/json'))[0]['webSocketDebuggerUrl']
           with connect(addr,proxy=None,max_size=10000000) as ws:
            width(1440)
            send('Page.navigate',url=url)
            for i in range(60):
             if js('!!document.querySelector(".st-key-welcome")'):break
             time.sleep(.25)
            time.sleep(.6)
            nav(1);time.sleep(1)
            for w in (1920,1440,1280,768,375):
             width(w)
             print(js("""[getComputedStyle(document.querySelector('[data-testid=stMetricValue] p')).fontSize,[...document.querySelectorAll('[data-testid=stMetric]')].map(e=>e.clientHeight)]"""))
             if w in (1440,375):shot()
            width(1440)
            js('document.querySelector("[data-testid=stSidebarCollapseButton] button").click()');time.sleep(.6);shot()
            print(js("""[...document.querySelectorAll('button')].filter(e=>e.getBoundingClientRect().top<60).map(e=>e.outerHTML.slice(0,130))"""))
            nav(2);time.sleep(.7);width(375);shot()
            ws.send(json.dumps(dict(id=3,method='Browser.close')))
            chrome.wait(timeout=6)
          finally:
           if chrome.poll() is None:chrome.terminate()
        finally:
         srv.terminate();srv.wait()
        '@ | .venv\Scripts\python.exe -
    b'ok'
    1440 []
    1920 []
    ['28px', [88, 88, 88, 88, 88, 88]]
    1440 []
    ['28px', [88, 88, 88, 88, 88, 88]]
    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
    ... command output truncated for persistence ...
    GPfoWAOOmQDjNPQNSfVPENlpQtzKxkWa6W0ZoyCIXKk5fngADn6iqUHjfSp7FrsGZSJTEIWX52O5gD6YIRiOegrXvdNs9Ri8m7to5o8k7XGRypU/oxH41VbwxozzecdPh35Jzz1yTnH/Aj+dYtTvobRdO2qdytD4z0eX700kQIyPMjYEjOCSMcDOOTgc06DxhpE9jNdJOxNvbC6lhVSzom0N0HUjIyB0zTn8JaO9zHcfZFBTd8gJ2sSQeR3wRwOnPSrEPh/S7eOeOKyiRLiPypVHR1xtwR9OKS9p1sN+y6XKc3jHSoImkeRwElEcnyH93l9gLHoOQeDz7UsnjPQ4pjCbwsV37ysbER7Rzu446EfUEVO3hfRmDK2nxMr/eByQ/zbskZ5OSTk0o8MaQFKiyQAsW4ZgckEHv3yc+tH7zyD915mjHIs0ayIcq4DA4xwadTIIY7aGOCFFjijUIir0UAYAFPrUxCiiigAooooAKKKKACo5+if739DUlRz9E/wB7+hoASH77/Qf1qRPun6n+dRw/ff6D+tSJ90/U/wA6bEYzeKrSFZJbiKaG3ErxJLjdv8ssJGwMlVXack9qbL4y0lAm2Z33BHJ8tgqI2z5icccSJ+f1q9JoOlTSPLJp9q7u4lZjGDlx0P1oh0LS7cMItOtEDHc2Il5OQf5qv5D0o0GQ6N4l07XiRp8kkoEYkLeWQoBYgcnjJ2nj2q3FqlhPcm2ivbaSdcgxLKpYY68ZzS2mn2lgu21tooBtC/IoHAJIH0GT+dWKHYCM3EQWVi21YfvkjAHGf5GuWh+JWkzrbGOG5Y3IygXaecsoBwe7Lj6sK6uWJJ4nilRXjcFWVhkMD1Bqq+jabJP572Fq0uVbeYl3ZUhgc47FQR7gUK3UGVfD/iKDxBayzxwy24iYArLjOCoYN9MH9DV201Oxv2ZbS8t7hlGWEUgYge+KWx02z02No7K1ht0Y7isahQT+FWKACiiikAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAETf8e/4CkpW/49/wFJTEFFFFABQP9Yn1/oaKB/rE+v8AQ0ATUBgTgEEikYEqQOCRxUSKdy4UrjrxSGc/rvivUdJ1K7tLfR47xILRLpWW4YOwL7CNgjPTknBJwOmeKzF+JUl3FLJp+mW9yPk8gm7K+eWkEeANhKkuw25HI5OMYrb1DWfDkmpXemakLXzIoEa4a6jURBGb5VLNwcnoPWnf2h4WgVrqKbSWZyHLQmNmkMY4IxySo/KqVuqExnirxfb+FtMe+kt5LkR3EdvIicFSwznJGCBkZPQc5IwaqH4kaLFdPYzNIbyPYrRwDzVeRs4RGH3iSrAdD8p4Fa8mraXdaG2sS7ZbCKNrnc8ROAmckKRnIwfesiDVPB1vZTXS29lYGBizxPaiGdWjTdkIQGJCtkEA8Nx1oQMsaf4+0PVNRs7C1mkeW8DeSSuAxVSxHqOjDpjKsOop/hTxhZ+LDqAtVVfsc5jGH3eZGfuydOA2G49qj0w+EdPtYJYH0yEW2+FJp2USKQx3As3zZJck887896vxap4ftWPlXulxNHGYjtljUqkecr14C88duaHYDUoqlZa1Y6jph1O1nEtoPM/eKDghGKsR6jKn61Xs/FOj30kUcN6mZrZbtN4KjyznByeh4PHUYqHJJ2Zai2rpGrRWXH4n0eWQxrfwh1JDBjjbguMnPQZRufb3qeDW9NuJWiivYGYMqD5xhyRkBT/Fwe1JST6g4SW6LtFUE1/S3lliF9BuiYo5LgBWBxtJPfPamf8ACSaQLIXrajbpCY/Ny7gELjJ469COKOaPcOSXY0qKit7q3u1ZreeKYKdrGNw2D6HHepaokKKKKACiiigAooooAKKKKACo5+if739DUlRz9E/3v6GgBIfvv9B/WnkBTkNtz2pkP33+g/rTH5c/WhkSlZEuf+mgoz/00FZWna3purvMlheRXDQHbKEz8h56/kaItc0ufVZdJiv7eTUIV3yWyuC6DjqO3UfmKNSPaM1c/wDTQUZ/6aCoMH0owfQ0rh7Rk+f+mgoz/wBNBVV5Y0kSN5EV5M7FJAL4GTgd8VHe3tvp0Anu5RFEXSPcQfvOwVRx6sQPxp3D2jL2f+mgoz/00FQYPpUF7fW+nQCe7lEURkSIMQfvOwVRx6swH40XD2jL2f8ApoKM/wDTQVBjFFK4e0ZPn/poKM/9NBUFFFw9oyfP/TQUZ/6aCoKKLh7Rk+f+mgoz/wBNBUFFFw9oyfP/AE0FGf8ApoKgoouHtGT5/wCmgoz/ANNBUFFFw9oyfP8A00FGf+mgqCii4e0ZPn/poKM/9NBUFFFw9oyfP/TQUZ/6aCoKKLh7Rk+f+mgoz/00FQUUXD2jJ8/9NBRn/poKgoouHtGT5/6aCjP/AE0FQUUXD2jJ8/8ATQUZ/wCmgqCii4e0ZPn/AKaCjP8A00FQUUXD2jJ8/wDTQUZ/6aCoKKLh7Rk+f+mgoz/00FQUUXD2jJ8/9NBRn/poKgoouHtGT5/6aCjP/TQVBRRcPaMnz/00FGf+mgqCii4e0ZPn/poKM/8ATQVBRRcPaMnz/wBNBR97jzM/SoKKLh7QnmGIiB7UynSHMGfYU2qRqFFFFABQP9Yn1/oaKB/rE+v9DQBNRRRSGYV94M0vUdVk1OfzjLL5JdAw2MYm3IemeD74NZ0nwt8OSPESl2FiVVWMTsEGIhEDj12DGe9XtZ8a2Gg3dxbXltej7PCk7SrGPLKs4QYYkfxHHP8AKq158SdBsBIbhrpRGwXPkkhzzu2nodpBBx34GciqV+gnbqag8MaYukPpQhPkNbyWu7P7wRv94ButZN18MvD99IJruO5uLgqyyTyS7nl3ADLH1AUYxjGK3NX1q30a0FzKk026VIVjgXc7O5AUYyPUdarWnjDQbxEZNUtY3dS3lSuEkTGchlPIIwcg9MUk3uBl3Pww8NXe4y20pZuc+YTg72YkA8ZO4g8cgAdhTp/hl4buHjdraRWjV1Uq/wB3dI8gI9CGkcgj1xyK2W8QaeNXttK80tc3MBuI8LlCo6fN0yQGIHcK3pWjRdoLIzLHw7p9hp4so42dAsy+ZI26TErFn+b3Jz+A9Kov4E0VlIWOeMnd8ySkH5hgj8Rkfia6GiolBS1aLjOUdmc5e+BdNubdoonnhYjht24A5c5x6/vH/P2qWLwTo8VzFdCKVpo5TNud87mJBJIPHJUH6it6il7ON72K9rPa5jv4U09r43wNwlx5hlVlk+4TnOB6HJ/OqifD/Qo0VFhl2LG0QBkJwrA5xnocsxyO5NdHRR7OPYPaz7lPTNJt9KWcQGQ+fIZXLtn5j1wOg/x5q5RRVJW0RDberCiiimIKKKKACiiigAooooAKjn6J/vf0NSVHP0T/AHv6GgBIfvv9B/Wo3++frUkP33+g/rUcn3m+tDMqmxytp4HTTNWtp9NvZbKySVri4iiAEl3Ic4WR+8Y3E7fWs7V/Buv3GsX13pV3Z6fbTyR3DQrPKRdzJJEwZ124iO2MoWQncCMjiu++zt/fH5UfZz/fH5U02ieSR4/eeE/FcOs2sBubieeWXzjeW7z+XYp5kzsq5wjj5k4PzZUDGMERaN4G8S6vEzPNdabaxzx/6O93PEZsQqplUuC4IcMcEDJY88ZPsv2c/wB8flR9nP8AfH5U1JpA4SZ5XdfC/XbmY3C6nbR3Mc929vO08rzQrNFt378DcwbBAwMDjccU9PhnrQayD3sEkUMkEvlz3s0v2ZkuBK/l/KobeoA+YDbtGM16j9nP98flR9nP98flQpMHCTPPfFHw+1TWtQvb221R4/tF2knk/a5YgYBAE2ZAYKRJ8/CnOByO2ZaeAddv7q5murkwwR30jETTzPJdxrdRyLlT8oAWNtpHJL9uc+q/Zz/fH5UfZz/fH5Uk2g5JHI/D7S9RsdLmn1SS6aWaTy4EuSfMS2j+SLcCThyo3N3y3PSuqqT7Of74/KmvGYwDkEdOlJ66icHuNorgvip8S5Ph/BZR2llHdXl5uZfNJCIq4yTjknJHFecf8NHeIv8AoEaR+Un/AMVQkzz62YUKM+Sb1PoSivnv/ho7xF/0CNI/KT/4qj/ho7xF/wBAjSPyk/8AiqOVmX9rYbv+B9CUV89/8NHeIv8AoEaR+Un/AMVR/wANHeIv+gRpH5Sf/FUcrD+1sN3/AAPoSivnv/ho7xF/0CNI/KT/AOKo/wCGjvEX/QI0j8pP/iqOVh/a2G7/AIH0JRXifhL4/wCoar4gstO1XSrOO3u5VgElsWDIzHAOCTkZIr2yk1Y68PiaddOVN7BRRRQbhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUATSf6j8BTadJ/qPwFNqkdIUUUUDCgf6xPr/Q0UD/WJ9f6GgCVshTjrjioUPzjaSSevNT0UhmRe2Wj6lqVxbyXSrqElqIpI4rnbMId2R8oOQMk81nTfDzwtFbsHtWggVcD/AEl1WJdpUhfm+UMGOfXPNM1bwK2qa3d6h/aTww3YtxJCiuCRE2cZDgYYcH5c++OKzG+GF5mFE8UXiQxLgqYyzMxiCMSxfOCw349apeomdRqOm6PqmmO8siR2u5Lk3ME3l4MeMP5ikdNo5z0FY0PgnwRdWdxe28NpLaTKPNnjuSyHYVJYuD1+QbjnnHPU1oJ4TVPDMmhi9l2vZy2nmbflG/PzbM8kZ9awr/4XzalJJNNr80b3Ak8+OCHZCzNGqBgm7j5VAOSd3PShb7gdIfDWh32qR64LeOW+R1Md0rksmwMm0EHhfmYFemSc1sVwl38Mbi4R0TxNqESMxkCLnbuZyWz82cFdgAyMFM9yKdcfDOeWVZI/EmoR4WUEEsdzPI7ZPzgkYcKR3CLjGKNO4HbxTRzpvikSRcldyEEZBwR+BBH4U6szw1og8O6PDpomE3lvK+8JtHzyM+AMnAG7HU9K06ljCiiigAooooAKKKKACiiigAooooAKKKKACiiigAqOfon+9/Q1JUc/RP8Ae/oaAEh++/0H9ajk++fr/WpIfvv9B/Wo5PvN9aHuZz2RBr8t7BpM0lgHM4K8xoHdU3DeyqfvMF3EDuQOD0qp4VOovBeSX19c3cTXB+ytcWvkSLFtGARgFuc8lR9MYJ1hcDurfpS/aF/ut+lO5XMu5xVp4u1+0ZYr3SJ7hpnZlLKIgiY45AIOecD73ynParMHjLVru4hij0RoUJgMksxbG12UMVAGeNxwenynPFdZ9oX+636UfaF/ut+lF0HMu5z58SalDqz2UumK8ZuzEjpvBMfyYP3SCfmLHkDCnvTLjxjc295c250e4k8uYxRGIM3m4ZBwduM4Zm6/w/jXR/aF/ut+lIZ1IIKMQexxRdBzLucaPiLOVBXSfNbzPKCxu+ZW2g7Uyg+YZ5Bx7ZqT/hM9XnjjMejCEkI7lmZ8KWKnG1cA/dxn19jXSxWenwGJorCCMw58opEo8vPXb6Z9qtfaF/ut+lF0HMu5y48X6qySeXoMjumSVdnUgBXYhvk+8dgwBkfOMkV08p3RK2CMkHB7Uv2hf7rfpTJJfMAABHOeaG0JyVtzwb9pT/kIaB/1xn/9CSvO/DmgWep6ZqE11cxRzFPLtQZo12SBlJL7mBC7c84PG7uBn3D4y/DrU/G8Wn3WkNC1zZ70aGV9gdWwcgnjII7+teWf8KJ8c/8AQOtP/AuP/GmnofJY7DVXiZTUHJP/ACOT0Kyt7ue7WeNZ2igLxRmbyxI+9RjPHYsfwrZPhLR5p2MfiGGGAsSjuFYbQWyAQwJZVX0GSVx1rT/4UV45P/MPtf8AwLj/AMaP+FE+Of8AoHWn/gXH/jTuckcNVSs6TfyZmw+EdHWSWObX4GdI3ycqsYb5lBDbiThlz05BHrTU8F2cizN/bcMfl7cI+zeTkArgPjdzkc4OevXGp/wonxz/ANA60/8AAuP/ABo/4UT44/6B1p/4Fx/40XK+r1P+fL/Eybfw3pM2s3kDX2y1t1XaDIm5iYSxJbdjAYYOM8sBU1v4U0SDzLi71cTW6PLEFUorOV3AMPmPGVzj3HrWh/wonxz/ANA60/8AAuP/ABo/4UT45/6B1p/4Fx/40XQLD1f+fL/E5/QreK08fadbwOzxRarEiMxBLKJQAeOOnpX16epr588G/A/xRa+JdPvNVS2tLS0nS4ZlmV2baQQoA9SO9fQdQz2Mpozpxk5xtdhRRRSPWCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAmk/1H4Cm06T/AFH4Cm1SOkKKKKBhQP8AWJ9f6Gigf6xPr/Q0ATUUjHapPXAzUauwYZOcnGKQzNv/ABZo2l3ktnd3ZinijWV08lzhWIUHIXBySAMd+KP+Et0L7Str/aUHntKIPL53ByFIUjHyn50HOOWA6nFJrHhi11mW5lmkZWuLZbVgUR1Ch9+drAgnPrWcvw801L2G6F3fFoxErhnVvNWMRbQxIz96BGJBBJz2NUrdRO5vX2r2GmzWsN5dRQSXbmOBXOPMYKWIHvhSfwqOy17S9Rk8u1vYpH2JJgHGVbO08+uD+VU9c8Iadr8Ucdy1wixtLIpSTlXdSNwJyQQTkY6ECsOT4TaU6BBqOpIuYiwVk+by87f4fU54pK3UH5HXLqdm+ovpq3EZvEiE7Q5+YISQG+mQas1iQ+ErSHxE/iBbm8N67NvBl/dlCirs2dABsU5HOR1rbpDCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKjn6J/vf0NSVHP0T/e/oaAEh++/wBB/Wqep3i6dZXd66s628TzMq9SFBOB+VXIfvv9B/WobmGO4SWGVFkjkBR0YZDA8EGiRnPochp3xS8P3drHLdzNZzOrOISplJUEjIKjnJVsd8qeOKvWfjvRby9ktFllRg6xRl42BkckKVAxkMGYAg89T0Bqxf8AgvQ9QjuEl0uJGuF2SSRJtdhxxkfT+dSL4U0mO7s7mGxWE2bmWJI02rv2FAx4ySFZgOf4jTfKZWZU/wCE60j+2TpYNwX+6sohco7hnVlXjnHlvlugwearW/xG0i81OCytIry4jmZIxcJC2xZGeRQpyMjBifJ7cda2P+EY0b7TLc/2Ra+dMWMj+TyxIYHP13tn/ePrSW/hfRbRFjt9ItolRldQsWMMrFlP1BZj+J9aFYGuxW13xbY6D9jeZXmhubl7Z5YiCtuVVizP7Arg+mcngGqsHxC0WeOzK/amlu2iRY0gZsM5UEbsbTtLqGwTjIrfutPtr4KLq0ScLuCiSPdjcpVuvqpIPsapR+FNDh/1ejWif6sfLDjGzBTHpjav/fI9KSt1CzKt5468PafevZXWoCK4SYQFGjf7+AfTp8w56cil0rxnpOt38VnYNcyvLC0wc27oqqoQ8lgMZEqEeoNXJfDekz3bXkulwPcs4kMxi+csBgc9e546U+20HTbOeOe202GGWNSiOkWCq7VXH02og/4CPSjQLMvUUYb+635GjDf3W/I0hWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaMN/db8jQFmFFGG/ut+Row391vyNAWYUUYb+635GjDf3W/I0BZhRRhv7rfkaCCOoxQFmTSf6j8BTadJ/qPwFNqkdAUUUUDCgf6xPr/AENFFAE1QxAea/HTp7UUUIDktNld/iprKM7Mkdjb7FJyFznOPTNdH4gYrot4ykgiM4IooofQDmba7uB8Jbm68+X7QunXDCXed4ID4OeuazfClxMbHUUMshVGsAo3HC5cZx6Zooql1E+h6RWF4klkj1Hw4qSMok1La4U43D7PMcH1GQD+FFFStyjn/iHcz2+t6T5M0sfyE/IxHPnRDPHsSPxrp5JH/wCErgj3tsNhKxXPGfMj5xRRUROmXwR9Ga1ZHh2R5P7T3uzbb+VRk5wOOKKKfUxXws4zwPfXc954WWW6nkElhfs4eQncROgBPrgcVs2t1O2uXEZmlMYvWwpY4H7yPt+Joornp7L+ux01Pif9dWbsEjnxRexlm2Cyt2C54BLzZOPwH5VBbTSP4juUaRyiuwVSeAPKhPH4k/nRRW3RHP1+QaNNI3h24kMjlxJd4YnkYlkxz7YrS0t2k0y0d2LM0KEsTkk7RzRRRDZegp7v1LNFFFWQFFFFABRRRQAVHP0T/e/oaKKAEh++/wBB/WmN/rD9aKKGZz6Fiiiig0CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKgm+/8AhRRQRU2Hyf6j8BTaKKaGFFFFAz//2Q==
    ['<button kind="headerNoPadding" data-testid="stExpandSidebarButton" aria-label="Expand sidebar" aria-expanded="false" aria-controls', '<button kind="primaryFormSubmit" data-testid="stBaseButton-primaryFormSubmit" class="st-emotion-cache-141gvny egyamje6"><div class']
    375 [['DIV', 331, 404]]
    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
    ✓ • 20.67s

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests -v; git diff --check; git diff HEAD; git status --short -uall
    test_chat (test_app.WebTests.test_chat) ... 2026-12-15 17:44:08.404 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_drafts (test_app.WebTests.test_drafts) ... 2026-12-15 17:44:09.667 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_errors_and_starter (test_app.WebTests.test_errors_and_starter) ... 2026-12-15 17:44:10.311 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_filters (test_app.WebTests.test_filters) ... 2026-12-15 17:44:10.561 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_missing_files (test_app.WebTests.test_missing_files) ... 2026-12-15 17:44:11.036 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_navigation_and_metrics (test_app.WebTests.test_navigation_and_metrics) ... 2026-12-15 17:44:11.199 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
    test_search (test_app.WebTests.test_search) ... 2026-12-15 17:44:11.523 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
    ok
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
    test_cli (test_support.Demo.test_cli) ... ok
    test_delays (test_support.Demo.test_delays) ... ok
    test_failed_first_import (test_support.Demo.test_failed_first_import) ... ok
    test_generation (test_support.Demo.test_generation) ... ok
    test_invalid_and_parameterized (test_support.Demo.test_invalid_and_parameterized) ... ok
    test_missing_and_unrelated_database (test_support.Demo.test_missing_and_unrelated_database) ... ok
    test_no_order (test_support.Demo.test_no_order) ... ok
    test_open_tickets (test_support.Demo.test_open_tickets) ... ok
    test_reference (test_support.Demo.test_reference) ... ok
    test_refresh_and_constraints (test_support.Demo.test_refresh_and_constraints) ... ok
    test_reproduce_and_protect (test_support.Demo.test_reproduce_and_protect) ... ok
    test_rollback (test_support.Demo.test_rollback) ... ok
    test_samples (test_support.Demo.test_samples) ... ok
    test_search (test_support.Demo.test_search) ... ok
    test_templates (test_support.Demo.test_templates) ... ok
    test_tie (test_support.Demo.test_tie) ... ok
    
    ----------------------------------------------------------------------
    Ran 73 tests in 7.093s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpksf_93h6\eval\archive\20261215T121412296372Z
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    warning: in the working copy of 'requirements.txt', LF will be replaced by CRLF the next time Git touches it
    diff --git a/requirements.txt b/requirements.txt
    index 52dc311..8971a98 100644
    --- a/requirements.txt
    +++ b/requirements.txt
    @@ -1,2 +1,3 @@
     google-genai==3.9.0
     python-dotenv==1.2.4
    +streamlit==1.68.0
     M requirements.txt
    ?? .streamlit/config.toml
    ?? app.py
    ?? tests/test_app.py
    ?? views/analytics.py
    ?? views/buddy.py
    ?? views/desk.py
    ?? views/theme.css
    ✓ • 10.03s

## Assistant

# Final UI/UX Refinement — Complete

The approved emerald-green theme has been preserved. The refinement focuses on compact layouts, consistent typography, reduced whitespace and faster access to important controls.

**All 73 automated tests pass, and all three sections were visually inspected in Chrome.**

## 1. Layout and typography improvements

| Element | Refined design |
|---|---|
| Sidebar | 256px desktop width with compact navigation |
| Page headings | 28px, semi-bold |
| Section headings | 18–20px |
| Body text | 14px |
| Chat messages | 15px |
| Metric values | 28px |
| Desktop metric cards | 88px measured height |
| Desktop top padding | 24px |
| Conversation width | Maximum 928px |
| Border radius | Consistent 8–12px |

Inter is the preferred font, with Segoe UI and system sans-serif fallbacks. No remote font requests or additional dependencies were introduced.

## 2. Section improvements

### Brew Buddy

- Compact welcome panel and starter-question cards.
- Natural-width, right-aligned customer messages.
- Left-aligned assistant responses with compact technical details.
- Conversation and composer widths aligned.
- Reduced padding and bottom spacing.
- Accessible capability limitations.

### Support Desk

- Six metric cards in one row on sufficiently wide desktops.
- Compact status summaries and demonstration notice.
- Improved filter alignment and reduced checkbox spacing.
- Denser ticket queue and two-panel workspace.
- Compact order history with preserved shipment alerts.
- Smaller reply editor with improved control spacing.

### Performance Analytics

- Compact KPI cards and avoided-call notice.
- Comparison table positioned before charts.
- Side-by-side desktop comparison charts.
- Smaller manual-review section.
- Good-answer scores positioned near the beginning of the comparison table, keeping **15/15 versus 13/15** visible on narrow screens.

## 3. Files modified

- `.streamlit/config.toml`
- `app.py`
- `views/theme.css`
- `views/buddy.py`
- `views/desk.py`
- `views/analytics.py`

No new files, dependencies or test modifications were required.

## 4. Responsive browser verification

Actual headless Chrome inspection was performed at all five requested widths.

| Viewport | Result |
|---|---|
| 1920px desktop | Passed |
| 1440px desktop | Passed |
| 1280px laptop | Passed |
| 768px tablet | Passed |
| 375px mobile | Passed |

Browser inspection identified additional Streamlit padding, heading-margin conflicts and sidebar sizing issues. These were corrected and rechecked.

The deterministic order-status response and collapsed sidebar layout were also verified.

## 5. Automated testing

Executed:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Actual final result:

```text
Ran 73 tests in 7.093s

OK
```

| Validation | Result |
|---|---|
| Automated tests | 73/73 passed |
| Application startup | Successful |
| Streamlit health endpoint | HTTP 200 |
| All three sections | Verified |
| Tests weakened or removed | 0 |
| Live Gemini requests | 0 |

## 6. Git and functionality verification

Final Git status and diff were reviewed. All protected files remain unchanged.

Existing assistant behaviour, database services, search functionality, ticket management, draft persistence, evaluation measurements and manual scores have been preserved.

The pre-existing `requirements.txt` change remains untouched. No commits or pushes were performed.

## 7. Remaining limitations

- Inter availability depends on local font installation.
- Wide analytics tables retain horizontal scrolling on mobile.
- Responsive verification used Chrome viewport emulation rather than physical devices.
- The shared CSS should be reviewed after future Streamlit upgrades.

## Launch the refined application

```cmd
.venv\Scripts\activate
python -m streamlit run app.py
```

Open **http://127.0.0.1:8501**.

**The presentation refinement is complete, with all existing functionality preserved and no additional API expenditure.**
