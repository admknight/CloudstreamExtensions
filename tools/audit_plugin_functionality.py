#!/usr/bin/env python3
"""Read-only coverage inventory. Metadata/source observations are not runtime proof."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

DIGEST = re.compile(r"sha256-[0-9a-f]{64}\Z")
REVISION = re.compile(r"[0-9a-f]{40}\Z")
METHODS = ("getMainPage", "search", "load", "loadLinks")
# A textual observation, never a Kotlin semantic analysis or a package check.
MAIN_API = re.compile(r"\bclass\s+\w+\s*:\s*MainAPI\s*\(")
METHOD = re.compile(r"\boverride\s+(?:suspend\s+)?fun\s+(\w+)\s*\(")


def local_observations(root):
    root = Path(root).resolve()
    found = {}
    for path in sorted(root.glob("*/src/main/kotlin/**/*.kt")):
        text = path.read_text(encoding="utf-8")
        if MAIN_API.search(text):
            module = path.relative_to(root).parts[0]
            found.setdefault(module.casefold(), []).append({
                "path": path.relative_to(root).as_posix(),
                "textualOverrides": sorted(set(METHOD.findall(text)) & set(METHODS)),
            })
    return found


def unique_index(rows, field):
    out = {}
    if not isinstance(rows, list):
        raise ValueError("Expected array")
    for row in rows:
        raw = row.get(field)
        if not isinstance(raw, str) or not raw.strip() or raw.casefold() in out:
            raise ValueError("Missing or duplicate identity: " + str(raw))
        out[raw.casefold()] = row
    return out


def inventory(plugins, provenance, root, catalog_revision, source_revision):
    if not REVISION.fullmatch(catalog_revision) or not REVISION.fullmatch(source_revision):
        raise ValueError("Full commit revisions required")
    catalog = unique_index(plugins, "internalName")
    origins = unique_index(provenance, "plugin")
    if set(catalog) != set(origins):
        raise ValueError("Catalog/provenance identities differ")
    local = local_observations(root)
    entries = []
    for key, plugin in sorted(catalog.items()):
        origin = origins[key]
        version, digest, size = (plugin.get(k) for k in ("version", "fileHash", "fileSize"))
        if (type(version) is not int or type(size) is not int or size <= 0
                or not isinstance(digest, str) or not DIGEST.fullmatch(digest)):
            raise ValueError("Invalid package metadata: " + key)
        if (version != origin.get("selectedVersion") or plugin.get("url") != origin.get("packageUrl")
                or not isinstance(plugin.get("url"), str) or not origin.get("sourceId")):
            raise ValueError("Catalog/provenance package mismatch: " + key)
        # Never associate unrelated upstream packages with similarly named local source.
        files = local.get(key, []) if origin["sourceId"] == "adam-custom" else []
        if files:
            flag = ("loadLinks_override_not_observed" if not any(
                "loadLinks" in f["textualOverrides"] for f in files)
                else "loadLinks_override_observed")
        else:
            flag = "local_source_not_assessed"
        entries.append({
            "plugin": plugin["internalName"], "sourceId": origin["sourceId"],
            "version": version, "fileHash": digest, "packageUrl": plugin["url"],
            "publishedStatus": plugin.get("status"), "tvTypes": plugin.get("tvTypes", []),
            "provenanceMatch": True, "digestDeclared": True,
            "localSourceObservation": flag, "localSourceFiles": files,
            "runtimeStatus": "NOT_TESTED",
        })
    return {
        "catalogRevision": catalog_revision, "sourceRevision": source_revision,
        "publicationAffected": False, "pluginCount": len(entries),
        "selectedSourceCount": len({row["sourceId"] for row in entries}),
        "publishedStatusCounts": dict(Counter(str(row["publishedStatus"]) for row in entries)),
        "sourceObservationCounts": dict(Counter(row["localSourceObservation"] for row in entries)),
        "runtimeStatusCounts": dict(Counter(row["runtimeStatus"] for row in entries)),
        "limitations": [
            "Digest declaration and matching provenance are metadata checks, not verification of downloaded bytes.",
            "Source text is from sourceRevision, not asserted to match the published binary.",
            "Textual method discovery is advisory and cannot prove behavior or absence of inherited implementations.",
            "No extension was installed, executed, or playback tested. NOT_TESTED does not mean failed.",
            "No release, retirement, or repair is authorized by this report.",
        ],
        "plugins": entries,
    }


def markdown(report):
    lines = [
        "# Plugin functionality coverage (read-only)", "",
        f"Catalog: `{report['catalogRevision']}` · Source: `{report['sourceRevision']}`", "",
        f"Published packages: **{report['pluginCount']}** · Selected sources: **{report['selectedSourceCount']}**",
        "", "## Published status (metadata only)", "",
    ]
    lines.extend(f"- Status {key}: {count}" for key, count in sorted(report["publishedStatusCounts"].items()))
    lines.extend(["", "## Local source observations", ""])
    lines.extend(f"- {key}: {count}" for key, count in sorted(report["sourceObservationCounts"].items()))
    lines.extend(["", "## Runtime coverage", ""])
    lines.extend(f"- {key}: {count}" for key, count in report["runtimeStatusCounts"].items())
    lines.extend(["", "## Limitations", ""] + ["- " + item for item in report["limitations"]])
    lines.extend(["", "## Local modules", "", "| Package | Source observation | Runtime |",
                  "| --- | --- | --- |"])
    for row in report["plugins"]:
        if row["localSourceFiles"]:
            lines.append(f"| {row['plugin']} | {row['localSourceObservation']} | {row['runtimeStatus']} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("plugins", "provenance", "root", "catalog-revision", "source-revision", "json", "markdown"):
        parser.add_argument("--" + flag, required=True)
    args = parser.parse_args()
    report = inventory(
        json.loads(Path(args.plugins).read_text()), json.loads(Path(args.provenance).read_text()),
        args.root, args.catalog_revision, args.source_revision,
    )
    for path, data in ((args.json, json.dumps(report, indent=2) + "\n"), (args.markdown, markdown(report))):
        Path(path).write_text(data, encoding="utf-8")


if __name__ == "__main__":
    main()
