# Open Loop

Follow-ups are easy to lose in chats, meeting notes, and memory. **Open Loop** gives a solo operator one private queue for the small promises they make to other people: what they said, who it is for, when it is due, and whether it is done.

It runs locally, stores data in SQLite, and works offline. The weekly review command turns the queue into a Markdown digest with overdue, upcoming, and untouched items.

## Run it

Requires Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

On macOS or Linux, use `python3 -m venv .venv`, `source .venv/bin/activate`, and `python -m pip install -r requirements.txt`.

Open the local URL printed by Streamlit. Your database is created at `~/.open-loop/open_loop.sqlite3`. Set `OPEN_LOOP_DB` to use another file; for example, ` $env:OPEN_LOOP_DB="$PWD\work\demo.sqlite3" ` in PowerShell before launching the app. This also makes it easy to back up or keep a separate work/personal queue.

## Use it

1. Capture the promise and the person it is for. Add a due date and a short note when useful.
2. Scan the queue for overdue or due-this-week work.
3. Mark a loop done when you close it.
4. Generate a weekly review from a terminal:

```powershell
python weekly_review.py
```

The report is written to `~/.open-loop/weekly-review.md`. To choose explicit files:

```powershell
python weekly_review.py --db "$env:USERPROFILE\.open-loop\open_loop.sqlite3" --output "$env:USERPROFILE\.open-loop\weekly-review.md"
```

### Schedule the review on Windows

After installing dependencies in `.venv`, create a weekly task in Task Scheduler. Use **Create Basic Task**, set a weekly trigger, and set the action to start a program:

- Program: `<project>\.venv\Scripts\python.exe`
- Arguments: `<project>\weekly_review.py`
- Start in: `<project>`

The report is regenerated on each run and can be opened during your weekly planning block. On macOS/Linux, schedule `python /path/to/project/weekly_review.py` with the system scheduler of your choice. The task uses your local database and does not transmit its contents.

## Data and privacy

There is no login, telemetry, or remote API. The database stays on the machine where the app runs. Back up the SQLite file if the follow-up history matters. The weekly review includes names and promise text, so keep the generated Markdown file private too.

## Development

```powershell
python -m unittest discover -s tests -v
```

See [AGENTS.md](AGENTS.md) for project conventions and [the Codex evidence pack](docs/evidence-pack.md) for the lifecycle record.

## Scope

Open Loop is intentionally a personal follow-up queue, not a shared project manager. It currently supports capture, due-date status, completion, completed-item viewing, and a weekly review digest. It has no synchronization or notifications beyond the scheduled report.
