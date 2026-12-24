#!/usr/bin/env python3
"""Add automatic "Recommended extensions" lists to the generated README.

Nothing is hand-picked and nobody can vote, so the lists rank public signs that
an extension is looked after. They do NOT measure playback, and they never
change which packages are published.

Score (0-100):
  40  how recently the extension was updated (halves every 90 days)
  30  in how many different weeks of the last year it was updated (12+ = full)
  30  GitHub stars of its author's repository (500+ = full, logarithmic)

An update is a change to the extension's own source folder or a new package in
the author's `builds` branch. Only when the author's repository shows neither
does a version increase in this catalog count, dated when it arrived here. Weeks are counted instead of commits so authors who commit often, or
who keep their source private, are compared on similar terms.

Evidence that cannot be fetched is reused from the previous run.
"""
import argparse
import json
import math
import os
import re
import subprocess
import tempfile
import time
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote

OWN_REPO = "admknight/cloudstreamextensions"
YEAR = 365 * 86400
WEEK = 7 * 86400
TOP = 5
MIN_ENTRIES = 3
MIN_SCORE = 40
MAX_PER_AUTHOR = 2
# A commit that rebuilds many packages at once says nothing about any one of them.
MAX_PACKAGES_PER_UPDATE = 5
ANCHOR = "## 📊 Current dashboard"
HEADING = "## ⭐ Recommended extensions"
SECTIONS = (("Movies", "🎬"), ("Anime", "🌸"), ("Asian", "🏮"), ("Live", "📡"), ("Tools", "🛠️"))
LANGUAGES = (
    ("en", "English"), ("hi", "Hindi"), ("id", "Indonesian"), ("ar", "Arabic"),
    ("tr", "Turkish"), ("mx", "Spanish (Latin America)"), ("ta", "Tamil"),
    ("uk", "Ukrainian"), ("it", "Italian"), ("bn", "Bengali"),
)
# Named in the section lists, but too few extensions for a list of their own.
OTHER_LANGUAGES = {"fr": "French", "de": "German", "es": "Spanish", "zh": "Chinese", "ru": "Russian",
                   "vi": "Vietnamese", "th": "Thai", "te": "Telugu", "pt-br": "Portuguese (Brazil)",
                   "pl": "Polish", "ko": "Korean", "fil": "Filipino"}
SLUG_RE = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")


def identity(row):
    return str(row.get("internalName") or row.get("plugin") or row.get("name") or "").strip().casefold()


def repo_slug(url):
    match = SLUG_RE.match(str(url or ""))
    return "/".join(match.groups()).casefold() if match else None


def author_repos(origin):
    """The author's own repositories, best evidence first. Never this catalog."""
    slugs = [repo_slug(origin.get(k)) for k in ("sourceRepository", "originalRepositoryUrl")]
    return [s for s in dict.fromkeys(slugs) if s and s != OWN_REPO]


def package_name(url):
    return unquote(str(url or "").rsplit("/", 1)[-1]).casefold().removesuffix(".cs3")


def parse_log(text):
    """Yield (timestamp, paths) from `git log --format=@%ct --name-only`."""
    stamp, paths = None, []
    for line in text.splitlines():
        if re.fullmatch(r"@\d+", line):
            if stamp is not None:
                yield stamp, paths
            stamp, paths = int(line[1:]), []
        elif line:
            paths.append(line)
    if stamp is not None:
        yield stamp, paths


def source_updates(log):
    """Changes to each extension's own `<name>/src/...` folder."""
    found = defaultdict(set)
    for stamp, paths in parse_log(log):
        modules = set()
        for path in paths:
            parts = path.split("/")
            if "src" in parts[1:]:
                modules.add(parts[parts.index("src", 1) - 1].casefold())
        if len(modules) <= MAX_PACKAGES_PER_UPDATE:
            for module in modules:
                found[module].add(stamp)
    return found


def package_updates(log):
    """New `.cs3` packages in an author's release branch."""
    found = defaultdict(set)
    for stamp, paths in parse_log(log):
        packages = {p.rsplit("/", 1)[-1][:-4].casefold() for p in paths if p.endswith(".cs3")}
        if len(packages) <= MAX_PACKAGES_PER_UPDATE:
            for package in packages:
                found[package].add(stamp)
    return found


def version_updates(snapshots):
    """Version increases between consecutive (timestamp, catalog) snapshots."""
    current, found = {}, defaultdict(set)
    for stamp, catalog in snapshots:
        for row in catalog:
            key, version = identity(row), row.get("version")
            if type(version) is not int:
                continue
            if key in current and version > current[key]:
                found[key].add(stamp)
            current[key] = version
    return found


