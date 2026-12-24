#!/usr/bin/env python3
"""Hold trusted publisher upgrades until they have survived a waiting period.

A version is released only after it has stayed the publisher's current release,
with the same SHA-256, for the whole period. A newer version or changed bytes
restart the clock, and a withdrawn version is forgotten, so a bad release that
is quickly replaced is never published. Versions undone by the maintainer
(plugin_rollbacks.json) stay blocked. First-seen times come from our own runs,
never from publisher-controlled dates.
"""
import json
from datetime import datetime, timedelta, timezone

STATE_FILE = "upgrade-waiting.json"
SCHEMA = "upgrade_waiting_v1"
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
    """Return {plugin: record}. A missing file means nothing has waited yet."""
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("schema") != SCHEMA
            or not isinstance(data.get("waiting"), list)):
        raise ValueError("Invalid upgrade waiting state")
    records = {}
    for row in data["waiting"]:
        if (not isinstance(row, dict) or not isinstance(row.get("plugin"), str)
                or not row["plugin"] or row["plugin"] in records
                or type(row.get("version")) is not int
                or type(row.get("restarts")) is not int
                or not all(isinstance(row.get(f), str) for f in ("sourceId", "fileHash"))):
            raise ValueError("Invalid or duplicated upgrade waiting record")
        _time(row.get("firstSeen"))
        records[row["plugin"]] = row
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

    def hold_reason(self, key, source_id, item):
        """Record this version as seen now; return why it must wait, or None."""
        if item["version"] <= self.blocked.get(key, -1):
            return "undone by the maintainer"
        old = self.previous.get(key)
        same_plugin = old is not None and old["sourceId"] == source_id
        if (same_plugin and old["version"] == item["version"]
                and old["fileHash"].lower() == item["fileHash"].lower()):
            record = dict(old)
        else:
            record = {
                "plugin": key, "sourceId": source_id, "version": item["version"],
                "fileHash": item["fileHash"],
                "firstSeen": self.now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "restarts": old["restarts"] + 1 if same_plugin else 0,
            }
        self.current[key] = record
        ready_at = _time(record["firstSeen"]) + self.period
        if self.now < ready_at:
            return "waiting until " + ready_at.strftime("%Y-%m-%d %H:%M UTC")
        if self.released >= self.limit:
            return "waited long enough, but this run's release limit is reached"
        return None

    def mark_released(self):
        self.released += 1

    def state(self):
        return {"schema": SCHEMA, "hours": int(self.period.total_seconds() // 3600),
                "waiting": [self.current[k] for k in sorted(self.current)]}
