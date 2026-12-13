"""Regression gates for green-with-documented-holds, never green-for-new-drift."""
import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import audit_package_integrity as audit
from guarded_audit_classification import classify_drift

SHA = "a" * 40
OLDER = b"old signed package"
NEWER = b"new independently scanned candidate"
DIGEST = lambda b: "sha256-" + hashlib.sha256(b).hexdigest()
PIN = f"https://raw.githubusercontent.com/demo/repo/{SHA}/Demo.cs3"
UNPIN = "https://raw.githubusercontent.com/demo/repo/builds/Demo.cs3"
INDEX = "https://raw.githubusercontent.com/demo/repo/builds/plugins.json"


def fixture():
    earlier = {
        "internalName": "Demo", "name": "Demo", "url": PIN,
        "version": 1, "status": 1, "fileSize": len(OLDER),
        "fileHash": DIGEST(OLDER),
    }
    changed = {
        **earlier, "url": UNPIN, "version": 2,
        "fileSize": len(NEWER), "fileHash": DIGEST(NEWER),
    }
    origin = {
        "plugin": "Demo", "sourceId": "demo", "packageUrl": PIN,
        "sourceRepository": "https://github.com/demo/repo",
        "sourceIndex": INDEX,
    }
    release = {
        "uniquePlugins": 1, "releaseEligible": True,
        "publicationMethod": "guarded_per_plugin_compatibility",
        "sourceHealth": {"ok": 1, "failed": 0}, "changes": {"removed": 0},
        "integrityHealth": {
            "unverifiedPreviousCarried": 0, "pinnedPreviousRecovered": 1,
        },
        "deferredUnverified": [], "trustedPolicyUpgrades": [],
        "quarantineIncidents": [{
            "plugin": "demo", "disposition": "retained_immutable_previous",
            "previousSourceId": "demo", "candidateSourceId": "demo",
            "candidateUrl": UNPIN, "previousUrl": PIN, "fallbackPin": PIN,
            "fallbackVerified": True, "fallbackThroughRecoveryLock": True,
            "observedActualSize": len(NEWER),
            "observedActualSHA256": DIGEST(NEWER),
        }],
    }
    return earlier, changed, origin, release


def differences(current, upstream, origin):
    return audit.compare_catalog(
        [current], [origin], [{"id": "demo", "index": INDEX}],
        {"demo": {"demo": upstream}}
    )


def offline_audit(*, mutate=None, hash_error=False, guarded=True, full=False):
    old, newer, origin, release = fixture()
    if mutate:
        mutate(old, newer, origin, release)
    source = {"sources": [{"id": "demo", "index": INDEX}]}
    def fetcher(url):
        if url == audit.SOURCES_URL:
            return source
        if url == INDEX:
            return [newer]
        raise AssertionError("Unexpected read: " + url)
    def downloader(url, limit):
        byte_data = b"tampered" if hash_error else OLDER
        return b"", len(byte_data), DIGEST(byte_data)
    with TemporaryDirectory() as root:
        root = Path(root)
        for path, value in (
            ("plugins.json", [old]),
            ("provenance.json", [origin]),
            ("merge-report.json", release),
        ):
            (root/path).write_text(json.dumps(value), encoding="utf-8")
        return audit.audit(
            full=full, buckets=1, slot=0, fetcher=fetcher,
            downloader=downloader, published_file=root/"plugins.json",
            provenance_file=root/"provenance.json",
            guarded_release_report=(root/"merge-report.json" if guarded else None),
        )


