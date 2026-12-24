import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from plugin_rollbacks import POLICY, apply, blocked_versions, load_rollbacks, plan

BASE = "https://raw.githubusercontent.com/Example/Extension/"


def snapshot(version, ref=None, source="example"):
    url = BASE + (ref or format(version, "040x")) + "/Demo.cs3"
    return ([{"name": "Demo", "internalName": "Demo", "version": version, "status": 1,
              "fileSize": 10, "fileHash": "sha256-" + format(version, "064x"), "url": url}],
            [{"plugin": "Demo", "sourceId": source, "packageUrl": url}])


def good(item):
    return {"status": "hash_verified", "actualFileSize": item["fileSize"],
            "actualFileHash": item["fileHash"]}


def undo(current, history, **options):
    options = {"checker": good, "today": "2026-12-25", **options}
    return plan(["demo "], "broken", *current, history, options.pop("approvals", []), **options)


class RollbackTests(unittest.TestCase):
    def test_undo_restores_the_exact_previous_entry(self):
        now, old = snapshot(9), snapshot(8)
        records = load_rollbacks({"policy": POLICY, "rollbacks": undo(now, [now, old, snapshot(7)])})
        before = copy.deepcopy(now)
        plugins, provenance, applied = apply(*now, records)
        self.assertEqual((plugins, provenance), old)
        self.assertEqual((applied, now), (["demo"], before))
        self.assertEqual(blocked_versions(records), {"demo": 9})

    def test_apply_is_idempotent_and_leaves_later_versions_alone(self):
        records = {"demo": undo(snapshot(9), [snapshot(8)])[0]}
        for published in (snapshot(8), snapshot(10), snapshot(9, source="other")):
            plugins, provenance, applied = apply(*published, records)
            self.assertEqual((plugins, provenance, applied), (*published, []))

    def test_unverified_or_mutable_versions_are_passed_over(self):
        def check(item):
            return good(item) if item["version"] != 8 else {"status": "error"}
        history = [snapshot(8), snapshot(7, ref="builds"), snapshot(6)]
        self.assertEqual(undo(snapshot(9), history, checker=check)[0]["restore"]["version"], 6)
        with self.assertRaisesRegex(ValueError, "No verified older version"):
            undo(snapshot(9), history[:2], checker=check)

    def test_version_undone_earlier_is_not_restored(self):
        earlier = {"demo": undo(snapshot(9), [snapshot(8)])[0]}
        record = undo(snapshot(10), [snapshot(9), snapshot(8)], earlier=earlier)[0]
        self.assertEqual(record["restore"]["version"], 8)

    def test_other_source_is_not_restored(self):
        with self.assertRaises(ValueError):
            undo(snapshot(9), [snapshot(8, source="other")])

    def test_refuses_unknown_plugin_missing_reason_and_hand_approval(self):
        now = snapshot(9)
        with self.assertRaisesRegex(ValueError, "not in the published catalog"):
            plan(["nope"], "broken", *now, [], [])
        with self.assertRaises(ValueError):
            plan(["demo"], " ", *now, [snapshot(8)], [], checker=good)
        with self.assertRaisesRegex(ValueError, "approved by hand"):
            undo(now, [snapshot(8)], approvals=[{"plugin": "Demo", "version": 9}])

    def test_tampered_records_are_refused(self):
        row = undo(snapshot(9), [snapshot(8)])[0]
        for change in ({"undoneVersion": 8}, {"plugin": "other"}, {"reason": ""},
                       {"sourceId": "other"}, {"restore": dict(row["restore"], url=BASE + "x")}):
            with self.assertRaises(ValueError):
                load_rollbacks({"policy": POLICY, "rollbacks": [dict(row, **change)]})
        with self.assertRaises(ValueError):
            load_rollbacks({"policy": POLICY, "rollbacks": [row, row]})

    def test_committed_file_is_valid(self):
        root = Path(__file__).resolve().parents[1]
        load_rollbacks(json.loads((root / "plugin_rollbacks.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
