from datetime import date, timedelta
from pathlib import Path
import os

import streamlit as st

from open_loop import add_follow_up, complete_follow_up, due_state, list_follow_ups


st.set_page_config(page_title="Open Loop", page_icon=":material/loop:", layout="wide")
st.title("Open Loop")
st.caption("A quiet place for the things you said you’d do.")
db_path = Path(os.environ.get("OPEN_LOOP_DB", Path.home() / ".open-loop" / "open_loop.sqlite3"))
today = date.today()
items = list_follow_ups(db_path)
overdue_count = sum(bool(i.due_date and i.due_date < today) for i in items)
due_soon_count = sum(bool(i.due_date and today <= i.due_date <= today + timedelta(days=7)) for i in items)

left, middle, right = st.columns(3)
left.metric("Open loops", len(items))
middle.metric("Overdue", overdue_count)
right.metric("Due this week", due_soon_count)

with st.expander("Capture a follow-up", expanded=not items):
    with st.form("capture", clear_on_submit=True):
        promise = st.text_input("What did you say you’d do?", placeholder="Send Maya the revised outline")
        person = st.text_input("Who is it for?", placeholder="Maya")
        due = st.date_input("Due date (optional)", value=None, min_value=today)
        notes = st.text_area("Context (optional)", height=80)
        submitted = st.form_submit_button("Save follow-up", type="primary", icon=":material/add:")
    if submitted:
        try:
            add_follow_up(promise, person, due, notes, db_path)
            st.success("Follow-up saved.")
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))

st.subheader("Your open loops")
if not items:
    st.info("Nothing is slipping through. Capture a follow-up above when one appears.")
else:
    for item in items:
        with st.container(border=True):
            row, action = st.columns([5, 1], vertical_alignment="center")
            with row:
                st.markdown(f"**{item.promise}**")
                details = f"For {item.person} · {due_state(item, today)}"
                if item.notes:
                    details += f" · {item.notes}"
                st.caption(details)
            if action.button("Mark done", key=f"done_{item.id}", icon=":material/check:"):
                complete_follow_up(item.id, db_path)
                st.rerun()

with st.sidebar:
    st.subheader("Weekly review")
    st.write("The command line digest groups overdue, upcoming, and untouched follow-ups.")
    st.code("python weekly_review.py", language="powershell")
    if st.checkbox("Show completed follow-ups"):
        st.dataframe(
            [{"Promise": i.promise, "For": i.person, "Due": str(i.due_date or "—"), "Status": i.status.title()}
             for i in list_follow_ups(db_path, include_done=True) if i.status == "done"],
            hide_index=True,
            alt="Completed follow-ups with their owner and due date",
        )