class GuardedClassificationTests(unittest.TestCase):
    def test_known_pinned_old_binary_is_warning_not_hourly_failure(self):
        report = offline_audit()
        self.assertTrue(report["pass"])
        self.assertFalse(report["strictUnclassifiedAuditPass"])
        self.assertEqual(report["guardedHourlyClassification"]["knownCount"], 1)
        self.assertEqual(report["guardedHourlyClassification"]["unexpectedCount"], 0)
        self.assertEqual(report["scan"]["hashVerified"], 1)
        self.assertEqual(len(report["metadataDrift"]), 1)
        self.assertIn("DOCUMENTED", report["verdict"])

    def test_independent_strict_audit_preserves_old_behavior(self):
        report = offline_audit(guarded=False, full=True)
        self.assertFalse(report["pass"])
        self.assertIsNone(report["guardedHourlyClassification"])

    def test_full_scan_cannot_use_hourly_exception(self):
        with self.assertRaisesRegex(ValueError, "only for rotating hourly"):
            offline_audit(full=True)

    def test_new_candidate_digest_is_untrusted_advisory_not_published_failure(self):
        result = offline_audit(mutate=lambda old, new, src, release:
                               new.update(fileHash=DIGEST(b"unknown")))
        self.assertTrue(result["pass"])
        self.assertFalse(result["strictUnclassifiedAuditPass"])
        self.assertEqual(result["guardedHourlyClassification"]["knownCount"], 0)
        self.assertEqual(result["guardedHourlyClassification"]["pendingUntrustedUpstreamCount"], 1)
        self.assertEqual(result["guardedHourlyClassification"]["unexpectedCount"], 0)
        self.assertEqual(result["scan"]["hashVerified"], 1)
        self.assertIn("UNTRUSTED_UPSTREAM_PENDING", result["verdict"])

    def test_upstream_binary_redirected_to_unrecognized_path_is_unexpected(self):
        result = offline_audit(mutate=lambda old, new, src, release:
                               new.update(url="https://raw.githubusercontent.com/other/repo/builds/Demo.cs3"))
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["unexpectedCount"], 1)

    def test_checksum_failure_even_with_changed_candidate_always_red(self):
        result = offline_audit(
            mutate=lambda old, new, src, release:
                new.update(fileHash=DIGEST(b"unknown")),
            hash_error=True
        )
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["pendingUntrustedUpstreamCount"], 1)
        self.assertEqual(result["scan"]["failed"], 1)

    def test_forged_fallback_verified_flag_is_not_accepted(self):
        result = offline_audit(mutate=lambda old, new, src, r:
                               r["quarantineIncidents"][0].update(fallbackVerified=False))
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["unexpectedCount"], 1)

    def test_pinned_package_download_mismatch_always_fails(self):
        result = offline_audit(hash_error=True)
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["knownCount"], 1)
        self.assertEqual(result["scan"]["failed"], 1)

    def test_source_status_change_is_reported_pending_not_hidden(self):
        result = offline_audit(mutate=lambda old, new, src, r:
                               new.update(status=0))
        c = result["guardedHourlyClassification"]
        self.assertTrue(result["pass"])
        self.assertEqual(c["knownCount"], 0)
        self.assertEqual(c["pendingUntrustedUpstreamCount"], 1)
        self.assertIn("UNTRUSTED_UPSTREAM_PENDING", result["verdict"])

    def test_status_change_with_unverified_fallback_still_fails(self):
        def mutate(old, new, src, r):
            new.update(status=0)
            r["quarantineIncidents"][0]["fallbackVerified"] = False
        result = offline_audit(mutate=mutate)
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["unexpectedCount"], 1)

    def test_source_identity_change_never_masked(self):
        result = offline_audit(mutate=lambda old, new, src, r:
                               src.update(sourceId="other"))
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["unexpectedCount"], 1)

    def test_unverified_mutable_fallback_prevents_green(self):
        def mutate(old, new, src, r):
            r["deferredUnverified"] = [{"plugin": "Demo"}]
            r["integrityHealth"]["unverifiedPreviousCarried"] = 1
        result = offline_audit(mutate=mutate)
        self.assertFalse(result["pass"])
        self.assertEqual(result["guardedHourlyClassification"]["unverifiedMutableHeldCount"], 1)

    def test_exact_policy_url_only_difference_is_documented(self):
        old, changed, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        current = copy.deepcopy(old)
        current["version"] = 3
        original = {**current, "url": UNPIN}
        origin["packageUrl"] = PIN
        r["trustedPolicyUpgrades"] = [{
            "authorizationKind": "trusted_upstream_policy_v1",
            "plugin": "demo", "sourceId": "demo", "url": PIN,
            "originalUrl": UNPIN, "version": 3,
            "fileSize": len(OLDER), "fileHash": DIGEST(OLDER),
            "pinnedIndexVerified": True, "separateBytesVerified": True,
            "immutableCommit": SHA,
            "pinnedIndexUrl": f"https://raw.githubusercontent.com/demo/repo/{SHA}/plugins.json",
        }]
        diff = differences(current, original, origin)
        verdict = classify_drift([current], [origin], r, diff)
        self.assertEqual(verdict["knownCount"], 1)
        self.assertEqual(verdict["unexpectedCount"], 0)

    def test_policy_version_change_is_not_url_only(self):
        old, changed, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        r["trustedPolicyUpgrades"] = [{
            "authorizationKind": "trusted_upstream_policy_v1",
            "plugin": "demo", "sourceId": "demo",
            "url": PIN, "originalUrl": UNPIN,
            "version": 1, "fileSize": len(OLDER), "fileHash": DIGEST(OLDER),
            "pinnedIndexVerified": True, "separateBytesVerified": True,
            "immutableCommit": SHA,
            "pinnedIndexUrl": f"https://raw.githubusercontent.com/demo/repo/{SHA}/plugins.json",
        }]
        changed.update(fileHash=old["fileHash"], fileSize=old["fileSize"])
        verdict = classify_drift([old], [origin], r, differences(old, changed, origin))
        self.assertEqual(verdict["unexpectedCount"], 1)

    def _policy_pin_with_newer_upstream(self, upstream_version=4, upstream_url=UNPIN,
                                        new_bytes=NEWER, status=None):
        old, changed, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        current = copy.deepcopy(old)
        current["version"] = 3
        origin["packageUrl"] = PIN
        r["trustedPolicyUpgrades"] = [{
            "authorizationKind": "trusted_upstream_policy_v1",
            "plugin": "demo", "sourceId": "demo", "url": PIN,
            "originalUrl": UNPIN, "version": 3,
            "fileSize": len(OLDER), "fileHash": DIGEST(OLDER),
            "pinnedIndexVerified": True, "separateBytesVerified": True,
            "immutableCommit": SHA,
            "pinnedIndexUrl": f"https://raw.githubusercontent.com/demo/repo/{SHA}/plugins.json",
        }]
        upstream = {**current, "url": upstream_url, "version": upstream_version,
                    "fileSize": len(new_bytes), "fileHash": DIGEST(new_bytes)}
        if status is not None:
            upstream["status"] = status
        return classify_drift([current], [origin], r, differences(current, upstream, origin))

    def test_policy_pin_with_newer_upstream_release_is_pending_not_known(self):
        verdict = self._policy_pin_with_newer_upstream()
        self.assertEqual(verdict["unexpectedCount"], 0)
        self.assertEqual(verdict["knownCount"], 0)
        self.assertEqual(verdict["pendingUntrustedUpstreamCount"], 1)
        self.assertEqual(verdict["pendingUntrustedUpstream"][0]["classification"],
                         "newer_upstream_release_untrusted_policy_pin_held")

    def test_policy_pin_same_version_byte_change_stays_unexpected(self):
        self.assertEqual(self._policy_pin_with_newer_upstream(upstream_version=3)["unexpectedCount"], 1)

    def test_policy_pin_version_downgrade_stays_unexpected(self):
        self.assertEqual(self._policy_pin_with_newer_upstream(upstream_version=2)["unexpectedCount"], 1)

    def test_policy_pin_newer_release_from_other_url_stays_unexpected(self):
        other = "https://raw.githubusercontent.com/evil/repo/builds/Demo.cs3"
        self.assertEqual(self._policy_pin_with_newer_upstream(upstream_url=other)["unexpectedCount"], 1)

    def test_policy_pin_newer_release_with_status_change_stays_unexpected(self):
        self.assertEqual(self._policy_pin_with_newer_upstream(status=0)["unexpectedCount"], 1)

    def test_policy_pin_version_bump_with_same_bytes_stays_unexpected(self):
        self.assertEqual(self._policy_pin_with_newer_upstream(new_bytes=OLDER)["unexpectedCount"], 1)

    def test_stale_or_fabricated_report_fails_closed(self):
        old, changed, origin, r = fixture()
        r["uniquePlugins"] = 547
        with self.assertRaisesRegex(ValueError, "guarded publication assurance"):
            classify_drift([old], [origin], r, differences(old, changed, origin))


