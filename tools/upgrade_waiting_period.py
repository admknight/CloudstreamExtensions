#!/usr/bin/env python3
"""Hold trusted publisher upgrades until they have survived a waiting period.

Every version has its own clock, so a plugin that is updated daily still moves
forward: the newest version that has finished waiting is released, even when the
publisher already offers a newer one. The publisher commit is recorded when a
version is first seen, because its file must come from there once superseded.

A version is forgotten when the publisher withdraws it (goes back to a lower
version) or swaps its bytes. Versions undone by the maintainer
(plugin_rollbacks.json) stay blocked. First-seen times come from our own runs,
never from publisher-controlled dates.
"""
import json
import re
from datetime import datetime, timedelta, timezone

STATE_FILE = "upgrade-waiting.json"
SCHEMA = "upgrade_waiting_v2"
# One record per plugin and no commit; read once when moving to v2.
OLD_SCHEMA = "upgrade_waiting_v1"
COMMIT = re.compile(r"[a-f0-9]{40}")
# Finished versions kept per plugin: the newest, plus one in case it is gone.
KEEP_FINISHED = 2
DEFAULT_HOURS = 48
# finalize_guarded_release.py refuses a release that updates more than a fifth
# of the catalog. Releasing in batches keeps many matured upgrades from
# stopping the daily build.
MAX_PER_RUN = 75


def waiting_hours(policy):
    hours = policy.get("waitingHours", DEFAULT_HOURS)
    if type(hours) is not int or not 24 <= hours <= 720:
        raise ValueError("waitingHours must be a whole number from 24 to 720")
    return hours


def _time(value):
    parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Waiting record time lacks a time zone")
    return parsed


def load_state(path):
    """Return {plugin: [records]}. A missing file means nothing has waited yet."""
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("schema") not in (SCHEMA, OLD_SCHEMA)
            or not isinstance(data.get("waiting"), list)):
        raise ValueError("Invalid upgrade waiting state")
    records = {}
    for row in data["waiting"]:
        if (not isinstance(row, dict) or not isinstance(row.get("plugin"), str)
                or not row["plugin"] or type(row.get("version")) is not int
                or not all(isinstance(row.get(f), str) for f in ("sourceId", "fileHash"))):
            raise ValueError("Invalid upgrade waiting record")
        commit = row.get("commit")
        if commit is not None and (not isinstance(commit, str) or not COMMIT.fullmatch(commit)):
            raise ValueError("Invalid publisher commit in upgrade waiting record")
        _time(row.get("firstSeen"))
        versions = records.setdefault(row["plugin"], [])
        if any(old["version"] == row["version"] for old in versions):
            raise ValueError("Duplicated upgrade waiting record")
        versions.append({**{f: row[f] for f in (
            "plugin", "sourceId", "version", "fileHash", "firstSeen")}, "commit": commit})
    return records


class WaitingPeriod:
    def __init__(self, records, hours, blocked=None, now=None, limit=MAX_PER_RUN):
        self.previous = records
        self.period = timedelta(hours=hours)
        self.blocked = blocked or {}
        self.now = now or datetime.now(timezone.utc)
        self.limit = limit
        self.current = {}
        self.released = 0

    def _ready_at(self, record):
        return _time(record["firstSeen"]) + self.period

    def observe(self, key, source_id, item, *, commit=None, published=-1):
        """Record the publisher's current version; return finished ones, newest first.

        `commit` is a publisher commit already checked to list exactly this item.
        """
        floor = max(published, self.blocked.get(key, -1))
        rows = [dict(row) for row in self.previous.get(key, [])
                if row["sourceId"] == source_id and floor < row["version"] <= item["version"]]
        same = [row for row in rows if row["version"] == item["version"]
                and row["fileHash"].lower() == item["fileHash"].lower()]
        rows = [row for row in rows if row["version"] < item["version"]] + same
        if same:
            same[0]["commit"] = same[0]["commit"] or commit
        elif item["version"] > floor:
            rows.append({
                "plugin": key, "sourceId": source_id, "version": item["version"],
                "fileHash": item["fileHash"],
                "firstSeen": self.now.strftime("%Y-%m-%dT%H:%M:%SZ"), "commit": commit,
            })
        rows.sort(key=lambda row: -row["version"])
        finished = [row for row in rows if self.now >= self._ready_at(row)][:KEEP_FINISHED]
        waiting = [row for row in rows if self.now < self._ready_at(row)]
        self.current[key] = waiting + finished
        return finished

    def reason(self, key, item):
        """Why nothing of this plugin can be released in this run, or None."""
        if item["version"] <= self.blocked.get(key, -1):
            return "undone by the maintainer"
        rows = self.current[key]
        if not any(self.now >= self._ready_at(row) for row in rows):
            return "waiting until " + min(map(self._ready_at, rows)).strftime("%Y-%m-%d %H:%M UTC")
        if self.released >= self.limit:
            return "waited long enough, but this run's release limit is reached"
        return None

    def hold_reason(self, key, source_id, item):
        """Why exactly this version must wait, or None."""
        finished = self.observe(key, source_id, item)
        reason = self.reason(key, item)
        if reason is None and all(row["version"] != item["version"] for row in finished):
            row = next(row for row in self.current[key] if row["version"] == item["version"])
            return "waiting until " + self._ready_at(row).strftime("%Y-%m-%d %H:%M UTC")
        return reason

    def mark_released(self):
        self.released += 1

    def state(self):
        return {"schema": SCHEMA, "hours": int(self.period.total_seconds() // 3600),
                "waiting": [row for key in sorted(self.current)
                            for row in sorted(self.current[key], key=lambda r: r["version"])]}
