import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from trusted_upstream_candidates import promote
from upgrade_waiting_period import OLD_SCHEMA, SCHEMA, WaitingPeriod, load_state, waiting_hours
from verify_candidate_integrity import gate
from test_trusted_upstream_candidates import (
    PIN, POLICY, SHA, SOURCES, URL, package, provenance, verify)

START = datetime(2026, 12, 25, tzinfo=timezone.utc)


def pin(commit):
    return PIN.replace(SHA, commit)


def run(records, hours_later, new=None, *, blocked=None, limit=75, commit=SHA, history=None,
        published=1, broken=()):
    """One daily build. `history` maps publisher commits to the item listed there."""
    new = new or package()
    listed = {**(history or {}), commit: new}
    waiting = WaitingPeriod(records, 48, blocked, START + timedelta(hours=hours_later), limit)
    plugins, origins, approvals, report = promote(
        [new], [package(version=published)], [provenance()], [provenance()], SOURCES, POLICY,
        resolve=lambda *a: commit, fetch_index=lambda url: [listed[url.split("/")[5]]],
        waiting=waiting,
        checker=lambda p: {"status": "error"} if p["url"] in broken else {
            "status": "hash_verified", "actualFileSize": p["fileSize"],
            "actualFileHash": p["fileHash"]})
    return plugins, origins, approvals, report, waiting.current


def versions(state):
    return sorted(row["version"] for row in state.get("demo", []))


class WaitingPeriodTests(unittest.TestCase):
    def test_new_version_is_held_and_gate_blocks_it(self):
        plugins, origins, approvals, report, state = run({}, 0)
        self.assertEqual((plugins[0]["url"], approvals), (URL, []))
        self.assertEqual(report["held"][0]["reason"], "waiting until 2026-12-27 00:00 UTC")
        self.assertEqual(state["demo"][0]["firstSeen"], "2026-12-25T00:00:00Z")
        self.assertEqual(state["demo"][0]["commit"], SHA)
        self.assertFalse(gate(plugins, [package(version=1, content=b"old")], origins, [provenance()],
                              approvals, checker=verify, workers=1)["passed"])

    def test_unchanged_version_is_released_only_after_the_period(self):
        state = run({}, 0)[4]
        self.assertFalse(run(state, 47.9)[2])
        plugins, _, approvals, report, _ = run(state, 48)
        self.assertEqual((plugins[0]["url"], len(approvals)), (PIN, 1))
        self.assertEqual(report["held"], [])

    def test_daily_releases_no_longer_starve_the_plugin(self):
        state, history, published = {}, {}, 1
        behind = []
        for day in range(8):
            new, commit = package(version=10 + day, content=b"day%d" % day), f"{day:x}" * 40
            plugins, _, approvals, report, state = run(
                state, day * 24, new, commit=commit, history=history, published=published)
            history[commit] = new
            if approvals:
                published = plugins[0]["version"]
                self.assertEqual(plugins[0]["url"], pin(f"{day - 2:x}" * 40))
                self.assertEqual(plugins[0]["fileHash"], package(content=b"day%d" % (day - 2))["fileHash"])
                behind.append(10 + day - published)
        self.assertEqual(behind, [2] * 6)
        self.assertLessEqual(len(state["demo"]), 4)

    def test_superseded_release_passes_the_gate_and_is_reported(self):
        old, new = package(content=b"two"), package(version=3, content=b"three")
        state = run({}, 0, old, commit="a" * 40)[4]
        state = run(state, 24, new)[4]
        plugins, origins, approvals, report, _ = run(state, 48, new, history={"a" * 40: old})
        self.assertEqual((plugins[0]["version"], plugins[0]["url"]), (2, pin("a" * 40)))
        self.assertEqual(origins[0]["packageUrl"], pin("a" * 40))
        self.assertEqual(report["releasedBehindPublisher"],
                         [{"plugin": "demo", "version": 2, "publisherVersion": 3}])
        bytes_ok = lambda p: {"status": "hash_verified", "actualFileSize": 3, "actualFileHash": old["fileHash"]}
        self.assertTrue(gate(plugins, [package(version=1, content=b"old")], origins, [provenance()],
                             approvals, checker=bytes_ok, workers=1)["passed"])

    def test_superseded_release_must_match_what_was_recorded(self):
        old, new = package(content=b"two"), package(version=3, content=b"three")
        state = run({}, 0, old, commit="a" * 40)[4]
        for listed, broken in ((package(content=b"swapped"), ()), (package(version=1), ()),
                               (package(content=b"two", status=0), ()), (old, (pin("a" * 40),))):
            with self.subTest(listed):
                plugins, _, approvals, report, after = run(
                    state, 48, new, history={"a" * 40: listed}, broken=broken)
                self.assertEqual((approvals, plugins[0]), ([], new))
                self.assertEqual(len(report["skipped"]), 1)
                self.assertEqual(versions(after), [2, 3])

    def test_an_unavailable_newest_falls_back_to_the_one_before(self):
        a, b, c = (package(version=v, content=b"v%d" % v) for v in (2, 3, 4))
        state = run({}, 0, a, commit="a" * 40)[4]
        state = run(state, 1, b, commit="b" * 40, history={"a" * 40: a})[4]
        plugins, _, approvals, _, _ = run(state, 72, c, history={"a" * 40: a, "b" * 40: b},
                                          broken=(pin("b" * 40),))
        self.assertEqual((len(approvals), plugins[0]["version"]), (1, 2))

    def test_version_replaced_before_its_commit_was_known_is_not_released(self):
        state = run({}, 0)[4]
        state["demo"][0]["commit"] = None
        self.assertFalse(run(state, 72, package(version=3))[2])

    def test_publisher_going_back_a_version_forgets_the_withdrawn_one(self):
        state = run({}, 0, package(version=3))[4]
        state = run(state, 24, package(version=2))[4]
        self.assertEqual(versions(state), [2])

    def test_same_version_with_different_bytes_restarts_the_clock(self):
        state = run({}, 0)[4]
        self.assertFalse(run(state, 72, package(content=b"swapped"))[2])

    def test_withdrawn_version_is_forgotten(self):
        state = run({}, 0)[4]
        state = run(state, 24, package(version=1, content=b"old"))[4]
        self.assertEqual(versions(state), [])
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
            row = waiting.current["demo"][0]
            for bad in ([], {"schema": "x", "waiting": []},
                        {"schema": SCHEMA, "waiting": [row, row]},
                        {"schema": SCHEMA, "waiting": [dict(row, firstSeen="2026-12-25")]},
                        {"schema": SCHEMA, "waiting": [dict(row, commit="main")]},
                        {"schema": SCHEMA, "waiting": [dict(row, version="2")]}):
                path.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    load_state(path)

    def test_clocks_from_the_old_format_keep_running(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            path.write_text(json.dumps({"schema": OLD_SCHEMA, "hours": 48, "waiting": [{
                "plugin": "demo", "sourceId": "example", "version": 2, "fileHash": package()["fileHash"],
                "firstSeen": "2026-12-25T00:00:00Z", "restarts": 4}]}))
            state = load_state(path)
        self.assertEqual(run(state, 24)[4]["demo"][0]["commit"], SHA)
        self.assertTrue(run(state, 48)[2])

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
