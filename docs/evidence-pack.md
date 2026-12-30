# Codex evidence pack: Open Loop

Build record for the solo project challenge.

## Project and problem

Open Loop addresses the gap between promising to follow up and remembering to do it. It gives one person a private queue for promises, recipients, due dates, and notes. The local Streamlit edition uses SQLite. The browser edition uses only browser local storage.

## Lifecycle stages

| Stage | Work and artifact |
|---|---|
| Understand | Defined personal follow-ups getting lost across chats, notes, and memory as the problem. Chose a private, no-account scope. |
| Plan | Chose Streamlit, SQLite, a standalone digest CLI, deterministic unittest coverage, and the boundaries in AGENTS.md. |
| Build | Implemented follow-up persistence and validation, the capture and review UI, a weekly digest CLI, and a static browser edition. |
| Test | Added tests for capture, validation, past dates, completion, due status, and digest grouping. All six tests pass with python -m unittest discover -s tests -v. The static script passes node --check. |
| Review | Reviewed data boundaries, parameterized SQL, input validation, empty queue behavior, and accessible labels. No external services receive follow-up data. |
| Document | Added setup, usage, privacy, deployment, scheduler, and project guidance. |
| Ship | Public source: https://github.com/AshisRout1/open-loop. Browser app: https://ashisrout1.github.io/open-loop/. Local Streamlit setup is in README.md. |
| Automate | GitHub Actions deploys site/ to Pages when site files or the workflow change on main. weekly_review.py creates a local Markdown review; README.md describes local scheduling. |

## Codex capabilities used

- Workspace inspection and scaffolding.
- Streamlit skill guidance for accessible native widgets and current API patterns.
- Python, JavaScript, HTML, and GitHub Actions authoring.
- Local test and syntax checks.
- GitHub repository setup, source publishing, and Pages configuration.

## Models and effort

- Model: GPT-6 (Codex runtime for this session).
- Reasoning effort: Not exposed by this session; not guessed.
- Delegation: Built individually; no subagents were used.

## Verification

Run from the repository root:

    python -m unittest discover -s tests -v
    python weekly_review.py --db ./work/sample.sqlite3 --output ./work/weekly-review.md
    streamlit run streamlit_app.py

The browser edition is served from site/index.html. It stores items in the current browser profile and does not send them to a server.

## Release status

The browser edition is hosted at https://ashisrout1.github.io/open-loop/. GitHub Actions publishes it from the site/ directory. The Streamlit edition is a runnable local release.
