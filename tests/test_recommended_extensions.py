"""README recommendations: automatic, safe to skip, and never misleading."""
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import recommended_extensions as rec

DAY = 86400
NOW = 1_798_000_000


def entry(name, author="alice", *, category="Movies", days=1, weeks=4, stars=50, part="source", **fields):
    plugin = {"internalName": name, "status": 1, "language": "en", "tvTypes": ["Movie"],
              "url": f"https://raw.githubusercontent.com/{author}/repo/builds/{name}.cs3", **fields}
    origin = {"plugin": name, "originalName": name, "category": category,
              "sourceRepository": f"https://github.com/{author}/repo", "packageUrl": plugin["url"]}
    repo = {"stars": stars, part: {name.casefold(): {"last": NOW - days * DAY, "weeks": weeks}}}
    return plugin, origin, (f"{author}/repo", repo)


def ranked(*entries, versions=None):
    repos = {}
    for _, _, (slug, repo) in entries:
        merged = repos.setdefault(slug, {"stars": repo["stars"], "source": {}, "packages": {}})
        for part in ("source", "packages"):
            merged[part].update(repo.get(part, {}))
    return rec.rank([e[0] for e in entries], [e[1] for e in entries],
                    {"versions": versions or {}, "repositories": repos}, NOW)


class EvidenceTests(unittest.TestCase):
    def test_source_changes_count_only_for_their_own_extension(self):
        found = rec.source_updates("@100\n\nAlpha/src/main/A.kt\nREADME.md\n@200\n\next/Beta/src/B.kt\n")
        self.assertEqual({k: sorted(v) for k, v in found.items()}, {"alpha": [100], "beta": [200]})

    def test_mass_rebuilds_are_not_updates(self):
        log = "@100\n\n" + "\n".join(f"P{i}.cs3" for i in range(6)) + "\n@200\n\nP1.cs3\nplugins.json\n"
        self.assertEqual(dict(rec.package_updates(log)), {"p1": {200}})

    def test_version_history_counts_increases_only(self):
        history = [(1, [{"internalName": "A", "version": 2}]), (2, [{"internalName": "A", "version": 1}]),
                   (3, []), (4, [{"internalName": "A", "version": 3}, {"internalName": "B", "version": 9}])]
        self.assertEqual(dict(rec.version_updates(history)), {"a": {4}})

    def test_old_updates_are_ignored_and_weeks_are_distinct(self):
        self.assertIsNone(rec.summarize([NOW - 400 * DAY], NOW))
        week = (NOW // rec.WEEK) * rec.WEEK
        self.assertEqual(rec.summarize([week, week + 5, week - 5], NOW), {"last": week + 5, "weeks": 2})

    def test_failed_download_reuses_the_previous_evidence(self):
        old = {"repositories": {"alice/repo": {"stars": 7, "source": {"a": {"last": 1, "weeks": 1}}}},
               "versions": {"a": {"last": 1, "weeks": 1}}}
        failure = subprocess.CalledProcessError(128, "git")
        with patch.object(rec, "_git", side_effect=failure), \
                patch.object(rec, "_stars", side_effect=OSError("offline")):
            result = rec.collect([entry("A")[1]], old, NOW)
        self.assertEqual({k: result[k] for k in old}, old)


class RankingTests(unittest.TestCase):
    def test_only_working_general_audience_extensions_qualify(self):
        rows = ranked(entry("Good"), entry("Down", status=0), entry("Beta", status=3),
                      entry("Adult", category="Adult"), entry("Mixed", tvTypes=["Movie", "NSFW"]),
                      entry("Stale", days=366), entry("Neglected", days=300, weeks=1, stars=5))
        self.assertEqual([r["name"] for r in rows], ["Good"])

    def test_each_signal_raises_the_score(self):
        base = ranked(entry("A", days=60, weeks=3, stars=10))[0]["score"]
        for better in ({"days": 1}, {"weeks": 10}, {"stars": 400}):
            self.assertGreater(ranked(entry("A", **{"days": 60, "weeks": 3, "stars": 10, **better}))[0]["score"], base)
        self.assertEqual(ranked(entry("A", days=0, weeks=50, stars=9999))[0]["score"], 100)

    def test_our_own_adoption_date_never_replaces_the_authors(self):
        versions = {"a": {"last": NOW, "weeks": 9}, "b": {"last": NOW - 5 * DAY, "weeks": 1}}
        unseen = entry("B")
        unseen[2][1]["source"] = {}
        rows = {r["name"]: r["updated"] for r in ranked(entry("A", days=30), unseen, versions=versions)}
        self.assertEqual(rows, {"A": NOW - 30 * DAY, "B": NOW - 5 * DAY})

    def test_two_per_author_unless_nobody_else_qualifies(self):
        many = [entry(f"A{i}", days=i) for i in range(6)]
        mixed = rec.shortlist(ranked(*many, *(entry(f"B{i}", f"bob{i}", days=90) for i in range(4))))
        self.assertEqual([r["author"] for r in mixed].count("alice"), 2)
        self.assertEqual(len(rec.shortlist(ranked(*many))), 5)


class ReadmeTests(unittest.TestCase):
    README = "# Title\n\n" + rec.ANCHOR + "\n\nbody\n"

    def test_lists_are_placed_before_the_dashboard_with_the_playback_notice(self):
        text = rec.insert(self.README, rec.render(ranked(*(entry(f"P{i}|x", f"u{i}") for i in range(7)))))
        self.assertLess(text.index(rec.HEADING), text.index(rec.ANCHOR))
        self.assertIn("does not test playback", text)
        self.assertIn(r"**P0\|x** | English |", text)
        self.assertEqual(text.count("| 5 |"), 2)
        self.assertNotIn("| 6 |", text)

    def test_groups_too_small_to_rank_are_left_out(self):
        self.assertEqual(rec.render(ranked(entry("A"), entry("B"))), "")
        self.assertEqual(rec.insert(self.README, ""), self.README)

    def test_never_inserted_twice_or_in_an_unknown_layout(self):
        once = rec.insert(self.README, rec.HEADING + "\n")
        for readme in (once, "# Title\n"):
            with self.assertRaises(ValueError):
                rec.insert(readme, "section")


if __name__ == "__main__":
    unittest.main()
