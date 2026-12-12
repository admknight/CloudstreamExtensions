"""Regression checks for exact, reviewed retirements of dead plugins."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from apply_reviewed_retirements import apply, load_retirements
import source_quality


def plugin(name, url, digest="sha256-" + "a" * 64):
    return {"internalName": name, "name": "[X] " + name, "version": 4,
            "fileSize": 100, "fileHash": digest, "url": url}


def prov(name, url, source="local-pinned-recovery"):
    return {"plugin": name, "sourceId": source, "packageUrl": url}


RECORD = {"plugin": "GDIndex", "sourceId": "local-pinned-recovery", "version": 4,
          "fileSize": 100, "fileHash": "sha256-" + "a" * 64,
          "url": "https://example.invalid/GDIndex.cs3", "reason": "upstream deleted",
          "reviewedBy": "maintainer", "reviewedAt": "2026-12-12"}


class ApplyReviewedRetirementsTests(unittest.TestCase):
    def setUp(self):
        self.plugins = [plugin("GDIndex", RECORD["url"]),
                        plugin("Other", "https://example.invalid/Other.cs3")]
        self.provenance = [prov("GDIndex", RECORD["url"]),
                           prov("Other", "https://example.invalid/Other.cs3", "x")]

    def test_retires_only_exact_gone_identity(self):
        kept, kept_prov, applied, skipped = apply(
            self.plugins, self.provenance, [RECORD], status_of=lambda url: 404)
        self.assertEqual([p["internalName"] for p in kept], ["Other"])
        self.assertEqual([r["plugin"] for r in kept_prov], ["Other"])
        self.assertEqual([a["plugin"] for a in applied], ["GDIndex"])
        self.assertEqual(skipped, [])

    def test_refuses_when_package_still_reachable(self):
        with self.assertRaises(ValueError):
            apply(self.plugins, self.provenance, [RECORD], status_of=lambda url: 200)

    def test_refuses_when_published_record_differs(self):
        changed = copy.deepcopy(self.plugins)
        changed[0]["fileHash"] = "sha256-" + "b" * 64
        with self.assertRaises(ValueError):
            apply(changed, self.provenance, [RECORD], status_of=lambda url: 404)

    def test_already_absent_is_idempotent(self):
        kept, _, applied, skipped = apply(self.plugins[1:], self.provenance[1:], [RECORD],
                                          status_of=lambda url: 404)
        self.assertEqual(len(kept), 1)
        self.assertEqual(applied, [])
        self.assertEqual(skipped, ["GDIndex"])

    def test_checked_in_file_matches_removed_local_pins(self):
        data = json.loads((ROOT / "reviewed_plugin_retirements.json").read_text())
        entries = load_retirements(data)
        names = {e["plugin"] for e in entries}
        self.assertEqual(names, {"Extractors", "GDIndex", "OnlineMoviesHinditProvider"})
        pins = json.loads((ROOT / "local_verified_plugins.json").read_text())
        self.assertFalse(names & {p["internalName"] for p in pins})
        config = json.loads((ROOT / "sources.json").read_text())
        active = {s["id"] for s in config["sources"]}
        self.assertNotIn("shakzz-recovery", active)
        self.assertNotIn("manual-recovery", active)


class SourceQualityUnreachableSourceTests(unittest.TestCase):
    def test_failed_source_without_raw_count_is_scored_not_crashed(self):
        report = {
            "generatedAt": "2026-12-01 00:00:00 UTC", "uniquePlugins": 1,
            "sourceHealth": {"ok": 1, "failed": 1},
            "sourceStatus": [
                {"id": "a", "ok": True, "rawCount": 1, "includedCount": 1,
                 "duplicateSkipped": 0, "packageFailed": 0},
                {"id": "gone", "ok": False, "rawCount": None, "includedCount": 0,
                 "duplicateSkipped": 2, "packageFailed": 0},
            ],
        }
        result = source_quality.analyze(report, [{"sourceId": "a"}])
        self.assertEqual(result["report"]["sourceCount"], 2)

    def test_healthy_source_must_still_report_raw_count(self):
        report = {
            "generatedAt": "2026-12-01 00:00:00 UTC", "uniquePlugins": 1,
            "sourceHealth": {"ok": 1, "failed": 0},
            "sourceStatus": [{"id": "a", "ok": True, "rawCount": None, "includedCount": 1,
                              "duplicateSkipped": 0, "packageFailed": 0}],
        }
        with self.assertRaises(ValueError):
            source_quality.analyze(report, [{"sourceId": "a"}])


if __name__ == "__main__":
    unittest.main()
