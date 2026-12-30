# Open Loop project guidance

## Project goal

Open Loop helps one person remember follow-up promises. The Streamlit edition is local-first and uses SQLite. The GitHub Pages edition is static and keeps data in the current browser's local storage.

## Architecture

- open_loop.py owns SQLite persistence and pure follow-up rules. Keep its functions usable without Streamlit.
- streamlit_app.py is the local UI and remains a thin layer over the domain module.
- weekly_review.py creates a Markdown weekly review from the local database. Do not add unattended network calls.
- site/index.html is the browser-only Pages edition. Do not send browser follow-up data to a service.
- .github/workflows/deploy-pages.yml publishes only the site/ directory to GitHub Pages.
- User data for the local app defaults to ~/.open-loop/open_loop.sqlite3; OPEN_LOOP_DB may override it.
- Never commit real follow-up data, credentials, or a user's database.

## Engineering rules

- Prefer Python standard-library code for storage, dates, CLI behavior, and tests.
- Preserve parameterized SQLite queries and validate input at the domain boundary.
- Keep tests deterministic by passing a temporary database and fixed dates.
- Use accessible, labeled native Streamlit widgets. Keep the static app responsive and keyboard accessible.
- Keep setup runnable on Windows, macOS, and Linux.

## Verification

- Run python -m unittest discover -s tests -v for domain and persistence coverage.
- Run node --check on the script extracted from site/index.html after browser app changes.
- Run streamlit run streamlit_app.py to launch the local app.
- Run python weekly_review.py --db <path> --output <path> to verify a digest with isolated data.
- For the live edition, verify capture, completion, filtering, and digest download in a browser.

## Lifecycle evidence

Maintain docs/evidence-pack.md as the record for all eight lifecycle stages, capabilities, model information, and verification. State only deployments and checks that were completed.