def held_fixture(*, url=PIN, reason="previous_absent_from_candidate", extra=0):
    old, _, origin, r = fixture()
    old["url"] = url
    origin["packageUrl"] = url
    r["quarantineIncidents"] = []
    r["integrityHealth"]["pinnedPreviousRecovered"] = 0
    r["deferredUnverified"] = [{"plugin": "Demo", "sourceId": "demo", "reason": reason,
                                "url": url}]
    r["deferredUnverified"] += [{"plugin": f"Ghost{i}", "sourceId": "demo",
                                 "reason": reason, "url": url} for i in range(extra)]
    r["integrityHealth"]["unverifiedPreviousCarried"] = len(r["deferredUnverified"])
    drift = [{"plugin": "demo", "problem": "missing_upstream", "sourceId": "demo"}]
    return old, origin, r, drift


class DocumentedHoldTests(unittest.TestCase):
    def test_pinned_documented_hold_is_known_not_failure(self):
        old, origin, r, drift = held_fixture()
        c = classify_drift([old], [origin], r, drift)
        self.assertEqual((c["knownCount"], c["unexpectedCount"]), (1, 0))
        self.assertEqual(c["unverifiedMutableHeldCount"], 0)
        self.assertEqual(c["documentedHolds"], ["demo"])

    def test_hold_with_mutable_url_still_fails(self):
        old, origin, r, drift = held_fixture(url=UNPIN)
        c = classify_drift([old], [origin], r, drift)
        self.assertEqual(c["unexpectedCount"], 1)
        self.assertEqual(c["unverifiedMutableHeldCount"], 1)

    def test_hold_with_other_reason_still_fails(self):
        old, origin, r, drift = held_fixture(reason="something_else")
        c = classify_drift([old], [origin], r, drift)
        self.assertEqual(c["unverifiedMutableHeldCount"], 1)

    def test_hold_url_not_matching_published_still_fails(self):
        old, origin, r, drift = held_fixture()
        r["deferredUnverified"][0]["url"] = PIN.replace("Demo.cs3", "Other.cs3")
        c = classify_drift([old], [origin], r, drift)
        self.assertEqual(c["unverifiedMutableHeldCount"], 1)

    def test_more_holds_than_build_ceiling_fail(self):
        old, origin, r, drift = held_fixture(extra=24)
        c = classify_drift([old], [origin], r, drift)
        self.assertEqual(c["documentedHoldCount"], 0)
        self.assertEqual(c["unverifiedMutableHeldCount"], 25)

    def test_holds_no_longer_mark_other_drift_unexpected(self):
        old, changed, origin, r = fixture()
        r["deferredUnverified"] = [{"plugin": "Demo", "sourceId": "demo",
                                    "reason": "previous_absent_from_candidate", "url": PIN}]
        r["integrityHealth"]["unverifiedPreviousCarried"] = 1
        c = classify_drift([old], [origin], r, differences(old, changed, origin))
        self.assertEqual(c["unexpectedCount"], 0)

    def test_held_plugin_is_byte_checked_outside_its_rotation_slot(self):
        def mutate(old, new, src, r):
            r["deferredUnverified"] = [{"plugin": "Demo", "sourceId": "demo",
                                        "reason": "previous_absent_from_candidate", "url": PIN}]
            r["integrityHealth"]["unverifiedPreviousCarried"] = 1
        old, _, _, _ = fixture()
        slots = [s for s in range(6) if not audit.select_rotation([old], s, 6)]
        self.assertTrue(slots)
        o, n, src, rel = fixture()
        mutate(o, n, src, rel)
        source = {"sources": [{"id": "demo", "index": INDEX}]}
        def fetcher(url):
            return source if url == audit.SOURCES_URL else [n]
        with TemporaryDirectory() as root:
            root = Path(root)
            for name, value in (("plugins.json", [o]), ("provenance.json", [src]),
                                ("merge-report.json", rel)):
                (root/name).write_text(json.dumps(value), encoding="utf-8")
            result = audit.audit(buckets=6, slot=slots[0], fetcher=fetcher,
                                 downloader=lambda url, limit: (b"", len(OLDER), DIGEST(OLDER)),
                                 published_file=root/"plugins.json",
                                 provenance_file=root/"provenance.json",
                                 guarded_release_report=root/"merge-report.json")
        self.assertEqual(result["scan"]["checked"], 1)


