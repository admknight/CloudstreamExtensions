import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from trusted_upstream_candidates import promote
from upgrade_waiting_period import SCHEMA, WaitingPeriod, load_state, waiting_hours
from verify_candidate_integrity import gate
from test_trusted_upstream_candidates import (
    PIN, POLICY, SHA, SOURCES, URL, package, provenance, verify)

START = datetime(2026, 12, 25, tzinfo=timezone.utc)


def run(records, hours_later, new=None, *, blocked=None, limit=75):
    new = new or package()
    waiting = WaitingPeriod(records, 48, blocked, START + timedelta(hours=hours_later), limit)
    plugins, origins, approvals, report = promote(
        [new], [package(version=1)], [provenance()], [provenance()], SOURCES, POLICY,
        resolve=lambda *a: SHA, fetch_index=lambda *a: [new], waiting=waiting,
        checker=lambda p: {"status": "hash_verified", "actualFileSize": p["fileSize"],
                           "actualFileHash": p["fileHash"]})
    state = {r["plugin"]: r for r in waiting.state()["waiting"]}
    return plugins, origins, approvals, report, state


class WaitingPeriodTests(unittest.TestCase):
    def test_new_version_is_held_and_gate_blocks_it(self):
        plugins, origins, approvals, report, state = run({}, 0)
        self.assertEqual((plugins[0]["url"], approvals), (URL, []))
        self.assertEqual(report["held"][0]["reason"], "waiting until 2026-12-27 00:00 UTC")
        self.assertEqual(state["demo"]["firstSeen"], "2026-12-25T00:00:00Z")
        self.assertFalse(gate(plugins, [package(version=1, content=b"old")], origins, [provenance()],
                              approvals, checker=verify, workers=1)["passed"])

    def test_unchanged_version_is_released_only_after_the_period(self):
        state = run({}, 0)[4]
        self.assertFalse(run(state, 47.9)[2])
        plugins, _, approvals, report, _ = run(state, 48)
        self.assertEqual((plugins[0]["url"], len(approvals)), (PIN, 1))
        self.assertEqual(report["held"], [])

    def test_newer_version_restarts_the_clock(self):
        state = run({}, 0)[4]
        _, _, approvals, _, state = run(state, 47, package(version=3))
        self.assertFalse(approvals)
        self.assertEqual((state["demo"]["version"], state["demo"]["restarts"]), (3, 1))
        self.assertFalse(run(state, 49, package(version=3))[2])
        self.assertTrue(run(state, 95, package(version=3))[2])

    def test_same_version_with_different_bytes_restarts_the_clock(self):
        state = run({}, 0)[4]
        self.assertFalse(run(state, 72, package(content=b"swapped"))[2])

    def test_withdrawn_version_is_forgotten(self):
        state = run({}, 0)[4]
        state = run(state, 24, package(version=1, content=b"old"))[4]
        self.assertEqual(state, {})
        self.assertFalse(run(state, 72)[2])

    def test_future_first_seen_is_never_ready(self):
        state = run({}, 1000)[4]
        self.assertFalse(run(state, 0)[2])

    def test_undone_version_stays_blocked_but_newer_one_can_wait(self):
        state = run({}, 0)[4]
        _, _, approvals, report, _ = run(state, 72, blocked={"demo": 2})
        self.assertFalse(approvals)
        self.assertEqual(report["held"][0]["reason"], "undone by the maintainer")
        state = run({}, 0, package(version=3), blocked={"demo": 2})[4]
        self.assertTrue(run(state, 48, package(version=3), blocked={"demo": 2})[2])

    def test_release_limit_keeps_the_clock(self):
        state = run({}, 0)[4]
        _, _, approvals, _, after = run(state, 72, limit=0)
        self.assertFalse(approvals)
        self.assertEqual(after, state)

    def test_state_round_trip_and_invalid_state_is_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            self.assertEqual(load_state(path), {})
            waiting = WaitingPeriod({}, 48, now=START)
            waiting.hold_reason("demo", "example", package())
            path.write_text(json.dumps(waiting.state()))
            self.assertEqual(load_state(path), waiting.current)
            row = waiting.current["demo"]
            for bad in ([], {"schema": "x", "waiting": []},
                        {"schema": SCHEMA, "waiting": [row, row]},
                        {"schema": SCHEMA, "waiting": [dict(row, firstSeen="2026-12-25")]},
                        {"schema": SCHEMA, "waiting": [dict(row, version="2")]}):
                path.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    load_state(path)

    def test_hours_are_bounded(self):
        self.assertEqual(waiting_hours({}), 48)
        for bad in (0, 23, 721, "48", True, None):
            with self.assertRaises(ValueError):
                waiting_hours({"waitingHours": bad})
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(waiting_hours(json.loads(
            (root / "trusted_upstream_policy.json").read_text(encoding="utf-8"))), 48)


if __name__ == "__main__":
    unittest.main()
