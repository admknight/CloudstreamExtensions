#!/usr/bin/env python3
"""Classify hourly MegaRepo metadata drift without approving an upstream binary.

A commit-pinned, byte-verified *previous* release is a documented HOLD rather
than an unexpected publication failure. A precisely attested trusted publisher
upgrade may differ from the mutable upstream only in its immutable URL.
All raw differences stay in the audit evidence. New identity/source, version
without matching candidate fingerprints, unapproved digests, missing source
indexes, package-byte mismatches and unverified mutable fallbacks fail closed.

Plugins the guarded build deliberately holds back because their upstream
stopped listing them are documented holds only when the hold record, the
published commit-pinned URL and the provenance all agree, and at most
MAX_DOCUMENTED_HOLDS (the build's own ceiling) exist. Upstream status-flag
changes, and plugins whose previous source dropped them while the verified
pinned previous bytes are retained, are reported as pending untrusted
upstream changes, never adopted. A URL-only difference counts as documented
only when the published URL pins the same file of the same upstream
repository and version, size and digest are identical.

A trusted-policy pin whose upstream has since shipped a strictly newer
version with new bytes at the attested original URL is reported as a pending
untrusted upstream release. The published pin must still match its attestation
exactly; same-version byte changes, downgrades, status changes and other URLs
still fail.

This classification is for the *rotating hourly monitor only*. It must never
replace the full strict post-publication audit or authorize issue closure.
"""
import re
from urllib.parse import urlparse

SHA_RE = re.compile(r"^[a-f0-9]{40}$", re.I)
DIGEST_RE = re.compile(r"^sha256-[a-f0-9]{64}$", re.I)
RELEASE_METHOD = "guarded_per_plugin_compatibility"
PIN_FIELDS = {"url", "version", "fileSize", "fileHash"}
MAX_DOCUMENTED_HOLDS = 24


def identity(item):
    return str(item.get("internalName") or item.get("name") or "").strip().casefold()


def origin_identity(item):
    return str(item.get("plugin") or item.get("originalName") or "").strip().casefold()


def normalized_url(value):
    return str(value or "").replace(" ", "%20")


def pinned_commit(url):
    parsed = urlparse(str(url or ""))
    parts = parsed.path.strip("/").split("/")
    if (parsed.scheme != "https"
            or parsed.netloc != "raw.githubusercontent.com"
            or parsed.username or parsed.password or parsed.query or parsed.fragment
            or len(parts) < 4 or SHA_RE.fullmatch(parts[2]) is None
            or not all(parts) or not parts[-1].lower().endswith(".cs3")):
        return None
    return (parts[0].casefold(), parts[1].casefold(), parts[2].lower())


def _by_identity(items, key_fn):
    if not isinstance(items, list):
        raise ValueError("Malformed auditor identity ledger")
    indexed = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Malformed auditor identity record")
        key = key_fn(item)
        if not key or key in indexed:
            raise ValueError("Missing/duplicate auditor identity")
        indexed[key] = item
    return indexed


def _exact_published_differences(drift, published):
    diffs = drift.get("differences")
    if (drift.get("problem") != "stale_metadata"
            or not isinstance(diffs, dict) or not diffs
            or not set(diffs).issubset(PIN_FIELDS | {"status"})):
        return False
    for field, change in diffs.items():
        if (not isinstance(change, dict)
                or set(change) != {"published", "upstream"}
                or change["published"] != published.get(field)):
            return False
    return True


def _known_verified_hold(drift, current, origin, incident, *, exact_candidate_bytes=True):
    if not isinstance(incident, dict) or not _exact_published_differences(drift, current):
        return False
    fields = drift["differences"]
    key = identity(current)
    source = origin.get("sourceId")
    pin = pinned_commit(current.get("url"))
    if (not pin or "url" not in fields
            or incident.get("disposition") != "retained_immutable_previous"
            or incident.get("fallbackVerified") is not True
            or incident.get("fallbackThroughRecoveryLock") is not True
            or str(incident.get("plugin") or "").casefold() != key
            or incident.get("fallbackPin") != current.get("url")
            or incident.get("previousUrl") != current.get("url")
            or incident.get("previousSourceId") != source
            or incident.get("candidateSourceId") != source
            or normalized_url(fields["url"]["upstream"])
               != normalized_url(incident.get("candidateUrl"))
            or fields["url"]["published"] != current.get("url")
            or type(current.get("fileSize")) is not int
            or current["fileSize"] <= 0
            or DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is None
            or type(incident.get("observedActualSize")) is not int
            or incident["observedActualSize"] <= 0
            or DIGEST_RE.fullmatch(str(incident.get("observedActualSHA256") or "")) is None):
        return False
    if exact_candidate_bytes:
        for field, recorded in (("fileSize", "observedActualSize"),
                                ("fileHash", "observedActualSHA256")):
            if field in fields:
                from_upstream = fields[field]["upstream"]
                expected = incident[recorded]
                if field == "fileHash":
                    if str(from_upstream).lower() != str(expected).lower():
                        return False
                elif from_upstream != expected:
                    return False
    return True


