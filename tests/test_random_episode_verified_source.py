"""Exact reviewed RandomEpisode pin; do not import the linked CloudSync catalog."""
import copy
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import merge_upstreams as merge
from verify_candidate_integrity import approved, evaluate


class RandomEpisodeSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = next(s for s in merge.SOURCES if s["id"] == "ahandro1-random-episode-reviewed")
        cls.items = merge.fetch_source_plugins(cls.source)
        cls.approvals = [a for a in json.loads((ROOT / "trusted_binary_approvals.json").read_text())
                         if a["sourceId"] == cls.source["id"]]

    def test_exact_admission_and_attribution(self):
        self.assertEqual(len(self.items), 1)
        self.assertEqual(len(self.approvals), 1)
        p = self.items[0]
        self.assertEqual(p["internalName"], "RandomEpisode")
        self.assertEqual(p["version"], 1)
        actual = {"status": "hash_verified", "actualFileHash": p["fileHash"], "actualFileSize": p["fileSize"]}
        self.assertTrue(approved(p, self.source["id"], actual, self.approvals))
        self.assertFalse(approved(dict(p, version=2), self.source["id"], actual, self.approvals))
        self.assertFalse(approved(p, "other-source", actual, self.approvals))
        self.assertEqual(evaluate(None, p, "", self.source["id"], [], actual)[0], "blocked")
        branded = merge.branded_plugin(p, merge.classify_plugin(p, self.source["id"]), self.source["id"])
        self.assertEqual(branded["name"], "[Tools] RandomEpisode")
        self.assertIn("ahandro1", branded["authors"])
        self.assertEqual(branded["repositoryUrl"], self.source["repo"])
        self.assertEqual(branded["status"], p["status"])
        self.assertEqual(branded["url"], p["url"])

    def test_reject_unrecognized_source_or_scope(self):
        for change in ({"localFile": "../sources.json"}, {"localFile": "german_verified_plugins.json"},
                       {"index": "https://example.com/plugins.json"}, {"id": "unknown"},
                       {"include": ["CloudSync"]}, {"repo": "https://github.com/unknown/repo"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                merge.fetch_source_plugins(dict(self.source, **change))

    def test_reject_mutable_wrong_repo_wrong_identity_and_attribution(self):
        base = self.items[0]
        for change in ({"url": base["url"].replace("c67da8e932f6782b75d289e81ac194a1c4bd01e4", "builds")},
                       {"url": base["url"].replace("ahandro1", "unknown")},
                       {"url": base["url"].replace("RandomEpisode.cs3", "CloudSync.cs3")},
                       {"internalName": "CloudSync"}, {"authors": ["unknown"]},
                       {"repositoryUrl": "https://github.com/unknown/repo"}):
            with self.subTest(change=change):
                rows = copy.deepcopy(self.items)
                rows[0].update(change)
                with patch("merge_upstreams.json.loads", return_value=rows), self.assertRaises(ValueError):
                    merge.fetch_source_plugins(self.source)


if __name__ == "__main__":
    unittest.main()
