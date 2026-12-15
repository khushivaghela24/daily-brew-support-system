# Codex conversation

## User

# Task: Daily Brew Order Support Management System

Project: Daily Brew - AI Customer Support System

## Context

Read the root AGENTS.md and inspect the existing repository before implementation.

Part B is implemented and evaluated. The project contains:

- Baseline and optimized Brew Buddy assistants.
- Gemini integration.
- 16 knowledge base entries.
- A fixed evaluation dataset.
- Actual evaluation results and completed manual scoring.
- 50 passing automated tests.

The current task is to implement Part C: an internal order support tool for Daily Brew.

The developer approves:

- Python standard-library implementation.
- SQLite using sqlite3.
- Exactly 1,000 synthetic orders including the original four sample orders.
- Realistic synthetic support tickets.
- Indexed database search.
- Deterministic status-based suggested replies.
- Separate reusable backend services and a simple command-line interface.
- Offline automated testing using unittest.

Do not introduce additional dependencies or make LLM API requests.

## Original Assignment Requirements

Implement the following:

- Search by customer phone number, order ID or AWB.
- Display all orders belonging to the matched customer, newest first.
- Display open support tickets.
- For each open ticket, display the customer's latest order.
- Generate a suggested reply based on the latest order status.
- Support packed, shipped, delivered and returned statuses.
- Allow support agents to edit suggested replies before sending.
- Flag orders shipped more than seven days ago and still not delivered.
- Flag customers with more than one open ticket.
- Explain how indexed search would scale to 100,000 orders.
- Use SQLite to satisfy the database bonus.

Do not connect to real courier services, customer databases, messaging services or external systems.

## Original Sample Orders

Preserve these exact CSV headers and original rows:

```csv
order_id,customer_phone,customer_name,created_at,status,courier,awb,pincode,items,total
DB10231,9876500011,Asha R,2026-11-20T10:12:00,shipped,Delhivery,DL883201,560034,"Cold Brew 6-pack x1",540
DB10232,9876500022,Rohit K,2026-11-21T14:40:00,delivered,BlueDart,BD772110,400050,"Beans 250g x2",798
DB10233,9876500011,Asha R,2026-11-25T09:05:00,packed,,,560034,"Instant Coffee x3",747
DB10234,9876500033,Meera S,2026-11-18T18:22:00,returned,Delhivery,DL883355,110017,"Cold Brew 6-pack x1",540
```

## Original Sample Tickets

Preserve these exact CSV headers and original rows:

```csv
ticket_id,customer_phone,created_at,channel,message,status
T501,9876500011,2026-11-26T11:00:00,whatsapp,"where is my order??",open
T502,9876500033,2026-11-26T12:30:00,email,"I never got my coffee, refund please",open
```

## Synthetic Data Generation

Create scripts/generate_order_data.py.

Generate:

- data/orders.csv
- data/tickets.csv
- data/shipment_dates.csv

The orders dataset must contain exactly 1,000 data rows, excluding the header.

Preserve the four original order records and two original ticket records without changing their values.

Generate 996 additional orders using a fixed random seed for reproducibility.

Requirements:

- Unique order IDs.
- Unique non-empty AWB identifiers.
- Repeated customers with multiple orders.
- Consistent customer names and phone numbers.
- Realistic Indian city pin codes.
- Realistic order creation dates.
- Packed, shipped, delivered and returned statuses.
- Consistent courier and AWB information.
- Product quantities and totals consistent with the knowledge base.
- Both open and closed support tickets.
- Customers with multiple open tickets.
- Customers without tickets.
- Orders with delayed shipments.
- Orders without shipment delays.

Use fictional customer records and clearly document that all generated data is synthetic. Never use actual customer information.

Preserve the original Asha R and Meera S sample scenarios without adding newer orders that would obscure the original latest-order demonstrations.

Keep phone numbers, AWB values, order IDs and pin codes as strings.

Use the original CSV schemas for orders.csv and tickets.csv.

If existing data files are found, inspect them first. Do not overwrite unrelated or non-synthetic data.

## Shipment Timestamp Handling

The assignment's original orders CSV does not contain shipped_at.

Do not treat order creation time as shipment time.

Create a separate shipment timestamp dataset linked by order ID.

For generated orders:

- Shipment timestamps must not precede order creation.
- Packed orders must not have shipment timestamps.
- Shipped, delivered and returned orders should have logically consistent shipment dates.
- Generated timestamps must not be in the future relative to the configured generation reference date.

For original sample orders:

- Preserve their original fields.
- Leave unknown shipment timestamps unavailable unless explicitly documented as synthetic demo enrichment.
- Never describe an inferred shipment date as an original supplied fact.

Make the reference date configurable to support deterministic testing.

## SQLite Database

Create a reusable database module in services/database.py and an appropriate initialization script under scripts/.

Use Python's built-in sqlite3 library.

Use a portable database path under data/.

Create appropriately structured tables for:

- Customers.
- Orders.
- Support tickets.

Store shipment timestamps in the appropriate database table after importing the shipment timestamp dataset.

Use primary keys, foreign keys, appropriate constraints and transactions.

Requirements:

- Enable foreign-key enforcement on database connections.
- Store phone numbers and identifiers as text.
- Prevent duplicate order and ticket identifiers.
- Validate supported status values.
- Preserve original source records.
- Ensure customer references are consistent.
- Use safe parameterized SQL queries.
- Handle import failures without leaving partially populated databases.
- Make database initialization reproducible.
- Avoid silently overwriting existing non-demo databases.

Create useful indexes covering:

- Customer phone lookup.
- Order ID lookup.
- AWB lookup.
- Customer orders ordered by creation date.
- Customer support ticket status.

Avoid unnecessary duplicate indexes where primary-key or unique constraints already provide them.

## Order Search Service

Create services/order_service.py.

Expose reusable functions for:

- Searching by phone number.
- Searching by order ID.
- Searching by AWB.
- Retrieving all orders for the matched customer.
- Retrieving a customer's latest order.
- Calculating delayed shipment flags.

Searching by any supported identifier must resolve the customer first and then return all their orders.

Orders must be sorted by created_at descending, with deterministic tie-breaking.

For example:

Searching DL883201 must resolve Asha R and return DB10233 before DB10231.

Support reasonable whitespace and case normalization without corrupting identifiers.

Handle:

- Empty searches.
- Unknown identifiers.
- Invalid search input.
- Customers with multiple orders.
- Orders without courier or AWB information.
- Missing or unavailable databases.

## Support Ticket Service

Create services/ticket_service.py.

Implement reusable functionality to:

- List open tickets.
- Retrieve a ticket by ticket ID.
- Resolve the corresponding customer.
- Retrieve the customer's latest order.
- Count open tickets per customer.
- Flag customers with more than one open ticket.
- Return ticket, customer, latest-order and alert information in a structured format.

Use efficient indexed queries and avoid unnecessary repeated database operations.

Handle customers without orders and missing or invalid ticket identifiers safely.

## Suggested Reply Service

Create services/reply_service.py.

Use deterministic Python templates without Gemini or any other external API.

Generate friendly and factual responses based on order status.

Packed:
Explain that the order is packed and awaiting shipment. Do not invent tracking information.

Shipped:
Include available courier and AWB information. Do not invent an arrival date. Acknowledge delays when the delay flag applies.

Delivered:
Explain the recorded delivered status. If the customer reports non-receipt, suggest verification and support assistance without falsely guaranteeing a resolution.

Returned:
Explain the recorded returned status and offer appropriate support. Do not claim that a refund has been issued or approved without supporting information.

Missing order:
Request relevant order information and offer support.

Requirements:

- Use available customer and order information accurately.
- Avoid unsupported delivery promises.
- Avoid guaranteed refunds or replacements.
- Do not claim actual messages, tickets or transfers have been sent or completed.
- Clearly identify the result as a suggested reply.
- Allow the application interface to edit the reply before any simulated sending or copying.

