"""Write a weekly Markdown review to the user's Open Loop folder."""
from datetime import date
import argparse
import os
from pathlib import Path

from open_loop import DEFAULT_DB, list_follow_ups, weekly_digest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path(os.environ.get("OPEN_LOOP_DB", DEFAULT_DB)))
    parser.add_argument("--output", type=Path, help="Output file (default: beside the database)")
    args = parser.parse_args()
    output = args.output or args.db.parent / "weekly-review.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(weekly_digest(list_follow_ups(args.db), date.today()), encoding="utf-8")
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
