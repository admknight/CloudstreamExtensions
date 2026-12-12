#!/usr/bin/env python3
"""Apply exact, reviewed plugin retirements to the previous published snapshot.

The guarded release never removes a published plugin by itself. When a
plugin's only upstream has been deleted, the maintainer records an exact
retirement in reviewed_plugin_retirements.json. This tool removes those
identities from the *previous* snapshot (plugins.json and provenance.json in
the checked-out builds directory) before the guarded build runs, so every
later gate still enforces "no removal" for all other plugins.

An entry is retired only when:
* the published record matches the reviewed version, size, hash and URL;
* the published provenance points to the same source and package URL;
* the package URL answers HTTP 404 or 410 right now (with --check-urls).
Anything else fails closed. Identities already absent are skipped, so the
step is idempotent after publication.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

GONE_STATUSES = {404, 410}


def identity(record):
    key = record.get("internalName") or record.get("name") or record.get("plugin")
    return str(key).casefold() if key else None


def http_status(url, timeout=30):
    request = urllib.request.Request(url, method="GET",
                                     headers={"User-Agent": "MegaRepo-retirement-check"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code


def load_retirements(data):
    if not isinstance(data, dict) or data.get("policy") != "reviewed_retirement_v1":
        raise ValueError("Unknown retirement policy file")
    entries = data.get("retirements")
    if not isinstance(entries, list):
        raise ValueError("Retirements must be a list")
    seen = set()
    for entry in entries:
        key = identity(entry)
        if not key or key in seen:
            raise ValueError("Missing or duplicate retirement identity")
        for field in ("sourceId", "version", "fileSize", "fileHash", "url",
                      "reason", "reviewedBy", "reviewedAt"):
            if entry.get(field) in (None, ""):
                raise ValueError(f"Retirement {key} lacks {field}")
        seen.add(key)
    return entries


def apply(plugins, provenance, entries, status_of=None):
    """Return (kept_plugins, kept_provenance, applied, skipped)."""
    if not isinstance(plugins, list) or not isinstance(provenance, list):
        raise ValueError("Published plugins/provenance must be lists")
    by_key = {identity(p): p for p in plugins}
    prov_by_key = {identity(r): r for r in provenance}
    if len(by_key) != len(plugins) or len(prov_by_key) != len(provenance) \
            or set(by_key) != set(prov_by_key):
        raise ValueError("Published plugins and provenance do not reconcile")
    applied, skipped = [], []
    for entry in entries:
        key = identity(entry)
        published = by_key.get(key)
        if published is None:
            skipped.append(entry["plugin"])
            continue
        source = prov_by_key[key]
        mismatches = [f for f in ("version", "fileSize", "fileHash", "url")
                      if published.get(f) != entry[f]]
        if source.get("sourceId") != entry["sourceId"]:
            mismatches.append("sourceId")
        if source.get("packageUrl") not in (None, entry["url"]):
            mismatches.append("packageUrl")
        if mismatches:
            raise ValueError(f"Published {entry['plugin']} differs from its reviewed "
                             f"retirement record: {', '.join(mismatches)}")
        if status_of is not None:
            status = status_of(entry["url"])
            if status not in GONE_STATUSES:
                raise ValueError(f"{entry['plugin']} package is not confirmed gone "
                                 f"(HTTP {status}); refusing to retire it")
        applied.append({"plugin": entry["plugin"], "version": entry["version"],
                        "url": entry["url"], "reason": entry["reason"],
                        "reviewedAt": entry["reviewedAt"]})
    retired = {identity(a) for a in applied}
    kept = [p for p in plugins if identity(p) not in retired]
    kept_provenance = [r for r in provenance if identity(r) not in retired]
    return kept, kept_provenance, applied, skipped


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous-dir", required=True, type=Path)
    parser.add_argument("--retirements", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--check-urls", action="store_true")
    args = parser.parse_args(argv)
    plugins_path = args.previous_dir / "plugins.json"
    provenance_path = args.previous_dir / "provenance.json"
    plugins = json.loads(plugins_path.read_text())
    provenance = json.loads(provenance_path.read_text())
    entries = load_retirements(json.loads(args.retirements.read_text()))
    kept, kept_provenance, applied, skipped = apply(
        plugins, provenance, entries,
        status_of=http_status if args.check_urls else None)
    if len(kept) < 50:
        raise ValueError("Retirement would leave fewer than 50 plugins")
    if applied:
        plugins_path.write_text(json.dumps(kept, indent=2, ensure_ascii=False) + "\n")
        provenance_path.write_text(
            json.dumps(kept_provenance, indent=2, ensure_ascii=False) + "\n")
    report = {"previousCount": len(plugins), "remainingCount": len(kept),
              "retired": applied, "alreadyAbsent": skipped,
              "urlsChecked": bool(args.check_urls)}
    args.report.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        print("Retirement refused: " + str(error), file=sys.stderr)
        sys.exit(1)