class SameBytesAndMovedSourceTests(unittest.TestCase):
    def test_same_bytes_same_repo_url_only_is_known(self):
        old, _, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        upstream = {**old, "url": UNPIN}
        c = classify_drift([old], [origin], r, differences(old, upstream, origin))
        self.assertEqual((c["knownCount"], c["unexpectedCount"]), (1, 0))

    def test_same_bytes_other_repo_is_unexpected(self):
        old, _, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        upstream = {**old, "url": "https://raw.githubusercontent.com/other/repo/builds/Demo.cs3"}
        c = classify_drift([old], [origin], r, differences(old, upstream, origin))
        self.assertEqual(c["unexpectedCount"], 1)

    def test_same_url_shape_but_new_bytes_without_incident_is_unexpected(self):
        old, changed, origin, r = fixture()
        r["quarantineIncidents"] = []
        r["integrityHealth"]["pinnedPreviousRecovered"] = 0
        c = classify_drift([old], [origin], r, differences(old, changed, origin))
        self.assertEqual(c["unexpectedCount"], 1)

    def _moved(self, **incident_changes):
        old, _, origin, r = fixture()
        r["quarantineIncidents"][0].update(candidateSourceId="elsewhere",
                                           candidateUrl="https://raw.githubusercontent.com/x/y/builds/Demo.cs3",
                                           **incident_changes)
        drift = [{"plugin": "demo", "problem": "missing_upstream", "sourceId": "demo"}]
        return classify_drift([old], [origin], r, drift)

    def test_previous_source_dropped_with_verified_pin_is_pending(self):
        c = self._moved()
        self.assertEqual((c["pendingUntrustedUpstreamCount"], c["unexpectedCount"]), (1, 0))

    def test_previous_source_dropped_without_verified_pin_is_unexpected(self):
        c = self._moved(fallbackVerified=False)
        self.assertEqual(c["unexpectedCount"], 1)


if __name__ == "__main__":
    unittest.main()
