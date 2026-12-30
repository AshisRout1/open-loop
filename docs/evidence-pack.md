# Codex evidence pack: Open Loop

Build record for the solo project challenge. This file records the work completed in this repository and the verification that can be reproduced locally.

## Project and problem

Open Loop addresses the annoying gap between saying “I’ll send that” and remembering to do it. The intended user is one person with personal follow-ups scattered across chats, meeting notes, and memory. The project keeps each promise, recipient, due date, and note in a local queue and makes old work visible in a weekly review.

## Lifecycle stages

| Stage | Work and resulting artifact |
|---|---|
| Understand | Defined the problem as personal promises getting lost across communication tools. Chose a local-first, no-account scope to keep capture fast and data private. |
| Plan | Chose a small Streamlit UI, a standard-library SQLite domain module, a standalone Markdown digest CLI, and deterministic unittest coverage. Wrote the boundaries in AGENTS.md. |
| Build | Added follow-up persistence and validation in open_loop.py, the capture and review interface in streamlit_app.py, and weekly_review.py for automation. |
| Test | Added tests for capture, validation, past dates, idempotent completion, due status, and digest grouping in tests/test_open_loop.py. Run with python -m unittest discover -s tests -v. |
| Review | Reviewed privacy boundaries, SQL parameter binding, deterministic date handling in the domain tests, empty queue behavior, and accessibility labels. The app has no external service calls. |
| Document | Added setup, use, data location, scheduler instructions, project conventions, and this evidence record. |
| Ship | Published the source at https://github.com/AshisRout1/open-loop. Launch locally with streamlit run streamlit_app.py. |
| Automate | The CLI regenerates the weekly Markdown review. README documents a Windows Task Scheduler setup and a macOS/Linux scheduler command. Automation is opt-in and runs against the local database. |

## Codex capabilities used

- Workspace inspection and project scaffolding.
- Streamlit development guidance for current installed-version APIs, accessible widgets, forms, and AppTest recommendations.
- Python code authoring for SQLite persistence, the UI, a CLI, and unittest tests.
- Local test and runtime verification.
- Git repository and commit history preparation.

## Models and effort

- Model: GPT-6 (Codex runtime for this session).
- Reasoning effort: The session does not expose a reliable effort label to the project author; not recorded rather than guessed.
- Delegation: Built individually in this session; no subagents were used.

## Verification record

Run these commands from the repository root:

    python -m unittest discover -s tests -v
    python weekly_review.py --db ./work/sample.sqlite3 --output ./work/weekly-review.md
    streamlit run streamlit_app.py

The first command checks domain behavior and SQLite persistence. The second checks the standalone report writer with an isolated path. The third starts the interactive app. No real personal data is needed for these checks.

## Release status

The source is published at https://github.com/AshisRout1/open-loop. The app is a runnable local release; this project does not claim a hosted live URL. Follow the setup instructions in README.md.
