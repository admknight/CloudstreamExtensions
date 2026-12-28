"""Full-audit verified per-plugin issue resolution: fail closed with open upstream holds."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from plan_integrity_recovery import issue_key
from resolve_verified_integrity_issues import (
    validate_proven_resolution, resolve, MANAGED
)


def fixture():
    plugins = [
        {"internalName": "P"+str(i), "name": "P"+str(i),
         "url": "https://raw.githubusercontent.com/demo/repo/builds/P"+str(i)+".cs3",
         "version": 1, "fileHash": "sha256-" + "a"*64, "fileSize": 10}
        for i in range(50)
    ]
    plugins[2].pop("fileHash")
    origins = [
        {"plugin": p["internalName"], "sourceId": "demo",
         "packageUrl": p["url"]}
        for p in plugins
    ]
    report = {
        "releaseEligible": True,
        "publicationMethod": "guarded_per_plugin_compatibility",
        "uniquePlugins": 50,
        "changes": {"removed": 0},
        "deferredUnverified": [{"plugin":"P0"}],
        "integrityHealth": {"unverifiedPreviousCarried":1,"pinnedPreviousRecovered":0},
        "quarantineIncidents": [{"plugin":"P0", "disposition":"quarantined_existing"}]
    }
    audit = {
        "publishedCount": 50, "pass": False,
        "scan": {"mode":"all", "checked":50, "hashVerified":48,
                 "withoutHashes":1, "failed":1},
        "sourceErrors": [],
        "metadataDrift": [{"plugin":"P0", "sourceId":"demo","reason":"upstream changed"}],
        "packageProblems": [{"plugin":"P0", "status":"mismatch","sourceId":"demo"}],
    }
    verdict = {
        "result":"GUARDED_PUBLICATION_VERIFIED_WITH_KNOWN_OPEN_EXCEPTIONS",
        "unexpectedAuditAnomalyCount":0,
        "knownAuditAnomalyCount":2,
        "heldUpstreamExceptions":["p0"],
        "upstreamProblemsFullyResolved":False,
        "fullAuditPassed":False
    }
    return audit, verdict, report, plugins, origins


def issue(name, number, state="OPEN", managed=True):
    return {
        "number":number,
        "title":"[Integrity] " + issue_key(name),
        "state":state,
        "body":MANAGED+"\n**Maintainer evidence and investigation retained**" if managed else "Private notes"
    }


class ResolutionTests(unittest.TestCase):
    def test_only_independently_verified_nonheld_sha_entries_eligible(self):
        eligible=validate_proven_resolution(*fixture())
        self.assertEqual(len(eligible),48)
        self.assertNotIn("p0",eligible)
        self.assertNotIn("p2",eligible)
        self.assertIn("p1",eligible)

    def test_close_only_resolved_managed_issues_with_audit_link(self):
        data=fixture()
        initial=[issue("P0",18),issue("P1",19),issue("P2",20),
                 issue("P3",21,managed=False),issue("P4",22,state="CLOSED")]
        calls=[]
        def runner(command):
            calls.append(command)
            return json.dumps(initial) if command[2]=="list" else ""
        result=resolve(*data,verifier_run_id=37978659426,runner=runner)
        self.assertEqual(len(result["closedIssues"]),1)
        self.assertEqual(result["closedIssues"][0]["issue"],19)
        self.assertEqual([x[2] for x in calls],["list","comment","close"])
        self.assertIn("runs/37978659426",calls[1][-1])
        self.assertIn("runtime playback",calls[1][-1])
        self.assertEqual(calls[2][-1],"completed")

    def test_no_eligible_open_issue_has_no_mutations(self):
        data=fixture()
        calls=[]
        def runner(command):
            calls.append(command)
            return json.dumps([issue("P0",18),issue("P2",20)]) if command[2]=="list" else ""
        result=resolve(*data,verifier_run_id=12,runner=runner)
        self.assertEqual(result["closedIssues"],[])
        self.assertEqual(len(calls),1)

    def test_incomplete_or_rotating_audit_never_closes(self):
        for mode,checked in [("rotation",8),("all",1)]:
            data=fixture()
            data[0]["scan"]={"mode":mode,"checked":checked}
            with self.subTest(mode=mode,checked=checked),self.assertRaisesRegex(ValueError,"Incomplete"):
                validate_proven_resolution(*data)

    def test_no_sha256_never_considered_valid_recovery(self):
        data=fixture()
        data[3][1]["fileHash"]=None
        self.assertNotIn("p1",validate_proven_resolution(*data))

    def test_wrong_deferred_accounting_rejected(self):
        data=fixture()
        data[2]["integrityHealth"]["unverifiedPreviousCarried"]=0
        with self.assertRaisesRegex(ValueError,"Deferred"):
            validate_proven_resolution(*data)

    def test_forged_verdict_rejected(self):
        data=fixture()
        data[1]["knownAuditAnomalyCount"]=0
        with self.assertRaisesRegex(ValueError,"does not match"):
            validate_proven_resolution(*data)

    def test_new_unaccounted_binary_mismatch_blocks_every_close(self):
        data=fixture()
        data[0]["packageProblems"].append({"plugin":"P1","status":"mismatch"})
        data[0]["scan"].update({"failed":2,"hashVerified":47})
        with self.assertRaisesRegex(ValueError,"Unexpected unapproved"):
            validate_proven_resolution(*data)

    def test_deferred_plugin_remains_open_even_with_valid_declared_sha(self):
        eligible=validate_proven_resolution(*fixture())
        self.assertNotIn("p0",eligible)

    def test_missing_upstream_source_causes_failure(self):
        data=fixture()
        data[0]["sourceErrors"]=[{"sourceId":"demo","error":"outage"}]
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            validate_proven_resolution(*data)

    def test_snapshot_identity_and_provenance_must_reconcile(self):
        data=fixture()
        data[4].pop()
        with self.assertRaisesRegex(ValueError,"coverage"):
            validate_proven_resolution(*data)

    def test_no_closed_issue_if_published_integrity_is_unsigned(self):
        data=fixture()
        data[3][1]["fileHash"]="sha256-"+"z"*64
        self.assertNotIn("p1",validate_proven_resolution(*data))

    def test_untrusted_new_source_id_never_closes(self):
        data=fixture()
        data[4][1]["sourceId"]=""
        self.assertNotIn("p1",validate_proven_resolution(*data))

    def test_pinned_previous_metadata_drift_does_not_close_issue(self):
        data=fixture()
        data[2]["deferredUnverified"]=[]
        data[2]["integrityHealth"]["unverifiedPreviousCarried"]=0
        data[2]["integrityHealth"]["pinnedPreviousRecovered"]=1
        data[2]["quarantineIncidents"]=[{
            "plugin":"P0","disposition":"retained_immutable_previous",
            "fallbackVerified":True,"fallbackThroughRecoveryLock":True,
        }]
        data[0]["packageProblems"]=[]
        data[0]["scan"]["failed"]=0
        data[0]["scan"]["hashVerified"]=49
        data[1]["knownAuditAnomalyCount"]=1
        data[1]["heldUpstreamExceptions"]=[]
        self.assertIn("p1",validate_proven_resolution(*data))
        self.assertNotIn("p0",validate_proven_resolution(*data))

    def test_pinned_previous_binary_corruption_rejected(self):
        data=fixture()
        data[2]["deferredUnverified"]=[]
        data[2]["integrityHealth"]["unverifiedPreviousCarried"]=0
        data[2]["integrityHealth"]["pinnedPreviousRecovered"]=1
        data[2]["quarantineIncidents"]=[{
            "plugin":"P0","disposition":"retained_immutable_previous",
            "fallbackVerified":True,"fallbackThroughRecoveryLock":True,
        }]
        data[0]["metadataDrift"]=[]
        data[1]["knownAuditAnomalyCount"]=1
        data[1]["heldUpstreamExceptions"]=[]
        with self.assertRaisesRegex(ValueError,"Unexpected unapproved"):
            validate_proven_resolution(*data)

    def test_trusted_policy_pin_url_only_drift_is_documented_not_resolved(self):
        audit, verdict, report, plugins, provenance = fixture()
        sha="b"*40
        url="https://raw.githubusercontent.com/demo/repo/"+sha+"/P1.cs3"
        original=plugins[1]["url"]
        plugins[1]["url"]=url
        provenance[1]["packageUrl"]=url
        report["trustedPolicyUpgrades"]=[{
            "authorizationKind":"trusted_upstream_policy_v1",
            "plugin":"p1","sourceId":"demo","url":url,
            "originalUrl":original,"version":1,
            "fileSize":10,"fileHash":"sha256-"+"a"*64,
            "pinnedIndexVerified":True,"separateBytesVerified":True,
            "immutableCommit":sha
        }]
        verdict["trustedPolicyUpgrades"]=["p1"]
        audit["metadataDrift"].append({
            "plugin":"P1","problem":"stale_metadata",
            "differences":{"url":{"published":url,"upstream":original}}
        })
        verdict["knownAuditAnomalyCount"]=3
        self.assertNotIn("p1",validate_proven_resolution(
            audit,verdict,report,plugins,provenance))

    def test_trusted_policy_pin_never_masks_binary_failure(self):
        audit, verdict, report, plugins, provenance = fixture()
        sha="b"*40
        url="https://raw.githubusercontent.com/demo/repo/"+sha+"/P1.cs3"
        old=plugins[1]["url"]
        plugins[1]["url"]=url
        provenance[1]["packageUrl"]=url
        report["trustedPolicyUpgrades"]=[{
            "authorizationKind":"trusted_upstream_policy_v1",
            "plugin":"p1","sourceId":"demo","url":url,
            "originalUrl":old,"version":1,"fileSize":10,
            "fileHash":"sha256-"+"a"*64,
            "pinnedIndexVerified":True,"separateBytesVerified":True
        }]
        verdict["trustedPolicyUpgrades"]=["p1"]
        audit["packageProblems"].append({"plugin":"P1","status":"mismatch"})
        audit["scan"]["failed"]=2
        audit["scan"]["hashVerified"]=47
        with self.assertRaisesRegex(ValueError,"Unexpected unapproved"):
            validate_proven_resolution(audit,verdict,report,plugins,provenance)

    def test_newer_release_after_the_build_only_keeps_its_own_issue_open(self):
        def data(**changes):
            audit, verdict, report, plugins, provenance = fixture()
            original = plugins[1]["url"]
            url = "https://raw.githubusercontent.com/demo/repo/" + "b"*40 + "/P1.cs3"
            plugins[1]["url"] = provenance[1]["packageUrl"] = url
            old, new = "sha256-" + "a"*64, "sha256-" + "c"*64
            report["trustedPolicyUpgrades"] = [{
                "authorizationKind": "trusted_upstream_policy_v1",
                "plugin": "p1", "sourceId": "demo", "url": url, "originalUrl": original,
                "version": 1, "fileSize": 10, "fileHash": old,
                "pinnedIndexVerified": True, "separateBytesVerified": True,
                "immutableCommit": "b"*40}]
            verdict["trustedPolicyUpgrades"] = ["p1"]
            verdict["knownAuditAnomalyCount"] = 3
            audit["metadataDrift"].append({
                "plugin": "P1", "sourceId": "demo", "problem": "stale_metadata",
                "differences": {"url": {"published": url, "upstream": original},
                                "version": {"published": 1, "upstream": 2},
                                "fileHash": {"published": old, "upstream": new}, **changes}})
            return audit, verdict, report, plugins, provenance
        eligible = validate_proven_resolution(*data())
        self.assertNotIn("p1", eligible)
        self.assertIn("p3", eligible)
        for unsafe in ({"version": {"published": 1, "upstream": 1}},
                       {"version": {"published": 2, "upstream": 3}},
                       {"fileHash": {"published": "sha256-" + "d"*64, "upstream": "sha256-" + "c"*64}},
                       {"url": {"published": "other", "upstream": "other"}},
                       {"status": {"published": 1, "upstream": 0}}):
            with self.subTest(unsafe), self.assertRaisesRegex(ValueError, "Unexpected unapproved"):
                validate_proven_resolution(*data(**unsafe))

    def test_completed_clean_report_resolves_all_hashed_plugins(self):
        data=fixture()
        data[0]["metadataDrift"]=[]
        data[0]["packageProblems"]=[]
        data[0]["scan"].update({"failed":0,"hashVerified":49})
        data[0]["pass"]=True
        data[1].clear()
        data[1].update({
            "result":"GUARDED_PUBLICATION_VERIFIED_NO_DEFERRED_EXCEPTIONS",
            "unexpectedAuditAnomalyCount":0,
            "knownAuditAnomalyCount":0,
            "heldUpstreamExceptions":[],
            "upstreamProblemsFullyResolved":True,
            "fullAuditPassed":True
        })
        data[2]["deferredUnverified"]=[]
        data[2]["integrityHealth"]["unverifiedPreviousCarried"]=0
        data[2]["quarantineIncidents"]=[]
        self.assertEqual(len(validate_proven_resolution(*data)),49)

    def test_existing_quarantined_candidate_remains_ineligible_even_without_drift(self):
        data=fixture()
        # P1 has zero audit findings but its candidate is still preserved as
        # an unapproved immutable previous release, so issue closure is unsafe.
        data[2]["quarantineIncidents"].append({
            "plugin":"P1","disposition":"retained_immutable_previous",
            "fallbackVerified":True,"fallbackThroughRecoveryLock":True,
        })
        data[2]["integrityHealth"]["pinnedPreviousRecovered"]=1
        self.assertNotIn("p1",validate_proven_resolution(*data))

    def test_missing_independent_sha_coverage_fails_closed(self):
        data=fixture()
        data[0]["scan"]["hashVerified"]=47
        with self.assertRaisesRegex(ValueError,"byte coverage"):
            validate_proven_resolution(*data)

    def test_read_only_reconciliation_reports_without_mutation(self):
        data=fixture()
        calls=[]
        def runner(command):
            calls.append(command)
            return json.dumps([issue("P1",19)]) if command[2]=="list" else ""
        out=resolve(*data,verifier_run_id=38445871539,runner=runner,dry_run=True)
        self.assertEqual(len(out["dryRunEligibleIssueClosures"]),1)
        self.assertEqual(out["closedIssues"],[])
        self.assertEqual([x[2] for x in calls],["list"])

    def test_rejected_candidate_needs_exact_published_version_and_bytes(self):
        from guarded_candidate_issue_evidence import BEGIN, END
        data=fixture()
        data[3][1]["url"]="https://raw.githubusercontent.com/demo/repo/"+"b"*40+"/P1.cs3"
        data[4][1]["packageUrl"]=data[3][1]["url"]
        observation={"plugin":"p1","sourceId":"demo","candidateVersion":2,
                     "actualFileSize":10,"declaredFileSize":10,
                     "observedActualSHA256":"sha256-"+"a"*64,
                     "candidateUrl":"https://raw.githubusercontent.com/demo/repo/builds/P1.cs3",
                     "verificationStatus":"hash_verified"}
        body=MANAGED+"\n"+BEGIN+"\n"+chr(96)*3+"json\n"+json.dumps(observation)+"\n"+chr(96)*3+"\n"+END
        observed_issue=issue("P1",19)
        observed_issue["body"]=body
        calls=[]
        def runner(command):
            calls.append(command)
            return json.dumps([observed_issue]) if command[2]=="list" else ""
        out=resolve(*data,verifier_run_id=38445871539,runner=runner,dry_run=False)
        self.assertEqual(out["closedIssues"],[])
        self.assertEqual(out["heldByUnmatchedCandidateEvidence"][0]["plugin"],"p1")
        self.assertEqual([x[2] for x in calls],["list"])

    def test_candidate_exact_pinned_bytes_can_be_auto_closed(self):
        from guarded_candidate_issue_evidence import BEGIN, END
        data=fixture()
        data[3][1]["url"]="https://raw.githubusercontent.com/demo/repo/"+"b"*40+"/P1.cs3"
        data[4][1]["packageUrl"]=data[3][1]["url"]
        observation={"plugin":"p1","sourceId":"demo","candidateVersion":1,
                     "actualFileSize":10,"declaredFileSize":10,
                     "observedActualSHA256":"sha256-"+"a"*64,
                     "candidateUrl":"https://raw.githubusercontent.com/demo/repo/builds/P1.cs3",
                     "verificationStatus":"hash_verified"}
        body=MANAGED+"\n"+BEGIN+"\n"+chr(96)*3+"json\n"+json.dumps(observation)+"\n"+chr(96)*3+"\n"+END
        observed_issue=issue("P1",19)
        observed_issue["body"]=body
        calls=[]
        def runner(command):
            calls.append(command)
            return json.dumps([observed_issue]) if command[2]=="list" else ""
        out=resolve(*data,verifier_run_id=38445871539,runner=runner)
        self.assertEqual(len(out["closedIssues"]),1)
        self.assertEqual([x[2] for x in calls],["list","comment","close"])

    def test_bad_issue_run_id_rejected(self):
        with self.assertRaisesRegex(ValueError,"run ID"):
            resolve(*fixture(),verifier_run_id=0,runner=lambda x:"[]")


class IdenticalToPublishedTests(unittest.TestCase):
    PINNED = "https://raw.githubusercontent.com/demo/repo/" + "b"*40 + "/P0.cs3"
    MOVING = "https://raw.githubusercontent.com/demo/repo/builds/P0.cs3"

    def data(self, differences=None, **incident):
        audit, verdict, report, plugins, origins = fixture()
        plugins[0]["url"] = origins[0]["packageUrl"] = self.PINNED
        report["deferredUnverified"] = []
        report["integrityHealth"] = {"unverifiedPreviousCarried": 0, "pinnedPreviousRecovered": 1}
        report["quarantineIncidents"] = [{
            "plugin": "p0", "disposition": "retained_immutable_previous",
            "fallbackVerified": True, "fallbackThroughRecoveryLock": True,
            "fallbackPin": self.PINNED, "candidateUrl": self.MOVING,
            "candidateSourceId": "demo", "previousSourceId": "demo",
            "observedVerification": "hash_verified", "observedActualSize": 10,
            "observedActualSHA256": "sha256-" + "a"*64, "identicalToPublished": True,
            **incident}]
        audit["packageProblems"] = []
        audit["scan"].update(failed=0, hashVerified=49)
        audit["metadataDrift"] = [{
            "plugin": "p0", "sourceId": "demo", "problem": "stale_metadata",
            "differences": {"url": {"published": self.PINNED, "upstream": self.MOVING},
                            **(differences or {})}}]
        verdict.update(knownAuditAnomalyCount=1, heldUpstreamExceptions=[])
        return audit, verdict, report, plugins, origins

    def test_identical_file_is_resolved(self):
        self.assertIn("p0", validate_proven_resolution(*self.data()))

    def test_claim_is_rechecked_and_new_drift_blocks_closing(self):
        for data in (self.data(identicalToPublished=False),
                     self.data(observedActualSHA256="sha256-" + "c"*64),
                     self.data(candidateSourceId="other"),
                     self.data(candidateUrl=self.MOVING.replace("demo", "evil")),
                     self.data(fallbackPin=self.MOVING),
                     self.data({"version": {"published": 1, "upstream": 2}}),
                     self.data({"status": {"published": 1, "upstream": 0}})):
            self.assertNotIn("p0", validate_proven_resolution(*data))

    def test_closures_stop_at_the_run_limit(self):
        import resolve_verified_integrity_issues as module
        from unittest.mock import patch
        issues = [issue("P" + str(n), n) for n in (1, 3, 4)]
        with patch.object(module, "MAX_CLOSURES_PER_RUN", 2):
            out = resolve(*self.data(), verifier_run_id=1, dry_run=True,
                          runner=lambda command: json.dumps(issues))
        self.assertEqual(len(out["dryRunEligibleIssueClosures"]), 2)
        self.assertTrue(out["closureLimitReached"])


if __name__=="__main__":
    unittest.main()