## Alert Logic

Implement delayed shipment and multiple-open-ticket alerts.

Delayed shipment:

- Use actual stored shipped_at values.
- Flag only orders whose status is shipped and whose shipment age is strictly greater than seven days.
- Do not flag orders exactly seven days old.
- Do not flag packed, delivered or returned orders.
- Treat unknown shipment timestamps as unknown rather than guessing.
- Accept an injectable reference date for deterministic tests.

Multiple open tickets:

- Count only open tickets belonging to the same customer.
- Flag when the count exceeds one.
- Do not count closed tickets.

## Command-Line Interface

Create a simple runnable support_tool.py.

Provide functionality for:

- Searching customer orders by supported identifiers.
- Displaying matched customer information.
- Displaying all orders newest first.
- Listing open support tickets.
- Viewing a ticket and its associated latest order.
- Displaying delayed shipment and multiple-ticket alerts.
- Generating suggested replies.
- Editing suggested replies interactively.
- Clearly displaying the final edited draft.

A simulated workflow is sufficient. Do not integrate actual messaging or email sending.

Keep the database and business logic separate from the interface so the same services can be reused in a later graphical web interface.

The application must not require Gemini credentials for Part C functionality.

## Scalability

Use SQLite indexes to support efficient searches at approximately 100,000 orders.

Inspect relevant queries using EXPLAIN QUERY PLAN.

Explain:

- How indexed identifier lookup avoids scanning every order.
- How an index on customer phone and creation time supports retrieving customer orders newest first.
- How ticket indexes support open-ticket filtering and counting.
- When pagination or a server-based database might become appropriate.

Do not fabricate performance benchmarks.

Do not modify README.md during this task. Provide a concise scalability explanation in the final report for later documentation.

## Automated Tests

Create focused tests for:

- Synthetic data generation.
- Preservation of all original sample rows.
- Exactly 1,000 orders.
- Unique order IDs and non-empty AWBs.
- Consistent customer information.
- Valid foreign-key relationships.
- Reproducible generation.
- Database initialization and import.
- Transaction rollback on invalid imports.
- Search by phone.
- Search by order ID.
- Search by AWB.
- All-customer-order retrieval.
- Newest-first sorting.
- Original Asha R sample search behavior.
- Unknown and invalid search inputs.
- Open-ticket filtering.
- Latest-order selection.
- Multiple-open-ticket flags.
- All four order-status reply templates.
- Missing-order responses.
- Shipment delay boundaries at seven days and more than seven days.
- Unknown shipment timestamp handling.
- Exclusion of delivered, packed and returned orders from delayed shipment alerts.
- Safe parameterized SQL.
- Editable draft functionality.
- Import safety.

Use temporary databases and directories for automated tests.

Do not modify the official dataset through tests.

Run the complete existing and new unittest suite using the existing virtual environment.

## Restrictions

- Do not modify baseline.py or optimized.py.
- Do not modify the Gemini integration.
- Do not modify existing knowledge base entries.
- Do not modify evaluation questions, scoring files, results or reports.
- Do not access private credentials.
- Do not call external APIs.
- Do not install additional dependencies.
- Do not modify AGENTS.md, AI_NOTES.md, README.md or existing AI logs.
- Do not create real customer records or send real messages.
- Do not fabricate test results or scalability benchmarks.
- Do not commit or push changes.
- Do not implement a full graphical frontend during this task.

Before completing the task, inspect git status and git diff to confirm that protected files have not been modified or deleted.

## Acceptance Criteria

- Exactly 1,000 realistic synthetic orders.
- Original sample orders and tickets preserved.
- Working reproducible SQLite database.
- Indexed customer order search using all three identifiers.
- Complete customer order history sorted newest first.
- Open-ticket listing and latest-order selection.
- Factual status-based editable suggested replies.
- Correct shipment delay and multiple-ticket alerts.
- A runnable command-line interface.
- All existing and new automated tests pass.
- No additional API expenditure.
- All completed Brew Buddy evaluation artifacts remain unchanged.

## Final Report

Provide:

- Implementation summary.
- Files created or modified.
- Actual order and customer counts.
- Actual ticket counts by status.
- Order counts by status.
- Database schema and indexes.
- Sample results for phone, order ID and AWB search.
- Original sample order and ticket verification.
- Shipment timestamp assumptions.
- Representative suggested replies for all four statuses.
- Alert logic and sample flagged records.
- EXPLAIN QUERY PLAN findings.
- Scalability explanation for 100,000 orders.
- Actual automated test results.
- Any implementation mistakes encountered and their corrections.
- Exact Windows CMD commands for regenerating data, initializing the database and running the support tool.
- Known limitations and unresolved issues.
- Final Git working-tree verification.

Keep the report focused on engineering implementation, reproducibility, validation and technical findings.

Stop after completing the assigned task.

## Assistant

I’ll inspect the repository, sample data, and product pricing first. Then I’ll build the offline services and CLI, run the full test suite, and verify the query plans and Git changes.

## Activity

    $ Get-Content AGENTS.md; git status --short; Get-ChildItem -Name; Get-ChildItem data,kb,services,scripts,tests -Name; Get-Content .gitignore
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
    evaluate.py
    optimized.py
    README.md
    requirements.txt
    results_baseline.json
    results_optimized.json
    kb-001.json
    kb-002.json
    kb-003.json
    kb-004.json
    kb-005.json
    kb-006.json
    kb-007.json
    kb-008.json
    kb-009.json
    kb-010.json
    kb-011.json
    kb-012.json
    kb-013.json
    kb-014.json
    kb-015.json
    kb-016.json
    __pycache__
    intent_router.py
    llm_client.py
    retrieval.py
    __pycache__
    test_llm_connection.py
    __pycache__
    test_baseline.py
    test_evaluate.py
    test_intent_router.py
    test_llm_client.py
    test_optimized.py
    test_retrieval.py
    # Python virtual environment
    .venv/
    
    # Python cache
    __pycache__/
    *.py[cod]
    
    # Environment variables and secrets
    .env
    
    # Testing and coverage
    .pytest_cache/
    .coverage
    htmlcov/
    
    # Local databases
    *.db
    *.sqlite
    *.sqlite3
    *.db-wal
    *.db-shm
    
    # IDE settings
    .vscode/
    .idea/
    
    # Operating system files
    .DS_Store
    Thumbs.db
    
    # Temporary files
    *.tmp
    
    # Build files
    build/
    dist/
    *.egg-info/
    ✓ • 569ms

