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