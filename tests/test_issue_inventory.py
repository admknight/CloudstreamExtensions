"""Truncated issue listings must never create duplicate incidents."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import issue_inventory
from issue_inventory import index_managed, list_issues

MARKER = "<!-- marker -->"


def row(number, title="T", state="OPEN", body=MARKER):
    return {"number": number, "title": title, "state": state, "body": body}


class InventoryTests(unittest.TestCase):
    def test_more_than_a_thousand_issues_are_accepted(self):
        rows = [row(n, title=str(n)) for n in range(1, 1177)]
        listed = list_issues(lambda command: json.dumps(rows), "o/r", "all")
        self.assertEqual(len(index_managed(listed, MARKER)), 1176)

    def test_listing_at_the_requested_limit_fails_closed(self):
        def runner(command):
            limit = int(command[command.index("--limit") + 1])
            return json.dumps([row(n) for n in range(limit)])
        with self.assertRaisesRegex(ValueError, "not a complete list"):
            list_issues(runner, "o/r", "open")

    def test_non_list_response_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "not a complete list"):
            list_issues(lambda command: "{}", "o/r", "open")

    def test_canonical_issue_is_oldest_open(self):
        rows = [row(9), row(5), row(2, state="CLOSED"), row(1, body="manual")]
        self.assertEqual(index_managed(rows, MARKER)["T"]["number"], 5)

    def test_closed_issue_is_used_when_none_is_open(self):
        rows = [row(9, state="CLOSED"), row(5, state="CLOSED")]
        self.assertEqual(index_managed(rows, MARKER)["T"]["number"], 5)


if __name__ == "__main__":
    unittest.main()