def _known_policy_url_only(drift, current, origin, attestation):
    if not isinstance(attestation, dict) or not _exact_published_differences(drift, current):
        return False
    delta = drift["differences"]
    commit = pinned_commit(current.get("url"))
    if (set(delta) != {"url"} or commit is None
            or attestation.get("authorizationKind") != "trusted_upstream_policy_v1"
            or attestation.get("pinnedIndexVerified") is not True
            or attestation.get("separateBytesVerified") is not True
            or attestation.get("plugin") != identity(current)
            or attestation.get("sourceId") != origin.get("sourceId")
            or attestation.get("url") != current.get("url")
            or attestation.get("version") != current.get("version")
            or attestation.get("fileSize") != current.get("fileSize")
            or str(attestation.get("fileHash") or "").lower()
               != str(current.get("fileHash") or "").lower()
            or str(attestation.get("immutableCommit") or "").lower() != commit[2]
            or normalized_url(attestation.get("originalUrl"))
               != normalized_url(delta["url"]["upstream"])
            or delta["url"]["published"] != current.get("url")
            or origin.get("packageUrl") != current.get("url")
            or type(current.get("fileSize")) is not int
            or current["fileSize"] <= 0
            or DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is None):
        return False
    index = urlparse(str(attestation.get("pinnedIndexUrl") or ""))
    parts = index.path.strip("/").split("/")
    return (
        index.scheme == "https"
        and index.netloc == "raw.githubusercontent.com"
        and not index.query and not index.fragment
        and len(parts) == 4 and parts[-1] == "plugins.json"
        and (parts[0].casefold(), parts[1].casefold(), parts[2].lower()) == commit
    )


def _policy_pin_newer_upstream(drift, current, origin, attestation):
    """A trusted-policy pin stays published while its upstream ships a newer version.

    Only a strictly higher version with new bytes at the attested original URL
    qualifies; the published record must still equal the attested pin exactly. The newer bytes
    are not adopted here: the next guarded build has to verify them.
    """
    if not isinstance(attestation, dict) or not _exact_published_differences(drift, current):
        return False
    delta = drift["differences"]
    commit = pinned_commit(current.get("url"))
    upstream_version = delta.get("version", {}).get("upstream")
    if (not {"url", "version", "fileHash"} <= set(delta) or not set(delta) <= PIN_FIELDS
            or commit is None
            or type(current.get("version")) is not int
            or type(upstream_version) is not int
            or upstream_version <= current["version"]
            or attestation.get("authorizationKind") != "trusted_upstream_policy_v1"
            or attestation.get("pinnedIndexVerified") is not True
            or attestation.get("separateBytesVerified") is not True
            or attestation.get("plugin") != identity(current)
            or attestation.get("sourceId") != origin.get("sourceId")
            or attestation.get("url") != current.get("url")
            or attestation.get("version") != current.get("version")
            or attestation.get("fileSize") != current.get("fileSize")
            or str(attestation.get("fileHash") or "").lower()
               != str(current.get("fileHash") or "").lower()
            or str(attestation.get("immutableCommit") or "").lower() != commit[2]
            or normalized_url(attestation.get("originalUrl"))
               != normalized_url(delta["url"]["upstream"])
            or delta["url"]["published"] != current.get("url")
            or origin.get("packageUrl") != current.get("url")
            or type(current.get("fileSize")) is not int
            or current["fileSize"] <= 0
            or DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is None):
        return False
    index = urlparse(str(attestation.get("pinnedIndexUrl") or ""))
    parts = index.path.strip("/").split("/")
    return (
        index.scheme == "https"
        and index.netloc == "raw.githubusercontent.com"
        and not index.query and not index.fragment
        and len(parts) == 4 and parts[-1] == "plugins.json"
        and (parts[0].casefold(), parts[1].casefold(), parts[2].lower()) == commit
    )


def _repo_file(url):
    parsed = urlparse(str(url or ""))
    parts = parsed.path.strip("/").split("/")
    if (parsed.scheme != "https" or parsed.netloc != "raw.githubusercontent.com"
            or parsed.username or parsed.password or parsed.query or parsed.fragment
            or len(parts) < 4 or not all(parts)):
        return None
    return parts[0].casefold(), parts[1].casefold(), parts[-1]


