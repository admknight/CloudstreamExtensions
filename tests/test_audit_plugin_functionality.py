import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from audit_plugin_functionality import inventory, local_observations

REV = "a" * 40


def plugin(name):
    return {"internalName": name, "url": "https://example.com/" + name,
            "version": 1, "fileSize": 10, "fileHash": "sha256-" + "a" * 64,
            "status": 1, "tvTypes": ["Movie"]}


def provenance(p, source="adam-custom"):
    return {"plugin": p["internalName"], "selectedVersion": p["version"],
            "packageUrl": p["url"], "sourceId": source}


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name, method in (("One", "loadLinks"), ("Two", "search")):
            path = self.root / name / "src/main/kotlin/example/Provider.kt"
            path.parent.mkdir(parents=True)
            path.write_text(f"class Provider : MainAPI() {{ override suspend fun {method}() {{}} }}")

    def test_relative_and_absolute_source_paths_have_same_modules(self):
        import os
        rel = os.path.relpath(self.root, Path.cwd())
        self.assertEqual(local_observations(rel), local_observations(self.root))
        self.assertEqual(set(local_observations(self.root)), {"one", "two"})

    def test_source_and_metadata_never_imply_runtime_pass(self):
        ps = [plugin("One"), plugin("Two"), plugin("Remote")]
        report = inventory(ps, [provenance(p) for p in ps], self.root, REV, REV)
        self.assertEqual(report["runtimeStatusCounts"], {"NOT_TESTED": 3})
        self.assertFalse(report["publicationAffected"])
        self.assertEqual(report["sourceObservationCounts"], {
            "loadLinks_override_observed": 1, "loadLinks_override_not_observed": 1,
            "local_source_not_assessed": 1,
        })

    def test_same_name_upstream_not_associated_with_custom_source(self):
        p = plugin("One")
        report = inventory([p], [provenance(p, "upstream")], self.root, REV, REV)
        self.assertEqual(report["plugins"][0]["localSourceObservation"], "local_source_not_assessed")

    def test_mismatched_metadata_and_provenance_rejected(self):
        p = plugin("One")
        for field, value in (("selectedVersion", 2), ("packageUrl", "https://example.org/")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                inventory([p], [provenance(p) | {field: value}], self.root, REV, REV)

    def test_duplicate_and_missing_entries_rejected(self):
        p = plugin("One")
        for origins in ([], [provenance(p), provenance(p)]):
            with self.subTest(origins=origins), self.assertRaises(ValueError):
                inventory([p], origins, self.root, REV, REV)

    def test_bad_digest_and_revision_rejected(self):
        p = plugin("One")
        with self.assertRaises(ValueError):
            inventory([p | {"fileHash": "wrong"}], [provenance(p)], self.root, REV, REV)
        with self.assertRaises(ValueError):
            inventory([p], [provenance(p)], self.root, "master", REV)


if __name__ == "__main__":
    unittest.main()