def summarize(stamps, now):
    recent = [s for s in stamps if now - YEAR <= s <= now + 86400]
    if not recent:
        return None
    return {"last": max(recent), "weeks": len({s // WEEK for s in recent})}


def combine(*parts):
    parts = [p for p in parts if p]
    if not parts:
        return None
    return {"last": max(p["last"] for p in parts), "weeks": max(p["weeks"] for p in parts)}


# ---------------------------------------------------------------- collection

def _git(*args, timeout=90, text=True):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    done = subprocess.run(["git", "-c", "core.quotePath=false", *args], check=True,
                          capture_output=True, timeout=timeout, env=env)
    return done.stdout.decode("utf-8", "replace") if text else done.stdout


def _clone(slug, folder, now, *extra):
    since = time.strftime("%Y-%m-%d", time.gmtime(now - YEAR))
    _git("clone", "-q", "--bare", "--single-branch", f"--shallow-since={since}",
         *extra, f"https://github.com/{slug}", str(folder))


def _log(folder):
    # A shallow boundary commit lists the whole tree as new; --no-merges and the
    # per-update limit above keep it from counting as an update.
    return _git("-C", str(folder), "log", "--no-merges", "--no-renames",
                "--format=@%ct", "--name-only")


def _stars(slug):
    request = urllib.request.Request("https://api.github.com/repos/" + slug, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "catalog-readme"})
    if os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urllib.request.urlopen(request, timeout=20) as response:
        return int(json.load(response)["stargazers_count"])


def collect_repo(slug, root, now):
    """Return only what could be fetched; every part may fail on its own."""
    name, result = slug.replace("/", "__"), {}

    def attempt(key, action):
        try:
            result[key] = action()
        except (OSError, ValueError, KeyError, subprocess.SubprocessError):
            pass

    def updates(folder, parser, *extra):
        _clone(slug, folder, now, "--filter=blob:none", *extra)
        rows = {k: summarize(v, now) for k, v in parser(_log(folder)).items()}
        return {k: v for k, v in sorted(rows.items()) if v}

    attempt("stars", lambda: _stars(slug))
    attempt("source", lambda: updates(root / (name + "-src"), source_updates))
    attempt("packages", lambda: updates(
        root / (name + "-pkg"), package_updates, "--branch", "builds"))
    return result


def collect_own(root, now):
    folder = root / "own"
    _clone(OWN_REPO, folder, now, "--branch", "builds")
    commits = _git("-C", str(folder), "log", "--reverse", "--format=%H %ct", "--",
                   "plugins.json").split("\n")
    def load(line):
        commit, stamp = line.split()
        try:
            return int(stamp), json.loads(_git("-C", str(folder), "show", commit + ":plugins.json"))
        except (ValueError, subprocess.SubprocessError):
            return int(stamp), []
    with ThreadPoolExecutor(4) as pool:
        snapshots = list(pool.map(load, filter(None, commits)))
    rows = {k: summarize(v, now) for k, v in version_updates(snapshots).items()}
    return {k: v for k, v in sorted(rows.items()) if v}


def collect(provenance, previous, now):
    previous = previous if isinstance(previous, dict) else {}
    old_repos = previous.get("repositories") or {}
    slugs = sorted({s for row in provenance for s in author_repos(row)})
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp:
        root = Path(temp)
        with ThreadPoolExecutor(8) as pool:
            own = pool.submit(collect_own, root, now)
            fresh = dict(zip(slugs, pool.map(lambda s: collect_repo(s, root, now), slugs)))
            try:
                versions = own.result()
            except (OSError, ValueError, subprocess.SubprocessError):
                versions = previous.get("versions") or {}
    return {
        "generatedAt": now, "versions": versions,
        "repositories": {s: {**(old_repos.get(s) or {}), **fresh[s]} for s in slugs},
    }


# ------------------------------------------------------------------- ranking

def score(evidence, stars, now):
    age = max(0, now - evidence["last"]) / 86400
    return round(
        40 * 0.5 ** (age / 90)
        + 30 * min(1, evidence["weeks"] / 12)
        + 30 * min(1, math.log10(1 + stars) / math.log10(501)), 1)


def rank(plugins, provenance, activity, now):
    origins = {identity(row): row for row in provenance}
    ranked = []
    for plugin in plugins:
        key = identity(plugin)
        origin = origins.get(key)
        if (origin is None or plugin.get("status") != 1
                or origin.get("category") in (None, "Adult")
                or "NSFW" in (plugin.get("tvTypes") or [])):
            continue
        repos = author_repos(origin)
        names = {key, package_name(origin.get("packageUrl") or plugin.get("url"))}
        known = [activity["repositories"].get(s) or {} for s in repos]
        evidence = combine(*(
            (repo.get(part) or {}).get(name)
            for repo in known for part in ("source", "packages") for name in names
        )) or activity["versions"].get(key)
        if not repos or not evidence or evidence["last"] < now - YEAR:
            continue
        points = score(evidence, max(r.get("stars") or 0 for r in known), now)
        if points < MIN_SCORE:
            continue
        ranked.append({
            "name": origin.get("originalName") or plugin.get("internalName"),
            "section": origin["category"],
            "code": plugin.get("language"),
            "language": {**OTHER_LANGUAGES, **dict(LANGUAGES)}.get(
                plugin.get("language"), plugin.get("language") or "—"),
            "author": repos[0].split("/")[0], "repository": repos[0],
            "updated": evidence["last"],
            "score": points,
        })
    return sorted(ranked, key=lambda r: (-r["score"], -r["updated"], r["name"].casefold()))


def shortlist(rows, size=TOP):
    """Best first, at most two per author unless there is nobody else."""
    used, chosen, spare = Counter(), [], []
    for row in rows:
        if used[row["author"]] < MAX_PER_AUTHOR:
            used[row["author"]] += 1
            chosen.append(row)
        else:
            spare.append(row)
    chosen = (chosen + spare)[:size] if len(chosen) < size else chosen[:size]
    return sorted(chosen, key=lambda r: -r["score"])


def _cell(value):
    text = " ".join(str(value).split())
    return re.sub(r"([\\|`*_\[\]<>])", r"\\\1", text)


def _table(rows, column):
    lines = [f"| # | Extension | {column.capitalize()} | Author | Last update | Score |",
             "| ---: | --- | --- | --- | --- | ---: |"]
    for number, row in enumerate(rows, 1):
        lines.append(
            f"| {number} | **{_cell(row['name'])}** | {_cell(row[column])} "
            f"| [{_cell(row['author'])}](https://github.com/{row['repository']}) "
            f"| {time.strftime('%d %b %Y', time.gmtime(row['updated']))} | {row['score']:.0f} |")
    return lines


def render(ranked):
    def block(title, rows, column):
        best = shortlist(rows)
        return [f"#### {title}", "", *_table(best, column), ""] if len(best) >= MIN_ENTRIES else []

    sections = [line for name, icon in SECTIONS for line in block(
        f"{icon} {name}", [r for r in ranked if r["section"] == name], "language")]
    languages = [line for code, name in LANGUAGES for line in block(
        name, [r for r in ranked if r["code"] == code and r["section"] != "Tools"], "section")]
    if not sections and not languages:
        return ""
    lines = [
        HEADING, "",
        f"The top {TOP} in each group, chosen automatically and refreshed with each catalog update. "
        "The score rewards recent updates (40), regular updates over the past year (30) and the "
        "GitHub stars of the author's repository (30). At most two per author are listed while "
        "others qualify.", "",
        "**The score does not test playback.** A high score means an extension is well looked "
        "after, not that every video works today.", "",
    ]
    for title, body in (("By section", sections), ("By language", languages)):
        if body:
            lines += [f"### {title}", "", *body]
    return "\n".join(lines) + "\n"


def insert(readme, section):
    if readme.count(ANCHOR) != 1 or HEADING in readme:
        raise ValueError("README does not have exactly one place for the recommendations")
    return readme.replace(ANCHOR, section + "\n" + ANCHOR, 1) if section else readme


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, required=True,
                        help="Release folder with plugins.json, provenance.json and README.md")
    parser.add_argument("--activity", type=Path, required=True,
                        help="Evidence file: read as the fallback, then replaced")
    args = parser.parse_args(argv)
    read = lambda path: json.loads(path.read_text(encoding="utf-8"))
    plugins = read(args.catalog_dir / "plugins.json")
    provenance = read(args.catalog_dir / "provenance.json")
    try:
        previous = read(args.activity)
    except (OSError, ValueError):
        previous = {}
    now = int(time.time())
    activity = collect(provenance, previous, now)
    ranked = rank(plugins, provenance, activity, now)
    readme = args.catalog_dir / "README.md"
    updated = insert(readme.read_text(encoding="utf-8"), render(ranked))
    args.activity.write_text(json.dumps(activity, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    readme.write_text(updated, encoding="utf-8")
    missing = sorted(s for s, r in activity["repositories"].items() if "stars" not in r or not (
        "source" in r or "packages" in r))
    print(f"Ranked {len(ranked)} of {len(plugins)} extensions; "
          f"repositories without evidence: {', '.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