## Activity

    $ Get-ChildItem data -Force; Select-String -Path kb/*.json -Pattern "399|249|540|price|INR"; Select-String -Path tests/*.py -Pattern "dotenv|API_KEY" | Select-Object -First 6
    
    kb\kb-006.json:4:  "text": "Daily Brew Classic Cold Brew comes in a pack of 6 bottles of 200 ml each. The selling
    price is INR 540 per pack (MRP INR 600)."
    kb\kb-007.json:4:  "text": "Daily Brew coffee beans cost INR 399 per 250 g pack. Daily Brew instant coffee costs INR
    249 per unit."
    kb\kb-012.json:4:  "text": "Standard shipping is free when the product subtotal after discounts is INR 499 or more.
    Below INR 499, shipping costs INR 49 per order."
    tests\test_llm_client.py:16:        self.enterContext(patch.dict(os.environ, {"GEMINI_API_KEY": "dummy"}, clear=True))
    tests\test_llm_client.py:17:        self.enterContext(patch.object(llm, "load_dotenv"))
    tests\test_llm_client.py:62:        del os.environ["GEMINI_API_KEY"]
    tests\test_llm_client.py:63:        with self.assertRaisesRegex(llm.LLMError, "GEMINI_API_KEY"):
    tests\test_llm_client.py:101:        with patch("google.genai.Client") as client, patch("dotenv.load_dotenv") as load:
    tests\test_optimized.py:21:                patch.object(llm_client, "load_dotenv") as load:
    
    
    ✓ • 763ms

## Assistant

The data directory is empty, and Git started clean. I’ll use the KB’s product prices and shipping rule, keep all four original shipment dates unknown, and use a fixed reference date for the demo. The generator will refuse to overwrite differing CSVs, and the database importer will only refresh a marked demo database.

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\scripts\generate_order_data.py
    """Generate fictional demo data only. All timestamps are local Indian time."""
    import argparse
    import csv
    import io
    import random
    from datetime import datetime, timedelta
    from pathlib import Path
    
    DATA = Path(__file__).resolve().parents[1] / "data"
    REFERENCE = datetime(2026, 12, 15)
    ORDERS = '''order_id,customer_phone,customer_name,created_at,status,courier,awb,pincode,items,total
    DB10231,9876500011,Asha R,2026-11-20T10:12:00,shipped,Delhivery,DL883201,560034,"Cold Brew 6-pack x1",540
    DB10232,9876500022,Rohit K,2026-11-21T14:40:00,delivered,BlueDart,BD772110,400050,"Beans 250g x2",798
    DB10233,9876500011,Asha R,2026-11-25T09:05:00,packed,,,560034,"Instant Coffee x3",747
    DB10234,9876500033,Meera S,2026-11-18T18:22:00,returned,Delhivery,DL883355,110017,"Cold Brew 6-pack x1",540
    '''
    TICKETS = '''ticket_id,customer_phone,created_at,channel,message,status
    T501,9876500011,2026-11-26T11:00:00,whatsapp,"where is my order??",open
    T502,9876500033,2026-11-26T12:30:00,email,"I never got my coffee, refund please",open
    '''
    PRODUCTS = [("Cold Brew 6-pack", 540), ("Beans 250g", 399),
                ("Instant Coffee", 249)]
    MESSAGES = {
        "packed": ["When will it ship?", "Can I change the delivery address?"],
        "shipped": ["Can you check my tracking?", "Is there a delivery update?"],
        "delivered": ["Marked delivered but I can't find it.", "Can I get an invoice?"],
        "returned": ["Why was my parcel returned?", "What are my refund options?"],
    }
    
    
    def generate(directory=DATA, reference=REFERENCE):
        """Write the fixed samples and seeded records, protecting existing files."""
        if reference.tzinfo or reference < datetime(2026, 11, 26, 12, 30):
            raise ValueError("Use local time at or after the last sample ticket.")
        rng = random.Random(10231)
        orders, tickets, dates = io.StringIO(), io.StringIO(), io.StringIO()
        orders.write(ORDERS)
        tickets.write(TICKETS)
        dates.write("order_id,shipped_at\n")
        order, ticket, shipment = [
            csv.writer(stream, lineterminator="\n").writerow
            for stream in (orders, tickets, dates)
        ]
        names = "Diya Neha Aman Raj Isha Kavya Arjun Dev Mira Ravi Nila Jay".split()
        pins = "560034 400050 110017 380015 600020 411004 700019 500081".split()
        customers = [
            (f"90000{i:05}", f"{names[i % 12]} {chr(65 + i // 12)}", rng.choice(pins))
            for i in range(300)
        ]
        latest = {}
        for i in range(996):
            phone, name, pin = customers[i] if i < 300 else rng.choice(customers)
            oid = f"DB{10235 + i}"
            status = rng.choices(list(MESSAGES), [8, 17, 68, 7])[0]
            courier = awb = ""
            if status == "packed":
                created = reference - timedelta(minutes=rng.randint(120, 2880))
            else:
                courier, prefix = rng.choice([("BlueDart", "BD"), ("Delhivery", "DL")])
                awb = f"{prefix}{510000 + i}"
                low, high = {"shipped": (2, 264), "delivered": (72, 2160),
                             "returned": (168, 2160)}[status]
                shipped = reference - timedelta(hours=rng.randint(low, high))
                created = shipped - timedelta(minutes=rng.randint(90, 2880))
                shipment([oid, shipped.isoformat(timespec="seconds")])
            product, price = rng.choice(PRODUCTS)
            qty = rng.randint(1, 3)
            subtotal = qty * price
            total = subtotal + (49 if subtotal < 499 else 0)
            order([oid, phone, name, created.isoformat(timespec="seconds"), status,
                   courier, awb, pin, f"{product} x{qty}", total])
            latest[phone] = max(latest.get(phone, ()), (created, oid, status))
    
        number = 503
        for i, (phone, (_, _, status)) in enumerate(latest.items()):
            if i % 3 == 0:
                continue
            for j in range(2 if i % 5 == 0 else 1):
                when = reference - timedelta(minutes=rng.randint(1, 100))
                ticket([f"T{number}", phone, when.isoformat(timespec="seconds"),
                        rng.choice(["email", "whatsapp"]), MESSAGES[status][j],
                        "closed" if i % 4 == 0 else "open"])
                number += 1
    
        directory.mkdir(parents=True, exist_ok=True)
        pending = {}
        for filename, stream in [("orders.csv", orders), ("tickets.csv", tickets),
                                 ("shipment_dates.csv", dates)]:
            path = directory / filename
            if path.exists():
                if path.read_text(encoding="utf-8") != stream.getvalue():
                    raise FileExistsError(f"{path} differs. Use a fresh --directory.")
            else:
                pending[path] = stream.getvalue()
        for path, content in pending.items():
            with path.open("x", encoding="utf-8", newline="") as output:
                output.write(content)
    
    
    if __name__ == "__main__":
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("--reference", type=datetime.fromisoformat, default=REFERENCE)
        parser.add_argument("--directory", type=Path, default=DATA)
        args = parser.parse_args()
        try:
            generate(args.directory, args.reference)
            print("Synthetic demo CSVs ready in", args.directory)
        except (OSError, ValueError) as error:
            parser.error(str(error))

## Activity

    file changes: Completed · 2 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\scripts\init_database.py
    """Run with python -m scripts.init_database from the project root."""
    import argparse
    import csv
    import sqlite3
    from pathlib import Path
    
    from services.database import DATA, initialize
    
    
    if __name__ == "__main__":
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("--directory", type=Path, default=DATA)
        try:
            print("Demo database ready:", initialize(parser.parse_args().directory))
        except (OSError, ValueError, sqlite3.Error, csv.Error) as error:
            parser.error(str(error))
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\services\database.py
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
        shipped_at TEXT CHECK(shipped_at>=created_at AND status<>'packed'),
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
    
    
    def records(directory, filename, header):
        with (directory / filename).open(encoding="utf-8-sig", newline="") as source:
            reader = csv.reader(source, strict=True)
            fields = header.split()
            if next(reader, None) != fields:
                raise ValueError(f"Unexpected header in {filename}")
            for row in reader:
                if len(row) != len(fields):
                    raise ValueError(f"Invalid row {reader.line_num} in {filename}")
                yield row
    
    
    def timestamp(value):
        parsed = datetime.fromisoformat(value)
        if parsed.tzinfo or parsed.isoformat(timespec="seconds") != value:
            raise ValueError("Expected local YYYY-MM-DDTHH:MM:SS")
    
    
    def import_data(db, directory):
        dates = {}
        for oid, value in records(directory, "shipment_dates.csv", "order_id shipped_at"):
            timestamp(value)
            if oid in dates:
                raise ValueError("Duplicate shipment")
            dates[oid] = value
    
        names = {}
        header = "order_id customer_phone customer_name created_at status courier awb pincode items total"
        for row in records(directory, "orders.csv", header):
            oid, phone, name, created, status, courier, awb, pin, items, total = row
            timestamp(created)
            if not phone.isdigit() or not pin.isdigit():
                raise ValueError("Invalid phone or PIN")
            if phone not in names:
                db.execute("INSERT INTO customers VALUES (?,?)", (phone, name))
                names[phone] = name
            elif names[phone] != name:
                raise ValueError("Conflicting names for customer")
            db.execute("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?,?)",
                       (oid, phone, created, status, courier or None, awb or None,
                        pin, items, total, dates.pop(oid, None)))
        if dates or db.execute("SELECT count(*) FROM orders").fetchone()[0] != 1000:
            raise ValueError("Expected 1000 orders and no unmatched shipments")
    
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

## Activity

    $ .venv\Scripts\python.exe -m scripts.generate_order_data; .venv\Scripts\python.exe -m scripts.init_database
    Synthetic demo CSVs ready in C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\data
    usage: init_database.py [-h] [--directory DIRECTORY]
    init_database.py: error: CHECK constraint failed: shipped_at>=created_at AND status<>'packed'
    ✗ (1) • 1.29s

## Assistant

The first import caught a mistake in my shipment constraint. It rejected packed orders even when their shipment timestamp was empty. I’ll allow missing timestamps explicitly and test that packed orders with a timestamp still fail.

## Activity

    file changes: Completed · 1 changes
    Update { move_path: None }: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\services\database.py
    @@ -25,3 +25,4 @@
         total INTEGER NOT NULL CHECK(typeof(total)='integer' AND total>0),
    -    shipped_at TEXT CHECK(shipped_at>=created_at AND status<>'packed'),
    +    shipped_at TEXT CHECK(shipped_at IS NULL OR
    +                          (shipped_at>=created_at AND status<>'packed')),
         CHECK(status<>'packed' OR (awb IS NULL AND courier IS NULL))

## Activity

    $ .venv\Scripts\python.exe -m scripts.init_database
    Demo database ready: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\data\support.sqlite3
    ✓ • 561ms

## Activity

    file changes: Completed · 4 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\services\order_service.py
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
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\services\reply_service.py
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
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\services\ticket_service.py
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
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\support_tool.py
    """Offline support console for fictional Daily Brew orders."""
    import sqlite3
    from contextlib import closing
    
    from services.database import connect
    from services.order_service import delayed, search_orders
    from services.reply_service import suggested_reply
    from services.ticket_service import get_ticket, open_count, open_tickets
    
    
    def show_order(order, label):
        if not order:
            print("No order on file.")
            return
        print(f"{label} {order['order_id']} | {order['created_at']} | {order['status']} "
              f"| {order['items']} | INR {order['total']} | PIN {order['pincode']}")
        if order["courier"] or order["awb"]:
            print("  Courier", order["courier"] or "-", "| AWB", order["awb"] or "-")
        if order["shipped_at"]:
            print("  Shipped", order["shipped_at"])
        flag = delayed(order)
        if flag:
            print("  ALERT: Shipment overdue (>7 days)")
        elif flag is None:
            print("  Shipment date unknown. Delay unavailable.")
    
    
    def show_customer(customer, count):
        print(customer["customer_name"], customer["customer_phone"],
              "| Open tickets", count, "ALERT: Multiple open tickets" if count > 1 else "")
    
    
    def show_ticket(info):
        ticket = info["ticket"]
        print("\n", ticket["ticket_id"], ticket["status"], ticket["created_at"],
              ticket["channel"], ticket["message"])
        show_customer(info["customer"], info["open_count"])
        show_order(info["latest_order"], "Latest")
    
    
    def edit_draft(reply):
        print("Suggested reply:", reply)
        draft = input("Enter revised reply or press Enter to keep it: ").strip() or reply
        print("Final draft (not sent):", draft)
        return draft
    
    
    def run(db):
        print("Daily Brew | Synthetic demo | Drafts only")
        while True:
            action = input("\n1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > ")
            action = action.strip().lower()
            if action == "q":
                return
            if action == "1":
                orders = search_orders(db, input("Phone, order ID or AWB: "))
                if not orders:
                    print("No matching orders. Check the identifier.")
                    continue
                show_customer(orders[0], open_count(db, orders[0]["customer_phone"]))
                for i, order in enumerate(orders):
                    show_order(order, "Latest" if i == 0 else "Earlier")
            elif action == "2":
                tickets = open_tickets(db)
                print(len(tickets), "open tickets")
                for info in tickets:
                    show_ticket(info)
            elif action == "3":
                info = get_ticket(db, input("Ticket ID: "))
                if info:
                    show_ticket(info)
                    edit_draft(suggested_reply(info["latest_order"], info["delayed"]))
                else:
                    print("Ticket not found.")
            else:
                print("Choose 1, 2, 3 or Q.")
    
    
    if __name__ == "__main__":
        try:
            with closing(connect()) as connection:
                run(connection)
        except sqlite3.Error as error:
            raise SystemExit(f"Database unavailable ({error}). Run python -m scripts.init_database")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting without sending.")

## Activity

    $ @'
        from services.database import connect
        from services.ticket_service import *
        from services.order_service import *
        from scripts.generate_order_data import REFERENCE
        db=connect()
        for q in ['select count(*) from customers','select status,count(*) from orders group by status','select status,count(*) from tickets group by status',"select count(*) from orders where status='shipped' and shipped_at<'2026-12-08'", "select count(*) from (select customer_phone from tickets where status='open' group by customer_phone having count(*)>1)"]:
         print(list(map(tuple,db.execute(q))))
        for q,args in [('SELECT customer_phone FROM customers WHERE customer_phone=?',('a',)),('SELECT customer_phone FROM orders WHERE order_id=? OR awb=?',('a','a')),(HISTORY,('a',)),(DETAILS+" WHERE t.status='open' ORDER BY t.customer_phone, t.ticket_id",())]:
         for r in db.execute('EXPLAIN QUERY PLAN '+q,args):print(r[-1])
        for k in ['9876500011','DB10231','DL883201']:print(k,[r['order_id'] for r in search_orders(db,k)])
        ts=open_tickets(db,REFERENCE)
        for f in ['multiple','delayed']:print(next(t for t in ts if t[f]))
        for s in ['shipped','delivered']:print(next(t['ticket']['ticket_id'] for t in ts if t['latest_order']['status']==s))
        '@ | .venv\Scripts\python.exe -
    [(303,)]
    [('delivered', 683), ('packed', 84), ('returned', 70), ('shipped', 163)]
    [('closed', 60), ('open', 182)]
    [(56,)]
    [(30,)]
    SEARCH customers USING COVERING INDEX sqlite_autoindex_customers_1 (customer_phone=?)
    MULTI-INDEX OR
    INDEX 1
    SEARCH orders USING INDEX sqlite_autoindex_orders_1 (order_id=?)
    INDEX 2
    SEARCH orders USING INDEX sqlite_autoindex_orders_2 (awb=?)
    SEARCH c USING INDEX sqlite_autoindex_customers_1 (customer_phone=?)
    SEARCH o USING INDEX history (customer_phone=?)
    SEARCH t USING INDEX ticket_status (status=?)
    SEARCH c USING INDEX sqlite_autoindex_customers_1 (customer_phone=?)
    SEARCH o USING INDEX sqlite_autoindex_orders_1 (order_id=?) LEFT-JOIN
    CORRELATED SCALAR SUBQUERY 2
    SEARCH orders USING COVERING INDEX history (customer_phone=?)
    CORRELATED SCALAR SUBQUERY 1
    SEARCH x USING COVERING INDEX ticket_status (status=? AND customer_phone=?)
    9876500011 ['DB10233', 'DB10231']
    DB10231 ['DB10233', 'DB10231']
    DL883201 ['DB10233', 'DB10231']
    {'ticket': {'ticket_id': 'T506', 'created_at': '2026-12-14T22:44:00', 'channel': 'whatsapp', 'message': "Marked delivered but I can't find it.", 'status': 'open', 'customer_phone': '9000000005'}, 'customer': {'customer_phone': '9000000005', 'customer_name': 'Kavya A'}, 'latest_order': {'order_id': 'DB10731', 'courier': 'BlueDart', 'awb': 'BD510496', 'shipped_at': '2026-11-25T07:00:00', 'items': 'Cold Brew 6-pack x3', 'total': 1620, 'pincode': '700019', 'customer_phone': '9000000005', 'customer_name': 'Kavya A', 'created_at': '2026-11-24T19:30:00', 'status': 'delivered'}, 'open_count': 2, 'multiple': True, 'delayed': False}
    {'ticket': {'ticket_id': 'T510', 'created_at': '2026-12-14T23:34:00', 'channel': 'email', 'message': 'Can you check my tracking?', 'status': 'open', 'customer_phone': '9000000010'}, 'customer': {'customer_phone': '9000000010', 'customer_name': 'Nila A'}, 'latest_order': {'order_id': 'DB10642', 'courier': 'Delhivery', 'awb': 'DL510407', 'shipped_at': '2026-12-07T13:00:00', 'items': 'Beans 250g x3', 'total': 1197, 'pincode': '700019', 'customer_phone': '9000000010', 'customer_name': 'Nila A', 'created_at': '2026-12-07T04:01:00', 'status': 'shipped'}, 'open_count': 2, 'multiple': True, 'delayed': True}
    T510
    T504
    ✓ • 673ms

## Assistant

The database has 1,000 orders across 303 customers. All three Asha searches return DB10233 before DB10231, and SQLite used indexes for each lookup. I’ll now test rollback, sample preservation, alert boundaries, and draft editing with temporary databases.

## Activity

    file changes: Completed · 1 changes
    Add: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\tests\test_support.py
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
                "DB10231|9876500011|Asha R|2026-11-20T10:12:00|shipped|Delhivery|DL883201|560034|Cold Brew 6-pack x1|540",
                "DB10232|9876500022|Rohit K|2026-11-21T14:40:00|delivered|BlueDart|BD772110|400050|Beans 250g x2|798",
                "DB10233|9876500011|Asha R|2026-11-25T09:05:00|packed|||560034|Instant Coffee x3|747",
                "DB10234|9876500033|Meera S|2026-11-18T18:22:00|returned|Delhivery|DL883355|110017|Cold Brew 6-pack x1|540",
            ]
            tickets = [
                "T501|9876500011|2026-11-26T11:00:00|whatsapp|where is my order??|open",
                "T502|9876500033|2026-11-26T12:30:00|email|I never got my coffee, refund please|open",
            ]
            for name, samples in [("orders.csv", expected), ("tickets.csv", tickets)]:
                rows = self.rows(name)[:len(samples)]
                self.assertEqual(["|".join(r.values()) for r in rows], samples)
    
        def test_generation(self):
            rows = self.rows("orders.csv")
            self.assertEqual(len(rows), 1000)
            self.assertEqual(len({r["order_id"] for r in rows}), 1000)
            awbs = [r["awb"] for r in rows if r["awb"]]
            self.assertEqual(len(awbs), len(set(awbs)))
            names = {}
            prices = {"Cold Brew 6-pack": 540, "Beans 250g": 399, "Instant Coffee": 249}
            for r in rows:
                self.assertEqual(names.setdefault(r["customer_phone"], r["customer_name"]),
                                 r["customer_name"])
                self.assertEqual(bool(r["awb"]), r["status"] != "packed")
                self.assertEqual(bool(r["courier"]), bool(r["awb"]))
                item, qty = r["items"].split(" x")
                subtotal = prices[item] * int(qty)
                self.assertEqual(int(r["total"]), subtotal + (49 if subtotal < 499 else 0))
            self.assertLess(len(names), len(rows))
            phones = {t["customer_phone"] for t in self.rows("tickets.csv")}
            self.assertTrue(phones < names.keys())
    
        def test_reproduce_and_protect(self):
            other = self.root / "second"
            generate(other)
            generate(other)
            for path in other.iterdir():
                self.assertEqual(path.read_bytes(), (self.root / path.name).read_bytes())
            path = other / "tickets.csv"
            path.write_text("unrelated")
            with self.assertRaises(FileExistsError):
                generate(other)
            self.assertEqual(path.read_text(), "unrelated")
    
        def test_reference(self):
            other = self.root / "earlier"
            ref = datetime(2026, 12, 1)
            generate(other, ref)
            with closing(connect(initialize(other))) as db:
                for row in db.execute("SELECT * FROM orders ORDER BY order_id"):
                    self.assertLessEqual(row["created_at"], ref.isoformat())
                    if row["order_id"] <= "DB10234" or row["status"] == "packed":
                        self.assertIsNone(row["shipped_at"])
                    else:
                        self.assertLessEqual(row["created_at"], row["shipped_at"])
                        self.assertLessEqual(row["shipped_at"], ref.isoformat())
                self.assertFalse(db.execute("SELECT 1 FROM tickets WHERE created_at>?",
                                            (ref.isoformat(),)).fetchone())
    
        def test_refresh_and_constraints(self):
            db = self.database()
            initialize(self.root)
            self.assertEqual(db.execute("PRAGMA foreign_keys").fetchone()[0], 1)
            self.assertFalse(db.execute("PRAGMA foreign_key_check").fetchall())
            self.assertEqual(db.execute("SELECT count(*) FROM orders").fetchone()[0], 1000)
            for sql in ["INSERT INTO orders SELECT * FROM orders LIMIT 1",
                        "INSERT INTO tickets SELECT * FROM tickets LIMIT 1",
                        "UPDATE orders SET status='lost'",
                        "UPDATE tickets SET status='unknown'",
                        "UPDATE tickets SET customer_phone='1111111111'",
                        "UPDATE orders SET shipped_at=created_at WHERE status='packed'",
                        "UPDATE orders SET shipped_at='2001-01-01' WHERE status='shipped'"]:
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute(sql)
    
        def test_rollback(self):
            db = self.database()
            path = self.root / "tickets.csv"
            path.write_text(path.read_text().replace("T501", "T9999").replace(
                "9876500033", "1234567890"))
            with self.assertRaises(sqlite3.IntegrityError):
                initialize(self.root)
            self.assertIsNotNone(get_ticket(db, "T501"))
            self.assertIsNone(get_ticket(db, "T9999"))
            self.assertEqual(len(open_tickets(db)), 182)
    
        def test_failed_first_import(self):
            path = self.root / "orders.csv"
            path.write_text(path.read_text().replace("Asha R", "Another", 1))
            with self.assertRaises(ValueError):
                initialize(self.root)
            with closing(connect(self.root / DB.name)) as db:
                self.assertFalse(db.execute("SELECT * FROM sqlite_master").fetchall())
    
        def test_missing_and_unrelated_database(self):
            path = self.root / DB.name
            with self.assertRaises(sqlite3.OperationalError):
                connect(path)
            self.assertFalse(path.exists())
            with closing(connect(path, create=True)) as db:
                db.execute("CREATE TABLE unrelated (id INTEGER)")
                with self.assertRaises(ValueError):
                    initialize(self.root)
                db.execute("SELECT * FROM unrelated")
    
        def test_search(self):
            db = self.database()
            for key in [" 9876500011 ", "db10231", " DL883201 "]:
                rows = search_orders(db, key)
                self.assertEqual([r["order_id"] for r in rows], ["DB10233", "DB10231"])
                self.assertEqual(rows[0], latest_order(db, "9876500011"))
                self.assertIsNone(rows[0]["awb"])
                self.assertIsNone(delayed(rows[1], REFERENCE))
    
        def test_tie(self):
            db = self.database()
            db.execute("UPDATE orders SET created_at=? WHERE order_id=?",
                       ("2026-11-25T09:05:00", "DB10231"))
            self.assertEqual(customer_orders(db, "9876500011")[0]["order_id"], "DB10233")
    
        def test_invalid_and_parameterized(self):
            db = self.database()
            for key in ["", " ", None, [], 100, "unknown", "' OR 1=1 --"]:
                self.assertEqual(search_orders(db, key), [])
                self.assertIsNone(get_ticket(db, key))
            db.execute("UPDATE tickets SET message=? WHERE ticket_id=?",
                       ("O'Brien", "T501"))
            self.assertEqual(get_ticket(db, "T501")["ticket"]["message"], "O'Brien")
    
        def test_open_tickets(self):
            db = self.database()
            tickets = open_tickets(db, REFERENCE)
            self.assertEqual(len(tickets), 182)
            for info in tickets:
                self.assertEqual(info["ticket"]["status"], "open")
                phone = info["customer"]["customer_phone"]
                self.assertEqual(info["latest_order"], latest_order(db, phone))
            self.assertEqual(get_ticket(db, " t502 ")["latest_order"]["order_id"], "DB10234")
            info = get_ticket(db, "T510", REFERENCE)
            self.assertTrue(info["multiple"] and info["delayed"])
            phone = info["customer"]["customer_phone"]
            self.assertEqual(open_count(db, phone), 2)
            db.execute("UPDATE tickets SET status='closed' WHERE ticket_id='T510'")
            self.assertEqual(open_count(db, phone), 1)
            self.assertFalse(get_ticket(db, "T510")["multiple"])
    
        def test_no_order(self):
            db = self.database()
            db.execute("INSERT INTO customers VALUES ('0000000000','Test')")
            db.execute("UPDATE tickets SET customer_phone='0000000000' WHERE ticket_id='T501'")
            self.assertIsNone(get_ticket(db, "T501")["latest_order"])
            self.assertIn("order ID", suggested_reply(None))
    
        def test_delays(self):
            order = dict(status="shipped", shipped_at="2026-12-08T00:00:00")
            self.assertFalse(delayed(order, REFERENCE))
            self.assertTrue(delayed(order, REFERENCE + timedelta(seconds=1)))
            for status in ("delivered", "returned", "packed"):
                order["status"] = status
                self.assertFalse(delayed(order, REFERENCE + timedelta(days=10)))
    
        def test_templates(self):
            db = self.database()
            for oid, phrase in [("DB10231", "Delhivery (AWB DL883201)"),
                                ("DB10232", "marked delivered"), ("DB10233", "awaiting shipment"),
                                ("DB10234", "refund options")]:
                order = next(o for o in search_orders(db, oid) if o["order_id"] == oid)
                reply = suggested_reply(order)
                self.assertIn(phrase, reply)
                self.assertIn(oid, reply)
                self.assertNotIn("delay", reply)
                if oid == "DB10233":
                    self.assertNotIn("AWB", reply)
            info = get_ticket(db, "T510", REFERENCE)
            self.assertIn("delay", suggested_reply(info["latest_order"], info["delayed"]))
    
        @patch("builtins.print")
        def test_cli(self, output):
            with patch("builtins.input", side_effect=["1", "dl883201", "2", "3",
                                                     "T501", "Edited", "q", " "]):
                run(self.database())
                output.assert_any_call("Final draft (not sent):", "Edited")
                self.assertEqual(edit_draft("Original"), "Original")

## Activity

    $ .venv\Scripts\python.exe -m unittest discover -s tests
    ..................................................................
    ----------------------------------------------------------------------
    Ran 66 tests in 7.931s
    
    OK
    Archiving previous outputs in C:\Users\Khushi\AppData\Local\Temp\tmpy_d2iycd\eval\archive\20261215T101830903958Z
    ✓ • 10.98s

## Assistant

All 66 tests passed, including 16 new Part C tests. I’ll rerun setup against the generated demo files, exercise the CLI with sample tickets, and check the final Git status and diff.

## Activity

    $ .venv\Scripts\python.exe -m scripts.generate_order_data
        .venv\Scripts\python.exe -m scripts.init_database
        @'
        1
        DL883201
        3
        T501
        
        3
        T502
        
        3
        T510
        
        3
        T504
        Revised draft
        q
        '@ | .venv\Scripts\python.exe support_tool.py
        git status --short -uall
        git diff --stat
        git diff --cached --stat
        git diff --check
    Synthetic demo CSVs ready in C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\data
    Demo database ready: C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system\data\support.sqlite3
    Daily Brew | Synthetic demo | Drafts only
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > Phone, order ID or AWB: Asha R 9876500011 | Open tickets 1
    Latest DB10233 | 2026-11-25T09:05:00 | packed | Instant Coffee x3 | INR 747 | PIN 560034
    Earlier DB10231 | 2026-11-20T10:12:00 | shipped | Cold Brew 6-pack x1 | INR 540 | PIN 560034
      Courier Delhivery | AWB DL883201
      Shipment date unknown. Delay unavailable.
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > Ticket ID:
     T501 open 2026-11-26T11:00:00 whatsapp where is my order??
    Asha R 9876500011 | Open tickets 1
    Latest DB10233 | 2026-11-25T09:05:00 | packed | Instant Coffee x3 | INR 747 | PIN 560034
    Suggested reply: Hi Asha R! Order DB10233 is packed and awaiting shipment.
    Enter revised reply or press Enter to keep it: Final draft (not sent): Hi Asha R! Order DB10233 is packed and awaiting shipment.
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > Ticket ID:
     T502 open 2026-11-26T12:30:00 email I never got my coffee, refund please
    Meera S 9876500033 | Open tickets 1
    Latest DB10234 | 2026-11-18T18:22:00 | returned | Cold Brew 6-pack x1 | INR 540 | PIN 110017
      Courier Delhivery | AWB DL883355
    Suggested reply: Hi Meera S! Order DB10234 is marked returned. We're sorry for the inconvenience. We can help check the return reason and refund options.
    Enter revised reply or press Enter to keep it: Final draft (not sent): Hi Meera S! Order DB10234 is marked returned. We're sorry for the inconvenience. We can help check the return reason and refund options.
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > Ticket ID:
     T510 open 2026-12-14T23:34:00 email Can you check my tracking?
    Nila A 9000000010 | Open tickets 2 ALERT: Multiple open tickets
    Latest DB10642 | 2026-12-07T04:01:00 | shipped | Beans 250g x3 | INR 1197 | PIN 700019
      Courier Delhivery | AWB DL510407
      Shipped 2026-12-07T13:00:00
      ALERT: Shipment overdue (>7 days)
    Suggested reply: Hi Nila A! Order DB10642 has shipped via Delhivery (AWB DL510407). Sorry for the delay. We can help check the shipment.
    Enter revised reply or press Enter to keep it: Final draft (not sent): Hi Nila A! Order DB10642 has shipped via Delhivery (AWB DL510407). Sorry for the delay. We can help check the shipment.
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > Ticket ID:
     T504 open 2026-12-14T23:21:00 whatsapp Marked delivered but I can't find it.
    Aman A 9000000002 | Open tickets 1
    Latest DB10237 | 2026-11-28T04:55:00 | delivered | Beans 250g x3 | INR 1197 | PIN 400050
      Courier BlueDart | AWB BD510002
      Shipped 2026-11-28T12:00:00
    Suggested reply: Hi Aman A! Order DB10237 is marked delivered. If you haven't received it, please check with your household or reception. We can help investigate if it's still missing.
    Enter revised reply or press Enter to keep it: Final draft (not sent): Revised draft
    
    1 Search orders | 2 Open tickets | 3 Ticket & draft | Q Quit > ?? data/orders.csv
    ?? data/shipment_dates.csv
    ?? data/tickets.csv
    ?? scripts/generate_order_data.py
    ?? scripts/init_database.py
    ?? services/database.py
    ?? services/order_service.py
    ?? services/reply_service.py
    ?? services/ticket_service.py
    ?? support_tool.py
    ?? tests/test_support.py
    ✓ • 4.49s

## Assistant

# Part C — Order Support Management System

**Implementation completed successfully.** The offline SQLite support tool is functional, and all 66 automated tests passed.

- Exactly 1,000 orders generated.
- All four original orders and both original tickets preserved.
- Indexed search, ticket management, editable suggested replies and alerts implemented.
- No additional dependencies installed.
- No API calls or expenditure.
- Existing Brew Buddy implementation and evaluation artifacts remain unchanged.

## 1. Implementation summary

The implementation separates database operations, business logic and the command-line interface so the services can be reused in a future Streamlit application.

| Component | Responsibility |
|---|---|
| `generate_order_data.py` | Reproducible synthetic data generation |
| `init_database.py` | SQLite initialization and CSV import |
| `database.py` | Connections, schema, validation and transactions |
| `order_service.py` | Customer search, order history and shipment alerts |
| `ticket_service.py` | Open tickets, latest orders and ticket alerts |
| `reply_service.py` | Deterministic suggested replies |
| `support_tool.py` | Interactive support-agent interface |

All Part C functionality uses the Python standard library.

## 2. Files created

```text
daily-brew-support-system/
├── data/
│   ├── orders.csv
│   ├── tickets.csv
│   ├── shipment_dates.csv
│   └── support.sqlite3
├── scripts/
│   ├── generate_order_data.py
│   └── init_database.py
├── services/
│   ├── database.py
│   ├── order_service.py
│   ├── ticket_service.py
│   └── reply_service.py
├── tests/
│   └── test_support.py
└── support_tool.py
```

**12 files created**, including the locally generated SQLite database. The existing `.gitignore` already excludes SQLite databases.

No existing tracked files were modified.

## 3. Actual generated dataset

The following counts were obtained from the initialized SQLite database.

### Dataset overview

| Metric | Actual count |
|---|---:|
| Total orders | **1,000** |
| Original sample orders | 4 |
| Additional synthetic orders | 996 |
| Unique customers | 303 |
| Total support tickets | 242 |
| Open tickets | 182 |
| Closed tickets | 60 |
| Customers with multiple open tickets | 30 |
| Delayed shipments at generation reference | 56 |

### Orders by status

| Status | Orders |
|---|---:|
| Packed | 84 |
| Shipped | 163 |
| Delivered | 683 |
| Returned | 70 |
| **Total** | **1,000** |

### Generation decisions

- Fixed random seed of `10231`.
- Default reference date of `2026-12-15T00:00:00` IST.
- Synthetic names, phone numbers, orders and tickets.
- Consistent customer identities across repeated orders.
- Unique order IDs and non-empty AWBs.
- Realistic Indian city PIN codes.
- Separate shipment timestamps.
- Both customers with tickets and customers without tickets.

Product prices follow the existing knowledge base.

| Product | Unit price |
|---|---:|
| Cold Brew 6-pack | ₹540 |
| Beans 250g | ₹399 |
| Instant Coffee | ₹249 |

Generated totals include the ₹49 standard shipping charge when the subtotal is below ₹499, following the existing KB shipping policy.

## 4. SQLite database design

Database location is `data/support.sqlite3`.

### Tables

| Table | Primary key | Purpose |
|---|---|---|
| `customers` | `customer_phone` | Customer identity |
| `orders` | `order_id` | Order details and shipment timestamps |
| `tickets` | `ticket_id` | Customer support requests |

### Relationships

```text
customers
    │
    ├── 1 : many ── orders
    │
    └── 1 : many ── tickets
```

The database enforces foreign keys, supported statuses, unique identifiers, positive order totals and shipment timestamp consistency.

Phone numbers, PIN codes, order IDs and AWBs remain text values.

### Indexes

| Index | Columns | Purpose |
|---|---|---|
| Customer primary key | `customer_phone` | Phone lookup |
| Order primary key | `order_id` | Order lookup |
| AWB unique constraint | `awb` | Tracking lookup |
| Ticket primary key | `ticket_id` | Ticket lookup |
| `history` | `customer_phone, created_at DESC, order_id DESC` | Newest-first order history |
| `ticket_status` | `status, customer_phone, ticket_id` | Open-ticket filtering and counting |

SQLite automatically creates the indexes required by primary keys and unique constraints.

### Import safety

- Imports execute inside a transaction.
- Invalid imports roll back.
- Foreign-key enforcement is enabled on connections.
- Existing unrelated databases are protected using a demo database identifier.
- Repeated initialization refreshes the recognized demo database.
- Normal application connections are read-only.
- Existing CSV files with differing contents are protected against accidental replacement.

## 5. Search verification

All three search methods were executed successfully.

| Search type | Input | Matched customer | Returned orders |
|---|---|---|---|
| Phone | `9876500011` | Asha R | DB10233, DB10231 |
| Order ID | `DB10231` | Asha R | DB10233, DB10231 |
| AWB | `DL883201` | Asha R | DB10233, DB10231 |

Actual CLI output from the AWB search included the following information.

```text
Asha R 9876500011 | Open tickets 1

Latest DB10233
2026-11-25T09:05:00
packed | Instant Coffee x3 | INR 747

Earlier DB10231
2026-11-20T10:12:00
shipped | Cold Brew 6-pack x1 | INR 540
Courier Delhivery | AWB DL883201
Shipment date unknown. Delay unavailable.
```

The search resolves the customer before retrieving their complete order history.

Orders are sorted using:

```sql
ORDER BY created_at DESC, order_id DESC
```

The secondary ordering provides deterministic results when timestamps match.

## 6. Original sample verification

Automated tests compared every original sample field with the supplied values.

| Order | Customer | Status | Verification |
|---|---|---|---|
| DB10231 | Asha R | Shipped | Preserved |
| DB10232 | Rohit K | Delivered | Preserved |
| DB10233 | Asha R | Packed | Preserved |
| DB10234 | Meera S | Returned | Preserved |

| Ticket | Customer | Latest order | Verification |
|---|---|---|---|
| T501 | Asha R | DB10233 — Packed | Preserved |
| T502 | Meera S | DB10234 — Returned | Preserved |

The original CSV headers and sample rows are retained. Generated customers use separate phone numbers, preserving the original latest-order demonstrations.

## 7. Shipment timestamps and alerts

### Shipment timestamp handling

The original orders CSV schema remains unchanged.

Shipment timestamps are stored separately in `data/shipment_dates.csv`.

```csv
order_id,shipped_at
```

These timestamps are imported into the SQLite `orders.shipped_at` column.

Implementation rules:

- Packed orders have no shipment timestamp.
- Generated shipped, delivered and returned orders have shipment timestamps.
- Shipment timestamps cannot precede order creation.
- Generated timestamps cannot exceed the generation reference date.
- All four original sample orders retain unknown shipment timestamps.
- Order creation time is never substituted for shipment time.

### Delayed shipment alert

The implemented condition is equivalent to:

```python
status == "shipped" and (
    reference_time - shipped_at > timedelta(days=7)
)
```

| Scenario | Alert |
|---|---|
| Shipped exactly seven days ago | No |
| Shipped seven days and one second ago | Yes |
| Shipped with unknown timestamp | Unknown |
| Packed | No |
| Delivered | No |
| Returned | No |

**56 shipped orders** exceeded seven days at the generation reference date.

### Multiple open tickets

Only tickets with `status = 'open'` are counted. An alert appears when the customer has more than one open ticket.

**30 customers** satisfy this condition.

### Verified example with both alerts

| Field | Actual value |
|---|---|
| Ticket | T510 |
| Customer | Nila A |
| Phone | 9000000010 |
| Latest order | DB10642 |
| Status | Shipped |
| Courier | Delhivery |
| AWB | DL510407 |
| Shipped at | 2026-12-07T13:00:00 |
| Open tickets | 2 |
| Delayed shipment | Yes |
| Multiple open tickets | Yes |

Both alerts appeared during the CLI verification.

## 8. Suggested replies

The following are actual replies generated during CLI testing.

### Packed — T501

> Hi Asha R! Order DB10233 is packed and awaiting shipment.

### Shipped and delayed — T510

> Hi Nila A! Order DB10642 has shipped via Delhivery (AWB DL510407). Sorry for the delay. We can help check the shipment.

### Delivered — T504

> Hi Aman A! Order DB10237 is marked delivered. If you haven't received it, please check with your household or reception. We can help investigate if it's still missing.

### Returned — T502

> Hi Meera S! Order DB10234 is marked returned. We're sorry for the inconvenience. We can help check the return reason and refund options.

### Missing order

> Hi! Please share your order ID or tracking number so we can help.

These templates avoid invented delivery dates, guaranteed refunds, unsupported replacements and false claims about completed actions.

### Editable drafts

The CLI allows an agent to accept or replace a suggested reply.

Actual editing verification produced:

```text
Enter revised reply or press Enter to keep it: Revised draft

Final draft (not sent): Revised draft
```

No messages are transmitted.

## 9. EXPLAIN QUERY PLAN findings

SQLite query plans were inspected against the generated database.

| Operation | Actual query plan finding |
|---|---|
| Phone lookup | `SEARCH customers USING COVERING INDEX sqlite_autoindex_customers_1` |
| Order ID lookup | `SEARCH orders USING INDEX sqlite_autoindex_orders_1` |
| AWB lookup | `SEARCH orders USING INDEX sqlite_autoindex_orders_2` |
| Combined order ID/AWB lookup | `MULTI-INDEX OR` |
| Customer order history | `SEARCH o USING INDEX history` |
| Open-ticket filtering | `SEARCH t USING INDEX ticket_status` |
| Latest-order selection | `SEARCH orders USING COVERING INDEX history` |
| Open-ticket counting | `SEARCH x USING COVERING INDEX ticket_status` |

The inspected searches used indexes. The customer history query also avoided a separate temporary sorting operation.

### Scalability to 100,000 orders

SQLite uses B-tree indexes to locate matching identifiers efficiently.

- **Identifier lookup:** Approximately `O(log n)` to locate a matching indexed identifier.
- **Customer history:** Approximately `O(log n + k)` to locate the customer and retrieve their `k` orders in the required order.
- **Latest order:** The history index supports retrieving the first matching record using `LIMIT 1`.
- **Open tickets:** The composite ticket index supports filtering by status and counting open records for a specific customer.

At approximately 100,000 orders, this design should remain suitable for a small internal support tool with moderate concurrency.

Pagination would become useful for large ticket queues and unusually long order histories. A server-based database such as PostgreSQL could become appropriate with substantial concurrent writes, multiple application servers or centralized remote access requirements.

**No 100,000-order performance benchmark was conducted.** These findings are based on the implemented indexes and inspected SQLite query plans.

## 10. Automated testing

The complete existing and new unittest suite was executed using the existing virtual environment.

| Test category | Result |
|---|---:|
| Existing Part B tests | 50 passed |
| New Part C tests | 16 passed |
| **Total** | **66 passed** |
| Failures | 0 |
| Errors | 0 |

Actual unittest output:

```text
----------------------------------------------------------------------
Ran 66 tests in 7.931s

OK
```

New tests cover:

- Exact dataset size and reproducibility.
- Original sample preservation.
- Unique identifiers and consistent customer identities.
- Product totals and shipment dates.
- Database initialization and repeated initialization.
- Foreign keys and database constraints.
- Transaction rollback and import protection.
- All three search methods.
- Sorting and deterministic tie-breaking.
- Invalid input and SQL injection-style input.
- Ticket filtering and latest-order selection.
- Customers without orders.
- Multiple-ticket alerts.
- Shipment delay boundaries.
- All reply templates and missing-order handling.
- Interactive draft editing.

Part C tests use temporary directories and databases, keeping the official dataset untouched.

## 11. Implementation mistake encountered and corrected

The first database initialization failed because the initial shipment validation constraint incorrectly rejected packed orders with missing shipment timestamps.

The original constraint required both a valid shipment chronology and a non-packed status.

I corrected it by explicitly allowing `NULL` shipment timestamps.

```sql
CHECK (
    shipped_at IS NULL OR
    (shipped_at >= created_at AND status <> 'packed')
)
```

Database initialization subsequently succeeded. Automated tests also verified that assigning a shipment timestamp to a packed order still fails.

This genuine implementation mistake has not been added to `AI_NOTES.md`, in accordance with your restrictions.

## 12. Windows CMD commands

Run the following commands from the project root.

### Navigate to the project

```cmd
cd /d "C:\Users\Khushi\OneDrive\Desktop\GutBasket\daily-brew-support-system"
```

### Activate the virtual environment

```cmd
.venv\Scripts\activate
```

### Generate the synthetic dataset

```cmd
python -m scripts.generate_order_data
```

### Initialize the SQLite database

```cmd
python -m scripts.init_database
```

### Run the support tool

```cmd
python support_tool.py
```

### Run all automated tests

```cmd
python -m unittest discover -s tests
```

### Generate a separate dataset with a custom reference date

```cmd
python -m scripts.generate_order_data --reference 2026-12-20T00:00:00 --directory data\demo_alt
```

The default dataset is protected when existing CSV contents differ.

The generation, initialization, CLI and complete test commands were executed successfully using `.venv\Scripts\python.exe`.

## 13. Manual verification steps

Start the application.

```cmd
python support_tool.py
```

The menu provides:

```text
1 Search orders
2 Open tickets
3 Ticket & draft
Q Quit
```

Recommended verification cases:

| Menu | Input | Expected result |
|---|---|---|
| 1 | `9876500011` | Both Asha orders, newest first |
| 1 | `DB10231` | Same complete order history |
| 1 | `dl883201` | Case-insensitive AWB lookup |
| 1 | `INVALID123` | No matching orders |
| 2 | — | Open tickets with latest orders |
| 3 | `T501` | Packed suggested reply |
| 3 | `T502` | Returned suggested reply |
| 3 | `T504` | Delivered suggested reply |
| 3 | `T510` | Shipped reply and both alerts |
| 3 | `T506` | Multiple open-ticket alert |

Enter a replacement reply and verify that the final draft displays your edited text. Press Enter without entering text to retain the original suggestion.

## 14. Known limitations

- The CLI displays the complete open-ticket list without pagination.
- Generated tickets are concentrated within the final 100 minutes of the demo reference period, limiting historical ticket-distribution realism.
- Suggested replies are deterministic templates and do not interpret arbitrary customer messages.
- Edited drafts are displayed during the session and are not persisted.
- The CLI uses the current IST time for shipment alerts, so delayed-order counts may change after the reference date.
- Original shipment dates remain unavailable.
- The synthetic database represents a fixed snapshot without live courier synchronization.
- The CLI uses the default database path. Alternate generated datasets can be initialized separately through the initialization script.
- No graphical frontend, authentication or actual messaging integration was implemented.

## 15. Final Git working-tree verification

Executed the following Git checks.

```bash
git status --short -uall
git diff --stat
git diff --cached --stat
git diff --check
```

Actual working-tree status:

```text
?? data/orders.csv
?? data/shipment_dates.csv
?? data/tickets.csv
?? scripts/generate_order_data.py
?? scripts/init_database.py
?? services/database.py
?? services/order_service.py
?? services/reply_service.py
?? services/ticket_service.py
?? support_tool.py
?? tests/test_support.py
```

Both tracked and staged diff summaries were empty. `git diff --check` reported no issues.

| Protected component | Status |
|---|---|
| `baseline.py` | Unchanged |
| `optimized.py` | Unchanged |
| Gemini integration | Unchanged |
| Knowledge base | Unchanged |
| Evaluation questions and results | Unchanged |
| Manual scoring and reports | Unchanged |
| `AGENTS.md` | Unchanged |
| `AI_NOTES.md` | Unchanged |
| `README.md` | Unchanged |
| Existing AI logs | Unchanged |
| `requirements.txt` | Unchanged |

No files were committed or pushed.

---

**Part C is complete and ready for developer review.** All 66 automated tests passed, the CLI was verified, and total additional API expenditure was ₹0.
