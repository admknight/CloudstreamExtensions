"""Exact publisher pins only; retain GPL author and all existing gates."""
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

class GermanSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = next(s for s in merge.SOURCES if s["id"] == "bnyro-german-reviewed")
        cls.items = merge.fetch_source_plugins(cls.source)
        cls.approvals = [a for a in json.loads((ROOT / "trusted_binary_approvals.json").read_text())
                         if a["sourceId"] == cls.source["id"]]

    def test_exact_scope_and_approvals(self):
        self.assertEqual({p["internalName"] for p in self.items}, {"ARD", "C3TV", "ZDF"})
        self.assertEqual(len(self.items), len(self.approvals))
        for p in self.items:
            with self.subTest(plugin=p["internalName"]):
                actual = {"status":"hash_verified","actualFileHash":p["fileHash"],"actualFileSize":p["fileSize"]}
                self.assertTrue(approved(p,self.source["id"],actual,self.approvals))
                self.assertFalse(approved(dict(p, version=p["version"]+1),self.source["id"],actual,self.approvals))
                self.assertFalse(approved(p,"other-source",actual,self.approvals))
                self.assertEqual(evaluate(None,p,"",self.source["id"],[],actual)[0],"blocked")
                result = merge.branded_plugin(p, merge.classify_plugin(p,self.source["id"]),self.source["id"])
                self.assertIn("Bnyro",result["authors"])
                self.assertEqual(result["repositoryUrl"],"https://github.com/Bnyro/GermanProviders")
                self.assertEqual(result["status"],p["status"])
                self.assertIn("/310368562561ee2cca474df40970d395d0f551e6/",result["url"])

    def test_reject_unknown_files_and_mismatched_include(self):
        for change in ({"localFile":"../sources.json"},{"localFile":"local_verified_plugins.json"},
                       {"index":"https://example.com/other.json"},{"id":"unknown"},
                       {"include":["ARD","C3TV"]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                merge.fetch_source_plugins(dict(self.source,**change))

    def test_reject_wrong_repo_mutable_and_unattributed_entries(self):
        for change in ({"url":"https://raw.githubusercontent.com/Bnyro/GermanProviders/builds/ARD.cs3"},
                       {"url":"https://raw.githubusercontent.com/other/repo/"+"a"*40+"/ARD.cs3"},
                       {"url":"https://raw.githubusercontent.com/Bnyro/GermanProviders/"+"a"*40+"/ZDF.cs3"},
                       {"authors":["unknown"]},{"repositoryUrl":"https://github.com/unknown/repo"}):
            rows=copy.deepcopy(self.items)
            p=next(p for p in rows if p["internalName"]=="ARD")
            p.update(change)
            with self.subTest(change=change), patch("merge_upstreams.json.loads",return_value=rows),self.assertRaises(ValueError):
                merge.fetch_source_plugins(self.source)

if __name__=="__main__":
    unittest.main()
