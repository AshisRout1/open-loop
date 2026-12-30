# Open Loop project guidance

## Project goal

Open Loop is a local-first follow-up tracker. It helps one person capture a promise to another person, keep a due date visible, and review old open loops. The product must remain usable without an account, network connection, or external service.

## Architecture

- `open_loop.py` owns SQLite persistence and pure follow-up rules. Keep its functions usable without Streamlit.
- `streamlit_app.py` is the UI and must remain a thin layer over the domain module.
- `weekly_review.py` creates a Markdown weekly review from the local database. Do not add unattended network calls.
- User data defaults to `~/.open-loop/open_loop.sqlite3`; `OPEN_LOOP_DB` may override it for tests or alternate local storage.
- Never commit real follow-up data, credentials, or a user's database.

## Engineering rules

- Prefer Python standard-library code for storage, dates, CLI behavior, and tests.
- Preserve parameterized SQLite queries and validate input at the domain boundary.
- Keep tests deterministic by passing a temporary database and fixed dates.
- Use accessible, labeled native Streamlit widgets. Avoid custom HTML and CSS.
- Keep setup runnable on Windows, macOS, and Linux with `python -m venv`, pip, and Streamlit.

## Verification

- Run `python -m unittest discover -s tests -v` for the domain and persistence suite.
- Run `streamlit run streamlit_app.py` to launch the app.
- Run `python weekly_review.py --db <path> --output <path>` to verify a scheduled digest without touching a real user database.

## Lifecycle evidence

Maintain `docs/evidence-pack.md` as a dated account of the Understand, Plan, Build, Test, Review, Document, Ship, and Automate stages. Record actual capabilities and model information; never claim a model or hosted deployment that was not used.