def _same_bytes_pinned_url(drift, current, origin):
    """Upstream lists the very same version/size/digest at its mutable URL."""
    if not _exact_published_differences(drift, current):
        return False
    delta = drift["differences"]
    pin = pinned_commit(current.get("url"))
    if (pin is None or "url" not in delta or not set(delta) <= {"url", "status"}
            or origin.get("packageUrl") not in (None, current.get("url"))
            or type(current.get("fileSize")) is not int or current["fileSize"] <= 0
            or DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is None):
        return False
    published = _repo_file(current.get("url"))
    upstream = _repo_file(normalized_url(delta["url"]["upstream"]))
    return published is not None and published == upstream


def _previous_source_dropped_pin_held(drift, current, origin, incident):
    """Published source stopped listing the plugin; verified pinned bytes kept."""
    url = current.get("url")
    return (drift.get("problem") == "missing_upstream"
            and isinstance(incident, dict)
            and pinned_commit(url) is not None
            and incident.get("disposition") == "retained_immutable_previous"
            and incident.get("fallbackVerified") is True
            and incident.get("fallbackThroughRecoveryLock") is True
            and str(incident.get("plugin") or "").casefold() == identity(current)
            and incident.get("fallbackPin") == url
            and incident.get("previousUrl") == url
            and incident.get("previousSourceId") == origin.get("sourceId")
            and origin.get("packageUrl") in (None, url)
            and DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is not None)


def _documented_holds(holds, plugins, origins):
    """Return identities of deferred plugins whose hold is fully documented."""
    if len(holds) > MAX_DOCUMENTED_HOLDS:
        return set()
    documented = set()
    for hold in holds:
        key = str(hold.get("plugin") or "").casefold() if isinstance(hold, dict) else ""
        current, origin = plugins.get(key), origins.get(key)
        if (key and current is not None and origin is not None
                and hold.get("reason") == "previous_absent_from_candidate"
                and hold.get("sourceId") == origin.get("sourceId")
                and hold.get("url") == current.get("url")
                and origin.get("packageUrl") in (None, current.get("url"))
                and pinned_commit(current.get("url")) is not None
                and type(current.get("fileSize")) is int and current["fileSize"] > 0
                and DIGEST_RE.fullmatch(str(current.get("fileHash") or "")) is not None):
            documented.add(key)
    return documented


