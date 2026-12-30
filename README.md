# Open Loop

Follow-ups are easy to lose in chats, meeting notes, and memory. Open Loop gives one person a private queue for the small promises they make to others: what they said, who it is for, when it is due, and whether it is done.

The Streamlit edition runs locally with SQLite. The browser edition is live at https://ashisrout1.github.io/open-loop/ and stores entries in that browser's local storage. It does not upload follow-ups to GitHub or send them to a server. Clearing browser data removes those entries.

## Run the local app

Requires Python 3.10 or newer.

~~~powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
~~~

On macOS or Linux, create and activate the environment with python3 -m venv .venv and source .venv/bin/activate, then install requirements.txt. The SQLite database defaults to ~/.open-loop/open_loop.sqlite3. Set OPEN_LOOP_DB to choose another file.

## Use the browser app

1. Capture the promise and the person it is for. Add a due date and context when useful.
2. Scan open loops for overdue and due-this-week work.
3. Mark a loop done when it is closed.
4. Download a weekly Markdown review for overdue, upcoming, and untouched follow-ups.

The static browser app is in site/index.html. Its data stays in local storage for the current browser profile. It is separate from the local Streamlit SQLite database.

## Deployment

GitHub Actions deploys site/ to GitHub Pages on pushes to main that change the site or deployment workflow. The workflow is .github/workflows/deploy-pages.yml. GitHub Pages must use GitHub Actions as its publishing source.

## Weekly review for the local app

Run the CLI to write ~/.open-loop/weekly-review.md:

~~~powershell
python weekly_review.py
~~~

For automatic local runs, schedule python weekly_review.py weekly with Windows Task Scheduler, or the system scheduler on macOS/Linux. On Windows, use .venv\Scripts\python.exe as the program, the project path followed by weekly_review.py as arguments, and the project folder as “Start in”. The report is regenerated each run and stays on the machine.

## Data and privacy

There is no login, telemetry, or remote API. The local Streamlit database stays on the machine where the app runs. The browser edition stores entries in browser local storage. Keep exported Markdown reviews private because they contain names and promise text.

## Development

~~~powershell
python -m unittest discover -s tests -v
~~~

See AGENTS.md for project conventions and docs/evidence-pack.md for the lifecycle record, capabilities, model record, and verification steps.

## Scope

Open Loop is a personal follow-up queue, not a shared project manager. It supports capture, due-date status, completion, completed-item viewing, and weekly review. It has no synchronization or notifications beyond the scheduled local report.
