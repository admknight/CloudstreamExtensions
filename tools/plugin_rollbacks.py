#!/usr/bin/env python3
"""Undo a published plugin update.

"plan" finds the plugin's last different, lower version in the builds branch
history, checks its commit-pinned bytes again, and records it in
plugin_rollbacks.json. "apply" runs before the guarded build and puts that
exact entry back into the previous snapshot, so every later gate treats it as
the published version. The undone version and anything older stay blocked from
automatic upgrades; a newer version must pass the waiting period.

CloudStream only installs a higher version number, so devices that already
have the undone version keep it until a newer one is published.
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from audit_package_integrity import plugin_identity, verify_package
from plan_per_plugin_selection import verified_immutable_previous

POLICY = "maintainer_rollback_v1"
HISTORY_LIMIT = 100


def _source_key(row):
    return str(row.get("plugin") or row.get("originalName") or "").strip().casefold()


def load_rollbacks(data):
    if (not isinstance(data, dict) or data.get("policy") != POLICY
            or not isinstance(data.get("rollbacks"), list)):
        raise ValueError("Invalid plugin rollback file")
    records = {}
    for row in data["rollbacks"]:
        if not isinstance(row, dict):
            raise ValueError("Rollback records must be objects")
        key, entry, source = row.get("plugin"), row.get("restore"), row.get("restoreProvenance")
        if (not isinstance(key, str) or not key or key != key.strip().casefold()
                or key in records or type(row.get("undoneVersion")) is not int
                or not isinstance(row.get("undoneHash"), str)
                or not isinstance(row.get("reason"), str) or not row["reason"].strip()
                or not isinstance(entry, dict) or not isinstance(source, dict)
                or plugin_identity(entry) != key or _source_key(source) != key
                or type(entry.get("version")) is not int
                or entry["version"] >= row["undoneVersion"]
                or source.get("sourceId") != row.get("sourceId")
                or source.get("packageUrl") != entry.get("url")):
            raise ValueError(f"Invalid or duplicated rollback record: {key}")
        records[key] = row
    return records


def blocked_versions(records):
    return {key: row["undoneVersion"] for key, row in records.items()}


def apply(plugins, provenance, records):
    """Return (plugins, provenance, applied keys); inputs are not changed."""
    plugins, provenance = list(plugins), list(provenance)
    at = {plugin_identity(p): i for i, p in enumerate(plugins)}
    source_at = {_source_key(r): i for i, r in enumerate(provenance)}
    if len(at) != len(plugins) or len(source_at) != len(provenance) or set(at) != set(source_at):
        raise ValueError("Published plugins and provenance do not reconcile")
    applied = []
    for key, row in records.items():
        if key not in at:
            continue
        entry, source = plugins[at[key]], provenance[source_at[key]]
        if (entry.get("version") != row["undoneVersion"]
                or str(entry.get("fileHash") or "").lower() != row["undoneHash"].lower()
                or source.get("sourceId") != row["sourceId"]):
            continue  # Already undone, or replaced by a later version.
        plugins[at[key]] = row["restore"]
        provenance[source_at[key]] = row["restoreProvenance"]
        applied.append(key)
    return plugins, provenance, applied


def plan(names, reason, plugins, provenance, history, approvals, *,
         earlier=None, checker=verify_package, today=None):
    """Return one rollback record per name, or raise if any cannot be undone."""
    keys = list(dict.fromkeys(n.strip().casefold() for n in names if n.strip()))
    if not keys or not reason.strip():
        raise ValueError("Give at least one plugin name and a reason")
    current = {plugin_identity(p): p for p in plugins}
    sources = {_source_key(r): r for r in provenance}
    for key in keys:
        if key not in current or key not in sources:
            raise ValueError(f"{key} is not in the published catalog")
        if any(str(a.get("plugin") or "").strip().casefold() == key
               and a.get("version") == current[key].get("version")
               for a in approvals):
            raise ValueError(f"{key} was approved by hand in trusted_binary_approvals.json; "
                             "remove that approval first or it would be published again")
    undone = {(k, r["undoneVersion"], r["undoneHash"].lower()) for k, r in (earlier or {}).items()}
    found, problems = {}, {}
    for old_plugins, old_provenance in history:
        old = {plugin_identity(p): p for p in old_plugins}
        old_sources = {_source_key(r): r for r in old_provenance}
        for key in keys:
            entry, source = old.get(key), old_sources.get(key)
            if (key in found or not entry or not source
                    or type(entry.get("version")) is not int
                    or entry["version"] >= current[key]["version"]
                    or source.get("sourceId") != sources[key].get("sourceId")
                    or source.get("packageUrl") != entry.get("url")
                    or entry.get("url") in problems.get(key, {})
                    or (key, entry["version"], str(entry.get("fileHash") or "").lower()) in undone):
                continue
            verified, why = verified_immutable_previous(entry, source, checker)
            if verified:
                found[key] = (entry, source)
            else:
                problems.setdefault(key, {})[entry.get("url")] = why
        if len(found) == len(keys):
            break
    missing = [k for k in keys if k not in found]
    if missing:
        raise ValueError("No verified older version found for: " + "; ".join(
            k + (" (" + ", ".join(sorted(set(problems[k].values()))) + ")" if k in problems else "")
            for k in missing))
    return [{
        "plugin": key, "sourceId": sources[key]["sourceId"],
        "undoneVersion": current[key]["version"], "undoneHash": current[key]["fileHash"],
        "reason": reason.strip(),
        "undoneAt": today or datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "restore": found[key][0], "restoreProvenance": found[key][1],
    } for key in keys]


def git_history(folder):
    def git(*args):
        return subprocess.run(["git", "-C", str(folder), *args], check=True,
                              capture_output=True).stdout.decode("utf-8")
    for commit in git("log", f"-{HISTORY_LIMIT}", "--format=%H", "--", "plugins.json").split():
        yield (json.loads(git("show", commit + ":plugins.json")),
               json.loads(git("show", commit + ":provenance.json")))


def _read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "apply"):
        command = commands.add_parser(name)
        command.add_argument("--builds-dir", required=True, type=Path)
        command.add_argument("--rollbacks", required=True, type=Path)
        if name == "plan":
            command.add_argument("--plugins", required=True, help="Comma-separated internal names")
            command.add_argument("--reason", required=True)
            command.add_argument("--approvals", required=True, type=Path)
    args = parser.parse_args(argv)
    data = _read(args.rollbacks)
    records = load_rollbacks(data)
    plugins_path = args.builds_dir / "plugins.json"
    provenance_path = args.builds_dir / "provenance.json"
    plugins, provenance = _read(plugins_path), _read(provenance_path)
    if args.command == "apply":
        plugins, provenance, applied = apply(plugins, provenance, records)
        if applied:
            _write(plugins_path, plugins)
            _write(provenance_path, provenance)
        for key in applied:
            print(f"- **{key}** v{records[key]['undoneVersion']} undone, "
                  f"back to v{records[key]['restore']['version']}: "
                  + " ".join(records[key]["reason"].split()))
        if not applied:
            print("- None applied in this run.")
        return 0
    new = plan(args.plugins.split(","), args.reason, plugins, provenance,
               git_history(args.builds_dir), _read(args.approvals), earlier=records)
    records.update({row["plugin"]: row for row in new})
    data["rollbacks"] = [records[k] for k in sorted(records)]
    load_rollbacks(data)
    _write(args.rollbacks, data)
    for row in new:
        print(f"{row['plugin']}: v{row['undoneVersion']} -> v{row['restore']['version']}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        print("Rollback refused: " + str(error), file=sys.stderr)
        sys.exit(1)
