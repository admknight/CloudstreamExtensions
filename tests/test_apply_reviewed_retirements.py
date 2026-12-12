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
        gone = {e["plugin"] for e in entries if e.get("basis", "package_gone") == "package_gone"}
        self.assertEqual(gone, {"Extractors", "GDIndex", "OnlineMoviesHinditProvider"})
        pins = json.loads((ROOT / "local_verified_plugins.json").read_text())
        self.assertFalse({e["plugin"] for e in entries} & {p["internalName"] for p in pins})
        config = json.loads((ROOT / "sources.json").read_text())
        active = {s["id"] for s in config["sources"]}
        self.assertNotIn("shakzz-recovery", active)
        self.assertNotIn("manual-recovery", active)


UPSTREAM = dict(RECORD, plugin="Senshi", sourceId="raghav", basis="upstream_dropped",
                url="https://example.invalid/Senshi.cs3",
                upstreamIndex="https://example.invalid/raghav/plugins.json")


class UpstreamDroppedRetirementTests(unittest.TestCase):
    def setUp(self):
        self.plugins = [plugin("Senshi", UPSTREAM["url"]),
                        plugin("Other", "https://example.invalid/Other.cs3")]
        self.provenance = [prov("Senshi", UPSTREAM["url"], "raghav"),
                           prov("Other", "https://example.invalid/Other.cs3", "x")]

    def test_retires_when_absent_upstream_even_if_package_downloads(self):
        kept, _, applied, _ = apply(
            self.plugins, self.provenance, [UPSTREAM], status_of=lambda url: 200,
            index_of=lambda url: [{"internalName": "Miruro"}])
        self.assertEqual([p["internalName"] for p in kept], ["Other"])
        self.assertEqual(applied[0]["basis"], "upstream_dropped")

    def test_refuses_when_still_listed_upstream(self):
        with self.assertRaises(ValueError):
            apply(self.plugins, self.provenance, [UPSTREAM],
                  index_of=lambda url: [{"internalName": "Senshi"}])

    def test_refuses_when_upstream_index_empty_or_unusable(self):
        for listed in ([], {}, None):
            with self.assertRaises(ValueError):
                apply(self.plugins, self.provenance, [UPSTREAM], index_of=lambda url, l=listed: l)

    def test_requires_https_upstream_index(self):
        bad = dict(UPSTREAM, upstreamIndex="")
        with self.assertRaises(ValueError):
            load_retirements({"policy": "reviewed_retirement_v1", "retirements": [bad]})

    def test_checked_in_upstream_indexes_match_sources(self):
        data = json.loads((ROOT / "reviewed_plugin_retirements.json").read_text())
        config = json.loads((ROOT / "sources.json").read_text())
        index = {s["id"]: s.get("index") for s in config["sources"]}
        dropped = [e for e in load_retirements(data) if e.get("basis") == "upstream_dropped"]
        self.assertEqual({e["plugin"] for e in dropped},
                         {"StreamedPk", "StreamedProvider", "MPlayerProvider", "Comix",
                          "FullyMaza", "WatchMoviesPk", "DeporTVProvider", "Senshi", "FilmFly"})
        for entry in dropped:
            self.assertEqual(entry["upstreamIndex"], index[entry["sourceId"]])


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
