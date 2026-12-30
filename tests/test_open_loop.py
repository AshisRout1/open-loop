import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path

from open_loop import FollowUp, add_follow_up, complete_follow_up, due_state, list_follow_ups, weekly_digest


class OpenLoopTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "test.sqlite3"
        self.today = date(2026, 12, 30)

    def tearDown(self):
        self.temp.cleanup()

    def test_add_and_list_follow_up(self):
        item = add_follow_up(" Send notes ", " Lee ", self.today, "After call", self.db, self.today)
        found = list_follow_ups(self.db)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].id, item.id)
        self.assertEqual(found[0].promise, "Send notes")
        self.assertEqual(found[0].notes, "After call")

    def test_rejects_blank_promise_and_person(self):
        with self.assertRaises(ValueError):
            add_follow_up(" ", "Lee", db_path=self.db)
        with self.assertRaises(ValueError):
            add_follow_up("Send it", " ", db_path=self.db)

    def test_rejects_past_due_date(self):
        with self.assertRaises(ValueError):
            add_follow_up("Send it", "Lee", date(2026, 12, 29), db_path=self.db, today=self.today)

    def test_complete_is_idempotent_and_hidden_from_open_queue(self):
        item = add_follow_up("Send it", "Lee", db_path=self.db)
        self.assertTrue(complete_follow_up(item.id, self.db))
        self.assertFalse(complete_follow_up(item.id, self.db))
        self.assertEqual(list_follow_ups(self.db), [])
        self.assertEqual(list_follow_ups(self.db, include_done=True)[0].status, "done")

    def test_due_state(self):
        item = FollowUp("x", "Send", "Lee", date(2026, 12, 29), "open",
                        datetime(2026, 12, 1), datetime(2026, 12, 1))
        self.assertEqual(due_state(item, self.today), "Overdue by 1d")

    def test_digest_groups_follow_ups(self):
        overdue = FollowUp("a", "Old promise", "Lee", date(2026, 12, 29), "open",
                           datetime(2026, 12, 1), datetime(2026, 12, 1))
        upcoming = FollowUp("b", "Next promise", "Sam", date(2027, 1, 2), "open",
                            datetime(2026, 12, 29), datetime(2026, 12, 29))
        text = weekly_digest([overdue, upcoming], self.today)
        self.assertIn("Old promise", text)
        self.assertIn("Next promise", text)
        self.assertIn("1 overdue", text)
        self.assertIn("Needs a nudge", text)


if __name__ == "__main__":
    unittest.main()