def classify_drift(published, provenance, report, drift):
    """Return known and unexpected ledgers. Invalid report fails closed."""
    plugins = _by_identity(published, identity)
    origins = _by_identity(provenance, origin_identity)
    if set(plugins) != set(origins) or not plugins:
        raise ValueError("Published plugins and provenance are incomplete")
    if not isinstance(report, dict) or not isinstance(drift, list):
        raise ValueError("Missing guarded release and drift records")
    repair_modes = {"byte_identical_repair_only": "BYTE_IDENTICAL_URL_REPAIR_ONLY",
                    "trusted_existing_upgrade_repair_only": "TRUSTED_EXISTING_UPGRADE_REPAIR_ONLY",
                    "reviewed_existing_package_repair_only": "REVIEWED_EXISTING_PACKAGE_REPAIR_ONLY"}
    if report.get("publicationMethod") in repair_modes:
        # A narrow correction is NOT a clean guarded catalog release. Preserve
        # every observed finding and force the rotating audit to remain failed.
        proof = report.get("repairOnly", {})
        residual = proof.get("unresolved")
        if (report.get("releaseEligible") is not False
                or proof.get("mode") != repair_modes[report["publicationMethod"]]
                or proof.get("normalGuardedReleaseAuthorized") is not False
                or proof.get("publishedCount") != len(plugins)
                or report.get("uniquePlugins") != len(plugins)
                or report.get("changes", {}).get("removed") != 0
                or not isinstance(residual, list)
                or any(not isinstance(x, dict) or x.get("plugin") not in plugins for x in residual)
                or len({x["plugin"] for x in residual}) != len(residual)):
            raise ValueError("Incomplete repair-only report")
        return {"known": [], "pendingUntrustedUpstream": [], "unexpected": drift,
                "knownCount": 0, "pendingUntrustedUpstreamCount": 0,
                "unexpectedCount": len(drift),
                "unverifiedMutableHeldCount": len(residual),
                "repairOnlyNotFullRelease": True,
                "independentFullAuditPerformed": False,
                "warning": "Repair-only transaction. All original audit findings remain visible; no full guarded release authorized."}
    if (report.get("releaseEligible") is not True
            or report.get("publicationMethod") != RELEASE_METHOD
            or report.get("uniquePlugins") != len(plugins)
            or report.get("sourceHealth", {}).get("failed") != 0
            or report.get("changes", {}).get("removed") != 0):
        raise ValueError("Missing complete guarded publication assurance")
    incidents = _by_identity(report.get("quarantineIncidents"), lambda r: str(r.get("plugin") or "").casefold())
    approvals = _by_identity(report.get("trustedPolicyUpgrades"), lambda r: str(r.get("plugin") or "").casefold())
    holds = report.get("deferredUnverified")
    if not isinstance(holds, list) or not isinstance(report.get("integrityHealth"), dict):
        raise ValueError("Incomplete guard exception counters")
    if (len(holds) != report["integrityHealth"].get("unverifiedPreviousCarried")
            or len(holds) != len({str(x.get("plugin") or "").casefold() for x in holds if isinstance(x, dict)})):
        raise ValueError("Inconsistent deferred mutable release ledger")
    if report["integrityHealth"].get("pinnedPreviousRecovered") != sum(
        bool(row.get("fallbackThroughRecoveryLock"))
        for row in incidents.values()
        if row.get("disposition") == "retained_immutable_previous"
    ):
        raise ValueError("Pinned previous release evidence count differs from production report")
    documented_holds = _documented_holds(holds, plugins, origins)
    known, pending_new_upstream, unexpected = [], [], []
    seen = set()
    for row in drift:
        if not isinstance(row, dict):
            raise ValueError("Malformed upstream drift evidence")
        key = str(row.get("plugin") or "").casefold()
        if not key or key in seen:
            raise ValueError("Duplicated or missing metadata-drift identity")
        seen.add(key)
        current, origin = plugins.get(key), origins.get(key)
        kind = None
        status_changed = "status" in (row.get("differences") or {})
        if (current is not None and origin is not None
                and row.get("sourceId") == origin.get("sourceId")):
            if (key in documented_holds and row.get("problem") == "missing_upstream"):
                kind = "documented_hold_upstream_dropped_pinned_previous_kept"
            elif _known_verified_hold(row, current, origin, incidents.get(key)):
                kind = ("new_upstream_candidate_untrusted_prior_immutable_pin_held"
                        if status_changed else "immutable_sha256_verified_previous_held")
            elif _known_verified_hold(row, current, origin, incidents.get(key),
                                      exact_candidate_bytes=False):
                # Candidate bytes changed AFTER the last guarded build.
                # The installer still points to the OLD commit-pinned release,
                # independently byte-verified by the guarded release evidence.
                # This is pending UNTRUSTED upstream metadata, not an approval.
                kind = "new_upstream_candidate_untrusted_prior_immutable_pin_held"
            elif _known_policy_url_only(row, current, origin, approvals.get(key)):
                kind = "trusted_upstream_commit_pinned_url_only"
            elif _policy_pin_newer_upstream(row, current, origin, approvals.get(key)):
                kind = "newer_upstream_release_untrusted_policy_pin_held"
            elif _same_bytes_pinned_url(row, current, origin):
                kind = ("new_upstream_status_untrusted_same_bytes_pinned"
                        if status_changed else "same_bytes_commit_pinned_url_only")
            elif _previous_source_dropped_pin_held(row, current, origin, incidents.get(key)):
                kind = "new_upstream_candidate_untrusted_prior_immutable_pin_held"
        item = {"plugin": key, "classification": kind, "originalFinding": row}
        if kind in ("new_upstream_candidate_untrusted_prior_immutable_pin_held",
                    "new_upstream_status_untrusted_same_bytes_pinned",
                    "newer_upstream_release_untrusted_policy_pin_held"):
            pending_new_upstream.append(item)
        elif kind:
            known.append(item)
        else:
            unexpected.append(row)
    return {
        "known": known,
        "pendingUntrustedUpstream": pending_new_upstream,
        "unexpected": unexpected,
        "knownCount": len(known),
        "pendingUntrustedUpstreamCount": len(pending_new_upstream),
        "unexpectedCount": len(unexpected),
        "unverifiedMutableHeldCount": len(holds) - len(documented_holds),
        "documentedHoldCount": len(documented_holds),
        "documentedHolds": sorted(documented_holds),
        "independentFullAuditPerformed": False,
        "warning": (
            "A changed upstream digest is UNTRUSTED, has NOT been adopted, and " 
            "requires normal independent provenance plus byte verification. "
            "Previously verified immutable versions remain pinned rather than promoted. "
            "this rotating monitor does not certify upstream code, provider playback "
            "or a clean full post-publication audit."
        ),
    }
