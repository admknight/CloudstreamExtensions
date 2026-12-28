<p align="center">
  <img src="https://raw.githubusercontent.com/admknight/CloudstreamExtensions/refs/heads/master/assets/icon.png" alt="Adam Knight Mega Repo" width="180">
</p>

<h1 align="center">Adam Knight Mega Repo — CloudStream Extensions & Plugins</h1>

<p align="center">
  <a href="https://github.com/admknight/CloudstreamExtensions/actions/workflows/build.yml">
    <img src="https://github.com/admknight/CloudstreamExtensions/actions/workflows/build.yml/badge.svg?branch=master&amp;event=push&amp;v=20261004-2" alt="Update Aggregated Repository">
  </a>
  <a href="https://github.com/admknight/CloudstreamExtensions/actions/workflows/health.yml">
    <img src="https://github.com/admknight/CloudstreamExtensions/actions/workflows/health.yml/badge.svg?branch=master" alt="Custom Provider Health">
  </a>
  <img src="https://img.shields.io/badge/plugins-543-2ea44f?style=flat-square" alt="543 plugins">
  <img src="https://img.shields.io/badge/sources-37-blue?style=flat-square" alt="37 active sources">
  <img src="https://img.shields.io/badge/package%20failures-0-brightgreen?style=flat-square" alt="0 package failures">
  <a href="https://github.com/admknight/CloudstreamExtensions/stargazers">
    <img src="https://img.shields.io/github/stars/admknight/CloudstreamExtensions?style=flat-square" alt="GitHub stars">
  </a>
  <a href="https://github.com/admknight/CloudstreamExtensions/forks">
    <img src="https://img.shields.io/github/forks/admknight/CloudstreamExtensions?style=flat-square" alt="GitHub forks">
  </a>
  <a href="https://github.com/admknight/CloudstreamExtensions/releases/latest">
    <img src="https://img.shields.io/github/v/release/admknight/CloudstreamExtensions?display_name=tag&style=flat-square" alt="Latest release">
  </a>
</p>

<p align="center">A dynamic CloudStream extensions and plugins repository maintained by <strong>Adam Knight</strong>.</p>

Adam Knight Mega Repo is a searchable, automatically updated **CloudStream plugin repository** that aggregates published CloudStream extensions into one installer-friendly catalog. It is intended for users looking for CloudStream plugins, extension repositories, anime/movie/TV providers, live TV tools, games, and multilingual sources in a single maintained repo.

The catalog is rebuilt from multiple published CloudStream repositories, deduplicated, package-checked, runtime-monitored for custom providers, and only then published.

> 🎉 **Stable milestone:** [Adam Knight Mega Repo v1.0.0](https://github.com/admknight/CloudstreamExtensions/releases/tag/v1.0.0) establishes the first production-ready baseline for the automated Mega Repo.

## Choose the right MegaRepo tool

**Full MegaRepo = complete catalog. Personal Repository Builder = selected-only repository link. Extension Explorer = discovery and local bookmarks.**

| Your goal | Where to go | What happens |
| --- | --- | --- |
| **I want access to every published plugin** | **Full MegaRepo** — shortcode `admknight` | Adds one complete plugin catalog to CloudStream. Open it and install individual extensions yourself. |
| **I want a repository with only my picks** | **[Personal Repository Builder](https://adam-cloudstream-bundles.badass-insane.workers.dev/)** | Select up to 100 plugins and generate a personal `repo.json` URL. Add that catalog to CloudStream, then install the plugins you want. |
| **I want to research plugins first** | **[Extension Explorer](https://admknight.github.io/CloudstreamExtensions/explore.html)** | Search, filter and bookmark names in your browser. The Explorer neither creates repository URLs nor installs anything. |

**Important: adding a repository is not the same as installing a plugin.** Full MegaRepo and the Personal Repository Builder create two different catalog choices; in either case, install individual extensions inside CloudStream. Explorer bookmarks are not transferred into the Builder.

**How they connect:** upstream plugin indexes feed the guarded MegaRepo catalog. The Full MegaRepo exposes that entire catalog; the independent Personal Repository Builder generates a selected-only view; the Explorer is for browser-based research. The Builder follows published metadata for chosen plugin identities, but changing your selection requires a new link. Package reachability does not guarantee a working provider website.

### Personal Bundles — a separate MegaRepo companion

**Personal Bundles** is the separate, read-only companion to MegaRepo. Select up to **100** published plugins, generate a personal CloudStream `repo.json` URL, and install individual extensions inside CloudStream. The Worker follows current published package metadata for stable plugin identities without changing the full MegaRepo, hosting packages, or requiring accounts. To change your selection, generate a new link; existing Explorer bookmarks are not imported automatically.

**Try it:** [Personal Repository Builder](https://adam-cloudstream-bundles.badass-insane.workers.dev/) · **[Independent source repository](https://github.com/admknight/cloudstream-personal-bundles)** · [Extension Explorer](https://admknight.github.io/CloudstreamExtensions/explore.html).

### Why use this CloudStream repository?

- One repository URL for hundreds of CloudStream extensions.
- Daily guarded upstream metadata refresh, plus a separate daily read-only integrity audit.
- Duplicate/version resolution so the best reachable package is selected.
- Package reachability checks and publication safety gates.
- Custom provider builds with separate health monitoring.


## 🌐 Full MegaRepo installation

### Preferred: shortcode

In CloudStream go to **Settings → Extensions → Add Repository** and enter:

    admknight

### Raw URL fallback

    https://raw.githubusercontent.com/admknight/CloudstreamExtensions/refs/heads/master/repo.json

This shortcode and manifest load the **entire published catalog**, not a personal subset. For a selected-only repository, use the [Personal Repository Builder](https://adam-cloudstream-bundles.badass-insane.workers.dev/).

## ⭐ Recommended extensions

The top 5 in each group, chosen automatically and refreshed with each catalog update. The score rewards recent updates (40), regular updates over the past year (30) and the GitHub stars of the author's repository (30). At most two per author are listed while others qualify.

**The score does not test playback.** A high score means an extension is well looked after, not that every video works today.

### By section

#### 🎬 Movies

| # | Extension | Language | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **StreamPlay** | English | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 25 Dec 2026 | 99 |
| 2 | **UakinoProvider** | Ukrainian | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 10 Dec 2026 | 90 |
| 3 | **UAFlixProvider** | Ukrainian | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 02 Dec 2026 | 88 |
| 4 | **Movix** | French | [kraptor123](https://github.com/kraptor123/cs-karma) | 17 Dec 2026 | 86 |
| 5 | **JustPlay** | English | [kshitij8473](https://github.com/kshitij8473/raghav) | 27 Dec 2026 | 85 |

#### 🌸 Anime

| # | Extension | Language | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **AnimeONProvider** | Ukrainian | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 20 Dec 2026 | 93 |
| 2 | **RaghavAnime** | English | [kshitij8473](https://github.com/kshitij8473/raghav) | 26 Dec 2026 | 85 |
| 3 | **RaghavAnimeKitsu** | English | [kshitij8473](https://github.com/kshitij8473/raghav) | 26 Dec 2026 | 85 |
| 4 | **AnimePahe** | English | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 21 Nov 2026 | 83 |
| 5 | **Animenosub** | English | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 26 Dec 2026 | 77 |

#### 🏮 Asian

| # | Extension | Language | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **LayarKaca** | Indonesian | [kraptor123](https://github.com/kraptor123/cs-karma) | 21 Dec 2026 | 85 |
| 2 | **IdlixProvider** | Indonesian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 25 Dec 2026 | 77 |
| 3 | **Animekhor** | Chinese | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 24 Dec 2026 | 74 |
| 4 | **Kuramanime** | Indonesian | [extremeboygg](https://github.com/extremeboygg/nonton-indo) | 20 Dec 2026 | 66 |
| 5 | **Idlix** | Indonesian | [extremeboygg](https://github.com/extremeboygg/nonton-indo) | 21 Nov 2026 | 64 |

#### 📡 Live

| # | Extension | Language | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **StreamCenter** | Italian | [dogior](https://github.com/dogior/dogiorshadenough) | 24 Dec 2026 | 91 |
| 2 | **WatchWrestling** | English | [kraptor123](https://github.com/kraptor123/cs-karma) | 17 Dec 2026 | 86 |
| 3 | **CalcioStreaming** | Italian | [diegon7771](https://github.com/diegon7771/italiainstreaming) | 11 Nov 2026 | 68 |
| 4 | **BdixBdipTV** | Bengali | [redowan99](https://github.com/redowan99/redowan-cloudstream) | 27 Dec 2026 | 68 |
| 5 | **Yacintv** | Arabic | [abodabodd](https://github.com/abodabodd/re-3arabi) | 04 Dec 2026 | 67 |

#### 🛠️ Tools

| # | Extension | Language | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **SyncPlugin** | Ukrainian | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 02 Dec 2026 | 71 |
| 2 | **SubscriptionManager** | — | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 25 Nov 2026 | 64 |
| 3 | **Jellyfin** | English | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 11 Nov 2026 | 60 |
| 4 | **StremioAddon** | English | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 03 Oct 2026 | 56 |
| 5 | **M3UPlaylistPlayerProvider** | English | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 03 Jul 2026 | 43 |

### By language

#### English

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **StreamPlay** | Movies | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 25 Dec 2026 | 99 |
| 2 | **WatchWrestling** | Live | [kraptor123](https://github.com/kraptor123/cs-karma) | 17 Dec 2026 | 86 |
| 3 | **JustPlay** | Movies | [kshitij8473](https://github.com/kshitij8473/raghav) | 27 Dec 2026 | 85 |
| 4 | **RaghavAnime** | Anime | [kshitij8473](https://github.com/kshitij8473/raghav) | 26 Dec 2026 | 85 |
| 5 | **AnimePahe** | Anime | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 21 Nov 2026 | 83 |

#### Hindi

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **StreamHubOne** | Indian | [faisal0786](https://github.com/faisal0786/desi) | 22 Dec 2026 | 80 |
| 2 | **Netmirror** | Indian | [sushan64](https://github.com/sushan64/netmirror-extension) | 10 Nov 2026 | 79 |
| 3 | **Hdmovie2** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 11 Dec 2026 | 75 |
| 4 | **Movies4u** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 10 Dec 2026 | 75 |
| 5 | **The Movie Flix** | Indian | [faisal0786](https://github.com/faisal0786/desi) | 13 Dec 2026 | 70 |

#### Indonesian

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **LayarKaca** | Asian | [kraptor123](https://github.com/kraptor123/cs-karma) | 21 Dec 2026 | 85 |
| 2 | **IdlixProvider** | Asian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 25 Dec 2026 | 77 |
| 3 | **Kuramanime** | Asian | [extremeboygg](https://github.com/extremeboygg/nonton-indo) | 20 Dec 2026 | 66 |
| 4 | **Idlix** | Asian | [extremeboygg](https://github.com/extremeboygg/nonton-indo) | 21 Nov 2026 | 64 |
| 5 | **Pmsm** | Asian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 26 Sep 2026 | 55 |

#### Arabic

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **Esheaq** | Arabic | [kraptor123](https://github.com/kraptor123/cs-karma) | 27 Dec 2026 | 89 |
| 2 | **Alooytv** | Arabic | [abodabodd](https://github.com/abodabodd/re-3arabi) | 24 Dec 2026 | 72 |
| 3 | **Faselhd** | Arabic | [abodabodd](https://github.com/abodabodd/re-3arabi) | 02 Dec 2026 | 69 |
| 4 | **Tuktukcima** | Arabic | [abodabodd](https://github.com/abodabodd/re-3arabi) | 20 Dec 2026 | 68 |
| 5 | **AnimeRift** | Arabic | [abodabodd](https://github.com/abodabodd/re-3arabi) | 04 Dec 2026 | 67 |

#### Spanish (Latin America)

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **Gnulahd** | Movies | [kraptor123](https://github.com/kraptor123/cs-karma) | 24 Dec 2026 | 81 |
| 2 | **AnimeAV** | Anime | [kraptor123](https://github.com/kraptor123/cs-karma) | 04 Oct 2026 | 60 |
| 3 | **SoloLatinoProvider** | Movies | [redblacker8](https://github.com/redblacker8/storm-ext) | 13 Nov 2026 | 60 |
| 4 | **Animeav1** | Anime | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 03 Oct 2026 | 58 |
| 5 | **CuevanaProvider** | Movies | [redblacker8](https://github.com/redblacker8/storm-ext) | 27 Nov 2026 | 58 |

#### Tamil

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **Tamilblasters** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 08 Dec 2026 | 72 |
| 2 | **CNC Verse Mobile** | Indian | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 12 Dec 2026 | 70 |
| 3 | **Tamilian** | Indian | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 25 Nov 2026 | 69 |
| 4 | **PlayFyProvider** | Live | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 25 Nov 2026 | 66 |
| 5 | **Fivemovierulz** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 09 Nov 2026 | 60 |

#### Ukrainian

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **AnimeONProvider** | Anime | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 20 Dec 2026 | 93 |
| 2 | **UakinoProvider** | Movies | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 10 Dec 2026 | 90 |
| 3 | **UAFlixProvider** | Movies | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 02 Dec 2026 | 88 |
| 4 | **UASerialsProProvider** | Movies | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 10 Dec 2026 | 88 |
| 5 | **BambooUAProvider** | Anime | [cakestwix](https://github.com/cakestwix/cloudstream-extensions-uk) | 02 Dec 2026 | 68 |

#### Italian

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **StreamCenter** | Live | [dogior](https://github.com/dogior/dogiorshadenough) | 24 Dec 2026 | 91 |
| 2 | **StreamingCommunity** | Movies | [diegon7771](https://github.com/diegon7771/italiainstreaming) | 11 Nov 2026 | 75 |
| 3 | **AnimeUnity** | Anime | [dogior](https://github.com/dogior/dogiorshadenough) | 17 Nov 2026 | 69 |
| 4 | **CalcioStreaming** | Live | [diegon7771](https://github.com/diegon7771/italiainstreaming) | 11 Nov 2026 | 68 |
| 5 | **OnlineSerieTV** | Movies | [diegon7771](https://github.com/diegon7771/italiainstreaming) | 22 Oct 2026 | 51 |

#### Bengali

| # | Extension | Section | Author | Last update | Score |
| ---: | --- | --- | --- | --- | ---: |
| 1 | **Cinefreak** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 04 Dec 2026 | 81 |
| 2 | **Fibwatch** | Indian | [phisher98](https://github.com/phisher98/cloudstream-extensions-phisher) | 17 Dec 2026 | 77 |
| 3 | **BdixBdipTV** | Live | [redowan99](https://github.com/redowan99/redowan-cloudstream) | 27 Dec 2026 | 68 |
| 4 | **BdixCircleftp** | Indian | [redowan99](https://github.com/redowan99/redowan-cloudstream) | 03 Dec 2026 | 58 |
| 5 | **MLSBDProvider** | Indian | [nivincnc](https://github.com/nivincnc/cncverse-cloud-stream-extension) | 07 Jun 2026 | 46 |


## 📊 Current dashboard

Last successful refresh: **2026-12-28 06:20:30 UTC**

| Available | Package failures | Active sources | Failed sources | Added | Updated | Removed |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 543 | 0 | 37 | 0 | 0 | 60 | 0 |

## Integrity status — separate from package reachability

- **648 candidate packages** inspected for declared length and SHA-256 when present.
- **180 candidates** accepted under the published trust rules.
- **11 existing plugin entries** retained with old metadata because newer upstream candidates were rejected.
- **352 older package URLs** pinned to freshly reverified immutable, byte-identical releases.
- **0 unchanged legacy entries** have size-only checks without an authenticated SHA-256.

Unverified deferred plugin URLs are still mutable upstream links. Keeping an old manifest entry does **not** freeze the bytes it serves, and does not approve a changed binary. Unresolved incidents remain open for upstream correction and independent release verification.
## 🗂️ Browse by section

Plugins are grouped with a display-name prefix in CloudStream. The prefix changes only the visible name; the internal plugin identity remains unchanged for updates.

| Section | CloudStream prefix | Plugins |
| --- | --- | ---: |
| 🎬 **Movies** | `[Movies]` | 136 |
| 🎌 **Anime** | `[Anime]` | 64 |
| 🇮🇳 **Indian** | `[Indian]` | 80 |
| 🌙 **Arabic** | `[Arabic]` | 36 |
| 🌏 **Asian** | `[Asian]` | 50 |
| 📡 **Live** | `[Live]` | 46 |
| 🏟️ **Sports** | `[Sports]` | 2 |
| 🛠️ **Tools** | `[Tools]` | 13 |
| 🔞 **Adult** | `[Adult]` | 74 |
| 📦 **Other** | `[Other]` | 42 |

### Source health

| Source | Index | Raw | Published | Package failed | Duplicate-skipped |
| --- | --- | ---: | ---: | ---: | ---: |
| [MegaRepo Verified Immutable Recovery](https://github.com/admknight/CloudstreamExtensions) | ✅ OK | 116 | 116 | 0 | 5 |
| [Phisher Repo](https://github.com/phisher98/cloudstream-extensions-phisher) | ✅ OK | 103 | 79 | 0 | 7 |
| [Cinephile](https://github.com/rockhero1234/cinephile) | ✅ OK | 5 | 0 | 0 | 3 |
| [CSX](https://github.com/SaurabhKaperwan/CSX) | ✅ OK | 5 | 5 | 0 | 4 |
| [NetMirror Extension](https://github.com/Sushan64/NetMirror-Extension) | ✅ OK | 1 | 1 | 0 | 0 |
| [ReCloudStream Official Extensions](https://github.com/recloudstream/extensions) | ✅ OK | 5 | 5 | 0 | 0 |
| [Redowan CloudStream](https://github.com/redowan99/Redowan-CloudStream) | ✅ OK | 15 | 14 | 0 | 3 |
| [Vietnamese CloudStream Index](https://github.com/t23-02/cloudstream) | ✅ OK | 16 | 0 | 0 | 14 |
| [Nonton Indo](https://github.com/ExtremeBoyGG/nonton-indo) | ✅ OK | 31 | 15 | 0 | 5 |
| [Re-3arabi](https://github.com/Abodabodd/re-3arabi) | ✅ OK | 46 | 37 | 0 | 3 |
| [TheAlyss Repo](https://github.com/TheAlyss/cloudstream-AlyssRepo) | ✅ OK | 4 | 2 | 0 | 1 |
| [CakesTwix UK/UA](https://github.com/CakesTwix/cloudstream-extensions-uk) | ✅ OK | 22 | 21 | 0 | 0 |
| [CloudX-V2](https://github.com/Asm0d3usX/CloudX-V2) | ✅ OK | 18 | 0 | 0 | 18 |
| [Storm-ext Fork by redblacker8](https://github.com/redblacker8/storm-ext) | ✅ OK | 39 | 34 | 0 | 0 |
| [Desi Extensions](https://github.com/Faisal0786/Desi) | ✅ OK | 44 | 10 | 0 | 8 |
| [FLUMMOX Repo](https://github.com/FlummoxGamer/FLUMMOX-Repo) | ✅ OK | 2 | 2 | 0 | 0 |
| [Ayu CloudStream Games](https://github.com/errorcode26/Ayu-CloudStream-Games) | ✅ OK | 21 | 0 | 0 | 21 |
| [raghav repo](https://github.com/KSHITIJ8473/raghav) | ✅ OK | 40 | 26 | 0 | 3 |
| [DieGon Repository](https://github.com/DieGon7771/ItaliaInStreaming) | ✅ OK | 25 | 17 | 0 | 2 |
| [Reflex Repo](https://github.com/Reflex755/ReflexRepo) | ✅ OK | 2 | 2 | 0 | 0 |
| [cs-karma](https://github.com/Kraptor123/cs-Karma) | ✅ OK | 34 | 30 | 0 | 2 |
| [CNC Repo (All Language)](https://github.com/NivinCNC/CNCVerse-Cloud-Stream-Extension) | ✅ OK | 50 | 36 | 0 | 1 |
| [Turkish Providers Repository \| @KekikAkademi](https://github.com/maarrem/cs-Kekik) | ✅ OK | 43 | 0 | 0 | 43 |
| [CXXX](https://github.com/phisher98/CXXX) | ✅ OK | 87 | 66 | 0 | 4 |
| [Kim Recovery Builds](https://github.com/kim20598/cloudstream-extensions-test) | ✅ OK | 71 | 0 | 0 | 3 |
| [StreamPlay Recovery Builds](https://github.com/nuyuls79/StreamPlay-movie) | ✅ OK | 46 | 0 | 0 | 2 |
| [Mega Repository](https://github.com/self-similarity/MegaRepo) | ✅ OK | 1 | 0 | 0 | 1 |
| [Rowdy Recovery Builds](https://github.com/RowdyRushya/rowdy-cs-extensions) | ✅ OK | 1 | 0 | 0 | 1 |
| [CloudStreamHub Recovery Builds](https://github.com/Emre-Kahveci/CloudStreamHub) | ✅ OK | 25 | 1 | 0 | 0 |
| [Adam Knight Custom Providers](https://github.com/admknight/CloudstreamExtensions) | ✅ OK | 6 | 6 | 0 | 1 |
| [doGior's Had Enough](https://github.com/doGior/doGiorsHadEnough) | ✅ OK | 15 | 9 | 0 | 6 |
| [Gian-Fr Italian Provider](https://github.com/Gian-Fr/ItalianProvider) | ✅ OK | 2 | 0 | 0 | 2 |
| [Aniyomi Compat](https://github.com/CranberrySoup/AniyomiCompatExtension) | ✅ OK | 1 | 0 | 0 | 1 |
| [Tearrs Vietnamese Extension](https://gitlab.com/tearrs/cloudstream-vietnamese) | ✅ OK | 7 | 1 | 0 | 6 |
| [aslafy-z Stable Replay (Beta)](https://github.com/aslafy-z/cloudstream-plugins) | ✅ OK | 8 | 4 | 0 | 0 |
| [Bnyro German Providers (reviewed pins)](https://github.com/Bnyro/GermanProviders) | ✅ OK | 3 | 3 | 0 | 0 |
| [RandomEpisode (reviewed publisher pin)](https://github.com/ahandro1/cloudstream-random-episode-plugin) | ✅ OK | 1 | 1 | 0 | 0 |

### Package failures

A package is considered reachable when its published .cs3 URL responds successfully. This verifies package availability, not whether the underlying provider website still works at runtime.

| Plugin | Best source checked | Version | Result |
| --- | --- | ---: | --- |
| — | — | — | ✅ No package failures |

## 📦 Plugins by section

**543 plugins are currently published and package-reachable.**

### 🎬 Movies — 136 plugins

CloudStream display prefix: `[Movies]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **AllCalidadProvider** | 1 | mx | TvSeries, Movie, Anime | Storm-ext Fork by redblacker8 | Unchanged |
| 2 | **AltaDefinizione** | 25 | it | Movie, TvSeries, Documentary | DieGon Repository | Unchanged |
| 3 | **AltadefinizioneProvider** | 1 | it | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 4 | **AreaDocumentalProvider** | 1 | en | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 5 | **Arte** | 5 | en | Documentary | DieGon Repository | Unchanged |
| 6 | **BelgeselX** | 12 | tr | Documentary | MegaRepo Verified Immutable Recovery | Unchanged |
| 7 | **BingeCloud** | 218 | en | Movies, TV Series, Anime | FLUMMOX Repo | Unchanged |
| 8 | **BingedReview** | 3 |  | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 9 | **BluPhimProvider** | 16 |  | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 10 | **CatalogoGeneral** | 3 | mx | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 11 | **CatalogoHboMax** | 3 | mx | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 12 | **CatalogoInfantil** | 8 | mx | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 13 | **CatalogoNetflix** | 7 | mx | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 14 | **CB01** | 26 | it | Movie, TvSeries, Cartoon | DieGon Repository | Unchanged |
| 15 | **CikavaIdeyaProvider** | 5 | uk | Cartoon, TvSeries, Movie | CakesTwix UK/UA | Unchanged |
| 16 | **CinecalidadProvider** | 8 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 17 | **CineHdPlusProvider** | 4 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 18 | **Cinemacity** | 40 | en | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 19 | **CineStream** | 487 | en | TvSeries, Movie, AsianDrama, Anime, Torrent | CSX | Unchanged |
| 20 | **CizgiMax** | 8 | tr | Cartoon | MegaRepo Verified Immutable Recovery | Unchanged |
| 21 | **CoaninetProvider** | 3 | uk | TvSeries | CakesTwix UK/UA | Unchanged |
| 22 | **Coflix** | 25 | fr | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 23 | **CorsaroNero** | 4 | it | Movie, Torrent | doGior's Had Enough | Unchanged |
| 24 | **CuevanaProvider** | 15 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 25 | **Ddizi** | 10 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 26 | **DiviCast** | 1 | en | Movie, TvSeries | Reflex Repo | Unchanged |
| 27 | **DiziBox** | 23 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 28 | **Dizilla** | 39 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 29 | **DiziMom** | 35 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 30 | **DiziPal** | 32 | tr | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 31 | **DiziYou** | 23 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 32 | **DocumaniaTVProvider** | 2 | es | Documentary, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 33 | **DocumentaryArea** | 2 | en | Documentary | cs-karma | Unchanged |
| 34 | **DoramyWorldProvider** | 4 | uk | AsianDrama, Movie | CakesTwix UK/UA | Unchanged |
| 35 | **DramaDrip** | 3 | en | Movie, TvSeries, AsianDrama | MegaRepo Verified Immutable Recovery | Unchanged |
| 36 | **DramaFull** | 1 | en | AsianDrama, TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 37 | **EneyidaProvider** | 20 | uk | Anime, TvSeries, Movie | CakesTwix UK/UA | Unchanged |
| 38 | **EntrepeliculasyseriesProvider** | 12 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 39 | **FilmBip** | 11 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 40 | **FilmMakinesi** | 40 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 41 | **FilmModu** | 15 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 42 | **Flixlatam** | 11 | mx | Movie | cs-karma | Unchanged |
| 43 | **FourKHDHub** | 41 | en | Movie, TvSeries | Phisher Repo | Unchanged |
| 44 | **FranceTV** | 47 | fr | TvSeries, Movie | aslafy-z Stable Replay (Beta) | Unchanged |
| 45 | **FshareProvider** | 35 |  | Anime, TvSeries, Movie | Tearrs Vietnamese Extension | Unchanged |
| 46 | **FullHDFilm** | 35 | tr | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 47 | **FullHDFilmizlesene** | 27 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 48 | **Gnulahd** | 14 | mx | Movie, Anime, TvSeries | cs-karma | Unchanged |
| 49 | **Goojara** | 9 | en | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 50 | **GuardaPlay** | 1 | it | Movie, Cartoon, Documentary | DieGon Repository | Unchanged |
| 51 | **GuardaSerie** | 7 | it | TvSeries, Cartoon | DieGon Repository | Unchanged |
| 52 | **GuardaSerieProvider** | 1 | it | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 53 | **HDFilmCehennemi** | 23 | tr | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 54 | **HDFullProvider** | 5 | es | Movie, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 55 | **HDrezkaProvider** | 39 | ru | AsianDrama, Anime, TvSeries, Movie | CNC Repo (All Language) | Unchanged |
| 56 | **IlCorsaroViola** | 1 | it | Movie, TvSeries, Torrent, Documentary | doGior's Had Enough | Unchanged |
| 57 | **Iwatchtheoffice** | 3 | en | Movie | cs-karma | Unchanged |
| 58 | **JetFilmizle** | 41 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 59 | **JustPlay** | 12 | en | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 60 | **Kdesa** | 19 | en | Movie, TvSeries, Anime | raghav repo | Unchanged |
| 61 | **KinostrainProvider** | 3 | uk | TvSeries, Cartoon, Movie, Anime | CakesTwix UK/UA | Unchanged |
| 62 | **KinoTronProvider** | 20 | uk | Cartoon, TvSeries, Movie, Anime | CakesTwix UK/UA | Unchanged |
| 63 | **KinoVezhaProvider** | 14 | uk | Cartoon, TvSeries, Movie | CakesTwix UK/UA | Unchanged |
| 64 | **KisskhProvider** | 31 | en | AsianDrama, TvSeries, Anime, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 65 | **KKPhimProvider** | 10 |  | Anime, TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 66 | **KlonTVProvider** | 25 | uk | Anime, TvSeries, Cartoon, Movie | CakesTwix UK/UA | Unchanged |
| 67 | **KultFilmler** | 14 | tr | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 68 | **LACartoonsProvider** | 6 | es | Cartoons, TvSeries | Storm-ext Fork by redblacker8 | Unchanged |
| 69 | **LaMovieProvider** | 2 | mx | TvSeries, Movie, Anime | Storm-ext Fork by redblacker8 | Unchanged |
| 70 | **Latanime** | 9 | mx | Movie | cs-karma | Unchanged |
| 71 | **LibraryOfLadev** | 3 | en | Movie | Reflex Repo | Unchanged |
| 72 | **Moviesmod** | 33 |  | TvSeries, Movie, AsianDrama, Anime | CSX | Unchanged |
| 73 | **MoviPK** | 4 | en | Movie, TvSeries | Redowan CloudStream | Unchanged |
| 74 | **Movix** | 35 | fr | Movie, TvSeries, Anime | cs-karma | Unchanged |
| 75 | **Multimovies** | 16 | en | Movie, TvSeries, Anime | raghav repo | Unchanged |
| 76 | **Netcinez** | 6 | pt-br | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 77 | **NetflixMirrorProvider** | 44 |  | Movie, TvSeries, AsianDrama, Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 78 | **NetNaija** | 23 | en | Movie, TvSeries, Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 79 | **Novo19** | 50 | fr | TvSeries, Movie | aslafy-z Stable Replay (Beta) | Unchanged |
| 80 | **ObejrzyjTo** | 4 | pl | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 81 | **OHiTVProvider** | 2 |  | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 82 | **OK** | 9 | ru | Movie, TvSeries | cs-karma | Unchanged |
| 83 | **OneTouchTV** | 11 | en | AsianDrama, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 84 | **OnlineSerieTV** | 5 | it | Movie, TvSeries, Cartoon, Anime, Documentary | DieGon Repository | Unchanged |
| 85 | **OPhimProvider** | 10 |  | Anime, TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 86 | **PeliculasFlixProvider** | 3 | es | Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 87 | **PelispediaProvider** | 7 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 88 | **Pelisplus4KProvider** | 13 | mx | Movie, TvSeries, AsianDrama, Anime | Storm-ext Fork by redblacker8 | Unchanged |
| 89 | **PelisplusHDProvider** | 14 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 90 | **PhimLongTiengProvider** | 12 |  | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 91 | **PhimMoiProvider** | 9 |  | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 92 | **PhimTuoiThoProvider** | 5 |  | Anime, TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 93 | **RareFilmm** | 15 | en | Movie | CloudStreamHub Recovery Builds | Unchanged |
| 94 | **Rowdy** | 21 | en | Movie, TvSeries, Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 95 | **SerialnoProvider** | 13 | uk | Cartoon, TvSeries | CakesTwix UK/UA | Unchanged |
| 96 | **SeriesflixProvider** | 4 | es | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 97 | **SeriesMetroProvider** | 4 | mx | TvSeries, Movie | Storm-ext Fork by redblacker8 | Unchanged |
| 98 | **SetFilmIzle** | 24 | tr | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 99 | **SezonlukDizi** | 6 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 100 | **ShowBox** | 32 | en | AsianDrama, Anime, TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 101 | **SimklProvider** | 2 | en | AnimeMovie, Anime, OVA, TvSeries, Movie, Documentary, Cartoon | doGior's Had Enough | Unchanged |
| 102 | **SimpsonsUATvProvider** | 10 | uk | Cartoon, TvSeries | CakesTwix UK/UA | Unchanged |
| 103 | **SinemaCX** | 18 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 104 | **SkymoviesHD** | 1 | en | Movie, TvSeries, NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 105 | **SoloLatinoProvider** | 12 | mx | Movie, TvSeries, Anime, Cartoon | Storm-ext Fork by redblacker8 | Unchanged |
| 106 | **StreamingCommunity** | 54 | it | TvSeries, Movie, Documentary, Cartoon | DieGon Repository | Unchanged |
| 107 | **StreamPlay** | 687 | en | AsianDrama, TvSeries, Anime, Movie, Cartoon, AnimeMovie | Phisher Repo | Unchanged |
| 108 | **Supercartoons** | 3 | en | Cartoon | cs-karma | Unchanged |
| 109 | **SuperFilmGeldi** | 22 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 110 | **SuperStream** | 62 | en | AsianDrama, TvSeries, Anime, Movie, Cartoon, AnimeMovie | Phisher Repo | Updated (verified by candidate policy) |
| 111 | **T18** | 55 | fr | TvSeries, Movie | aslafy-z Stable Replay (Beta) | Unchanged |
| 112 | **TheMoviesFlix** | 28 | en | Movie, TvSeries | raghav repo | Unchanged |
| 113 | **TLCtr** | 19 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 114 | **Topstreamfilm** | 10 | de | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 115 | **TorraStream** | 107 | en | Movie, Torrent, AsianDrama, TvSeries, Anime | Phisher Repo | Updated (verified by candidate policy) |
| 116 | **TorrentsV1** | 22 | en | Anime, AnimeMovie, OVA, Movie, TvSeries, Torrent | MegaRepo Verified Immutable Recovery | Unchanged |
| 117 | **TRasyalog** | 52 | tr | TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 118 | **TV5MONDEPlus** | 49 | fr | TvSeries, Movie | aslafy-z Stable Replay (Beta) | Unchanged |
| 119 | **TvPhimProvider** | 11 |  | Anime, TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 120 | **UAFlixProvider** | 27 | uk | Anime, Cartoon, Movie, TvSeries | CakesTwix UK/UA | Unchanged |
| 121 | **UakinoProvider** | 39 | uk | Anime, TvSeries, Movie, AsianDrama | CakesTwix UK/UA | Unchanged |
| 122 | **UASerialsProProvider** | 37 | uk | Anime, Cartoon, Movie, TvSeries | CakesTwix UK/UA | Unchanged |
| 123 | **UFDubProvider** | 15 | uk | Anime, AnimeMovie, AsianDrama, Cartoon, TvSeries, Movie | CakesTwix UK/UA | Unchanged |
| 124 | **UgurFilm** | 13 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 125 | **UHDmoviesProvider** | 41 | en | Movie, TvSeries | Phisher Repo | Unchanged |
| 126 | **VipPhimProvider** | 9 |  | TvSeries, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 127 | **ViStreamProvider** | 35 |  | TvSeries, Anime, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 128 | **Watch2Movies** | 5 | en | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 129 | **Watch32** | 37 | en | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 130 | **WatchDrama** | 1 | en | TvSeries, Anime, Movie | Desi Extensions | Unchanged |
| 131 | **Wcoflix** | 10 | en | Anime, Cartoon | cs-karma | Unchanged |
| 132 | **WebteIzle** | 15 | tr | Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 133 | **XDMovies** | 26 | en | AsianDrama, TvSeries, Anime, Movie, Cartoon, AnimeMovie | Phisher Repo | Unchanged |
| 134 | **Yablom** | 8 | fr | Movie, TvSeries, Documentary | cs-karma | Unchanged |
| 135 | **YoTurkish** | 5 | en | TvSeries | cs-karma | Unchanged |
| 136 | **YTS** | 13 | en | Movie, Torrent | Phisher Repo | Updated (verified by candidate policy) |

### 🎌 Anime — 64 plugins

CloudStream display prefix: `[Anime]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **AniChan** | 19 | en | Anime, AnimeMovie | raghav repo | Unchanged |
| 2 | **Anichi** | 37 | en | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 3 | **Anidap** | 22 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 4 | **Anikage** | 9 | en | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 5 | **AniKoto** | 12 | en | Anime, AnimeMovie, OVA | CNC Repo (All Language) | Unchanged |
| 6 | **AniKotoAnime** | 22 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 7 | **Anilight** | 6 | en | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 8 | **AnimeAV** | 20 | mx | Anime | cs-karma | Unchanged |
| 9 | **Animeav1** | 15 | mx | Movie, Anime, AnimeMovie | Phisher Repo | Updated (verified by candidate policy) |
| 10 | **AnimeAV1Provider** | 1 | mx | Anime, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 11 | **AnimeciX** | 21 | tr | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 12 | **AnimeCloud** | 12 | de | Anime | Phisher Repo | Updated (verified by candidate policy) |
| 13 | **AnimeflvProvider** | 6 | mx | Anime, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 14 | **AnimeHayProvider** | 11 |  | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 15 | **Animejara** | 4 | mx | Anime, AnimeMovie | cs-karma | Unchanged |
| 16 | **AnimeJlProvider** | 5 | mx | Anime | Storm-ext Fork by redblacker8 | Unchanged |
| 17 | **Animenosub** | 11 | en | AnimeMovie, Anime, Cartoon | Phisher Repo | Unchanged |
| 18 | **AnimeONProvider** | 51 | uk | Anime, AnimeMovie, OVA | CakesTwix UK/UA | Unchanged |
| 19 | **AnimePahe** | 66 | en | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 20 | **AnimeSaturn** | 4 | it | AnimeMovie, Anime, OVA | DieGon Repository | Unchanged |
| 21 | **AnimeSuge** | 12 | en | Anime, AnimeMovie, OVA | CNC Repo (All Language) | Unchanged |
| 22 | **AnimeTH** | 1 | th | Anime, AnimeMovie | MegaRepo Verified Immutable Recovery | Unchanged |
| 23 | **AnimeUAProvider** | 10 | uk | Anime, AnimeMovie, OVA | CakesTwix UK/UA | Unchanged |
| 24 | **AnimeUnity** | 30 | it | AnimeMovie, Anime, OVA | doGior's Had Enough | Unchanged |
| 25 | **AnimeVietsubProvider** | 14 |  | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 26 | **AnimeWorld** | 20 | it | AnimeMovie, Anime, OVA | DieGon Repository | Unchanged |
| 27 | **Animexin** | 31 | en | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 28 | **AnimeYTX** | 12 | mx | Anime | cs-karma | Unchanged |
| 29 | **Animo** | 6 | en | Anime, AnimeMovie, OVA | raghav repo | Deferred: previous metadata, unverified upstream bytes |
| 30 | **AniPM** | 11 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 31 | **AniSnatch** | 3 | en | Anime, AnimeMovie, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 32 | **AniStream** | 1 | en | Anime, AnimeMovie | Desi Extensions | Unchanged |
| 33 | **AniSuge** | 11 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 34 | **AnitubeinuaProvider** | 22 | uk | Anime, AnimeMovie | CakesTwix UK/UA | Unchanged |
| 35 | **AniWaves** | 12 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 36 | **Aniworld** | 31 | de | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 37 | **Anizone** | 18 | en | Anime | Phisher Repo | Updated (verified by candidate policy) |
| 38 | **Anv** | 1 | en | Anime, AnimeMovie, OVA | MegaRepo Verified Immutable Recovery | Unchanged |
| 39 | **BambooUAProvider** | 14 | uk | Anime, AsianDrama | CakesTwix UK/UA | Unchanged |
| 40 | **GoTaku** | 15 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 41 | **HHkungfuProvider** | 5 |  | Anime, AnimeMovie | MegaRepo Verified Immutable Recovery | Unchanged |
| 42 | **HHPandaProvider** | 12 |  | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 43 | **HiAnime** | 5 | en | Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 44 | **JKAnimeProvider** | 9 | mx | Anime, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 45 | **Kickassanime** | 31 | en | AnimeMovie, Anime, OVA | Phisher Repo | Updated (verified by candidate policy) |
| 46 | **LatAnimeProvider** | 5 | mx | Anime, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 47 | **Miruro** | 7 | en | Anime, AnimeMovie, OVA | raghav repo | Deferred: previous metadata, unverified upstream bytes |
| 48 | **MonoschinosProvider** | 9 | mx | Anime, AnimeMovie, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 49 | **MundoDonghuaProvider** | 4 | es | Anime, OVA, AnimeMovie | Storm-ext Fork by redblacker8 | Unchanged |
| 50 | **NineAnime** | 11 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 51 | **OnePace** | 26 | en | Anime | Phisher Repo | Updated (verified by candidate policy) |
| 52 | **Otakutsu** | 4 | en | Anime, AnimeMovie | FLUMMOX Repo | Unchanged |
| 53 | **RaghavAnime** | 101 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 54 | **RaghavAnimeKitsu** | 52 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 55 | **ReAnime** | 15 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 56 | **ReyDonghuaProvider** | 2 | mx | Anime | Storm-ext Fork by redblacker8 | Unchanged |
| 57 | **Subsplease** | 4 | en | Anime | cs-karma | Unchanged |
| 58 | **TioAnimeProvider** | 4 | es | Anime, OVA | Storm-ext Fork by redblacker8 | Unchanged |
| 59 | **TRanimaci** | 17 | tr | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 60 | **TurkAnime** | 14 | tr | Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 61 | **TwoDHive** | 22 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 62 | **UnimayProvider** | 13 | uk | Anime, AnimeMovie | CakesTwix UK/UA | Unchanged |
| 63 | **Xanime** | 6 | en | Anime, AnimeMovie, OVA | raghav repo | Unchanged |
| 64 | **YanHH3DProvider** | 16 |  | Anime, AnimeMovie | MegaRepo Verified Immutable Recovery | Unchanged |

### 🇮🇳 Indian — 80 plugins

CloudStream display prefix: `[Indian]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **18+** | 2 | hi | NSFW | Desi Extensions | Deferred: previous metadata, unverified upstream bytes |
| 2 | **9kMovies** | 11 | hi | Movie, TvSeries, NSFW | Redowan CloudStream | Unchanged |
| 3 | **AllMovieLandProvider** | 31 | hi | Movie, TvSeries, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 4 | **AnimeDekhoProvider** | 71 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Unchanged |
| 5 | **Animedubhindi** | 9 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Unchanged |
| 6 | **Animesalt** | 19 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 7 | **AnimeVilla** | 4 | hi | Movie, TvSeries, Anime | Desi Extensions | Unchanged |
| 8 | **AnimeWorldIndia** | 14 | hi | Anime, AnimeMovie, Cartoon | raghav repo | Unchanged |
| 9 | **AniVortex** | 22 | hi | Anime, AnimeMovie, OVA, TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 10 | **BanglaPlex** | 12 | bn | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 11 | **BdixCircleftp** | 27 | bn | Movie, TvSeries, Anime, AnimeMovie, OVA, Cartoon, AsianDrama, Others, Documentary | Redowan CloudStream | Unchanged |
| 12 | **BdixDflix** | 10 | bn | Movie, TvSeries, Anime, AnimeMovie, OVA, Cartoon, AsianDrama, Others, Documentary | Redowan CloudStream | Unchanged |
| 13 | **BdixDhakaFlix** | 8 | bn | Movie, TvSeries, Anime, AnimeMovie, OVA, Cartoon, AsianDrama, Others, Documentary | Redowan CloudStream | Unchanged |
| 14 | **BdixICCFtp** | 3 | bn | Movie, TvSeries, Anime, AnimeMovie, OVA, Cartoon, AsianDrama, Others, Documentary | Redowan CloudStream | Deferred: previous metadata, unverified upstream bytes |
| 15 | **BilibiliProvider** | 38 | ta | Anime, Movies, TvSeries, Documentary | CNC Repo (All Language) | Unchanged |
| 16 | **Bollyflix** | 33 | hi | TvSeries, Movie, AsianDrama, Anime | CSX | Unchanged |
| 17 | **CastleTvProvider** | 48 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 18 | **Cinedoze** | 1 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 19 | **Cinefreak** | 18 | bn | Movie, TvSeries, Anime | Phisher Repo | Unchanged |
| 20 | **Cinemaluxe** | 36 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 21 | **CineTvProvider** | 37 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 22 | **CinevezProvider** | 1 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 23 | **CNC Verse** | 117 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 24 | **CNC Verse Mobile** | 15 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 25 | **Desicinemas** | 19 | hi | Movie, TvSeries | Phisher Repo | Unchanged |
| 26 | **DesiSerialsProvider** | 35 | hi | TvSeries | CNC Repo (All Language) | Unchanged |
| 27 | **DoFlixProvider** | 35 | ta | TvSeries, Movie | CNC Repo (All Language) | Unchanged |
| 28 | **DoraBash** | 25 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 29 | **DudeFilms** | 13 | hi | Movie, TvSeries | Phisher Repo | Unchanged |
| 30 | **EinthusanProvider** | 39 | ta | Movie | CNC Repo (All Language) | Unchanged |
| 31 | **EmwBD** | 16 | bn | Movie, TvSeries, AnimeMovie, AsianDrama, NSFW | Redowan CloudStream | Unchanged |
| 32 | **Fibwatch** | 20 | bn | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 33 | **Fivemovierulz** | 20 | ta | TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 34 | **Full4Movies** | 17 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 35 | **HDhub4u** | 57 | hi | Movie, TvSeries, Anime | Phisher Repo | Unchanged |
| 36 | **Hdmovie2** | 13 | hi | TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 37 | **HDOProvider** | 37 | ta | Movies, TvSeries | CNC Repo (All Language) | Unchanged |
| 38 | **Hindmoviez** | 26 | hi | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 39 | **India4Movies** | 1 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 40 | **IStreamFlare** | 14 | hi | AsianDrama, TvSeries, Anime, Movie, Cartoon, AnimeMovie | Phisher Repo | Updated (verified by candidate policy) |
| 41 | **Kartoons** | 19 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 42 | **KmMovies** | 6 | hi | Movie, TvSeries, Anime | Desi Extensions | Unchanged |
| 43 | **MassTamilanProvider** | 10 | ta | Music, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 44 | **Microtv** | 4 | hi | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 45 | **MLSBDProvider** | 37 | bn | Movie, TvSeries, AnimeMovie, AsianDrama | CNC Repo (All Language) | Unchanged |
| 46 | **MovieBox** | 14 | hi | Movie, TvSeries, Anime | Desi Extensions | Unchanged |
| 47 | **MovieBoxProvider** | 57 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 48 | **MovieBoxProviderIN** | 59 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 49 | **MovieLinkBDProvider** | 29 | bn | Movie, TvSeries, AnimeMovie, AsianDrama | CNC Repo (All Language) | Unchanged |
| 50 | **Movies4u** | 18 | hi | Movie, TvSeries | Phisher Repo | Unchanged |
| 51 | **MoviesDrive** | 33 | hi | TvSeries, Movie, AsianDrama, Anime | CSX | Unchanged |
| 52 | **MoviezwapProvider** | 34 | te | Movie | CNC Repo (All Language) | Unchanged |
| 53 | **Mp4Moviez** | 3 | hi | Movie, TvSeries, NSFW | Redowan CloudStream | Unchanged |
| 54 | **MultiMoviesProvider** | 59 | hi | Movie, TvSeries, Anime | Phisher Repo | Updated (verified by candidate policy) |
| 55 | **NetflixMirror** | 32 | hi | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 56 | **Netmirror** | 47 | hi | Movie, TvSeries | NetMirror Extension | Unchanged |
| 57 | **NetMovie** | 1 | hi | Movie, TvSeries, Anime | MegaRepo Verified Immutable Recovery | Unchanged |
| 58 | **OttSource** | 10 | hi | Movie, TvSeries | Desi Extensions | Unchanged |
| 59 | **PikashowProvider** | 34 | ta | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 60 | **Piratexplay** | 7 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 61 | **RareAnimesIndia** | 12 | hi | Anime, Cartoon, TvSeries, Movie | raghav repo | Unchanged |
| 62 | **RingZ** | 13 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 63 | **Rtally** | 54 | ta | Movie, TvSeries, Anime, AnimeMovie, AsianDrama | CNC Repo (All Language) | Unchanged |
| 64 | **SDmovies** | 4 | hi | TvSeries, Movie, AsianDrama, Anime, Torrent | Desi Extensions | Unchanged |
| 65 | **StreamFlixProvider** | 36 | ta | Movie, TvSeries, Anime | CNC Repo (All Language) | Unchanged |
| 66 | **StreamHubOne** | 63 | hi | Movie, TvSeries, Anime, AnimeMovie, AsianDrama | MegaRepo Verified Immutable Recovery | Unchanged |
| 67 | **Tamilblasters** | 12 | ta | Movie, TvSeries | Phisher Repo | Unchanged |
| 68 | **TamilDhoolProvider** | 42 | ta | TvSeries | CNC Repo (All Language) | Unchanged |
| 69 | **Tamilian** | 34 | ta | Movies | CNC Repo (All Language) | Unchanged |
| 70 | **TamilToon** | 9 | hi | Movie, TvSeries, Anime, AsianDrama | Desi Extensions | Unchanged |
| 71 | **The Movie Flix** | 31 | hi | TvSeries, Movie, Anime | Desi Extensions | Unchanged |
| 72 | **ToonHub** | 12 | hi | AnimeMovie, Anime, Cartoon | Phisher Repo | Unchanged |
| 73 | **Toonstream** | 16 | hi | AnimeMovie, Anime, Cartoon, TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 74 | **ToonTales** | 5 | hi | Cartoon | Phisher Repo | Unchanged |
| 75 | **Topcartoons** | 5 | hi | Cartoon | Phisher Repo | Unchanged |
| 76 | **VegaMovies** | 82 | hi | TvSeries, Movie, AsianDrama, Anime | CSX | Unchanged |
| 77 | **World4uFree** | 14 | hi | Movie, TvSeries | Adam Knight Custom Providers | Unchanged |
| 78 | **XonProvider** | 37 | ta | TvSeries, Movie, Anime | CNC Repo (All Language) | Unchanged |
| 79 | **ZDKSerials** | 3 | hi | TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 80 | **Zinkmovies** | 12 | hi | Movie, TvSeries, Anime | Phisher Repo | Unchanged |

### 🌙 Arabic — 36 plugins

CloudStream display prefix: `[Arabic]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **.Extension Rating تقييم الاضافات** | 1 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 2 | **3isk** | 2 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 3 | **Aflaam** | 2 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 4 | **Akwam** | 4 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 5 | **Alooytv** | 5 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 6 | **Anime-Phoenix** | 2 | ar | TvSeries, Anime, Movie | Re-3arabi | Unchanged |
| 7 | **Anime3rb** | 2 | ar | TvSeries, Anime | Re-3arabi | Unchanged |
| 8 | **Anime4up** | 4 | ar | TvSeries, Movie, Anime | Re-3arabi | Unchanged |
| 9 | **Animerco** | 4 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 10 | **AnimeRift** | 3 | ar | TvSeries, Anime, Movie | Re-3arabi | Unchanged |
| 11 | **AnimeWitcher** | 5 | ar | Anime | Re-3arabi | Unchanged |
| 12 | **Asia2tv 2** | 5 | ar | Movie, TvSeries, AsianDrama | Re-3arabi | Unchanged |
| 13 | **Brstej** | 4 | ar | Anime | Re-3arabi | Unchanged |
| 14 | **Cee (🇮🇶)** | 2 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 15 | **CimaClub** | 3 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 16 | **Cimalight** | 3 | ar | TvSeries, Movie, Anime | Re-3arabi | Unchanged |
| 17 | **Cimatn** | 1 | ar | TvSeries, Movie, Drama | Re-3arabi | Unchanged |
| 18 | **Dima toon** | 2 | ar | TvSeries, Anime | Re-3arabi | Unchanged |
| 19 | **Egydead** | 4 | ar | Movie, TvSeries, Anime, AsianDrama | Re-3arabi | Unchanged |
| 20 | **Elif** | 2 | ar | TvSeries, Anime, Movie | Re-3arabi | Unchanged |
| 21 | **Esheaq** | 27 | ar | Movie, TvSeries | cs-karma | Unchanged |
| 22 | **Eshek** | 4 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 23 | **Faselhd** | 7 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 24 | **Krmzy** | 2 | ar | TvSeries | cs-karma | Unchanged |
| 25 | **LodyNet** | 3 | ar | Movie, tvTypes | Re-3arabi | Unchanged |
| 26 | **Mycima** | 3 | ar | Movie, TvSeries, Anime, AsianDrama | Re-3arabi | Unchanged |
| 27 | **Shabakaty Cinemana (🇮🇶)** | 7 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 28 | **Shahid4u** | 5 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 29 | **Shahidwbas** | 2 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 30 | **TopCinema** | 2 | ar | Movie, tvTypes | Re-3arabi | Unchanged |
| 31 | **Tuktukcima** | 3 | ar | TvSeries, Movie | Re-3arabi | Unchanged |
| 32 | **TuniflexBlog** | 4 | ar | TvSeries, Anime, Movie | Re-3arabi | Unchanged |
| 33 | **Tuniflix** | 2 | ar | TvSeries, Movie, Drama | Re-3arabi | Unchanged |
| 34 | **VIU** | 3 | ar | TvSeries, Movie, Drama | Re-3arabi | Unchanged |
| 35 | **WeCima** | 4 | ar | Movie, tvTypes | Re-3arabi | Unchanged |
| 36 | **Witanime** | 4 | ar | TvSeries, Movie | Re-3arabi | Unchanged |

### 🌏 Asian — 50 plugins

CloudStream display prefix: `[Asian]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **Anichin** | 2 | id | Anime, AnimeMovie | Nonton Indo | Unchanged |
| 2 | **Animasu** | 2 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 3 | **AnimeIndo** | 2 | id | AnimeMovie, OVA, Anime, Movie | Nonton Indo | Unchanged |
| 4 | **AnimeInWeb** | 12 | id | Anime, AnimeMovie, OVA, TvSeries | raghav repo | Unchanged |
| 5 | **Animekhor** | 18 | zh | AnimeMovie, Anime | Phisher Repo | Updated (verified by candidate policy) |
| 6 | **Chikianimation** | 7 | zh | AnimeMovie, Anime | Phisher Repo | Updated (verified by candidate policy) |
| 7 | **DiziKorea** | 29 | tr | AsianDrama | MegaRepo Verified Immutable Recovery | Unchanged |
| 8 | **Donghuastream** | 25 | zh | Anime | Phisher Repo | Updated (verified by candidate policy) |
| 9 | **Donghub** | 4 | id | Anime, AnimeMovie | MegaRepo Verified Immutable Recovery | Unchanged |
| 10 | **DoramasFlixProvider** | 8 | mx | AsianDrama | Storm-ext Fork by redblacker8 | Unchanged |
| 11 | **DoramasLatinoX** | 9 | mx | AsianDrama | cs-karma | Unchanged |
| 12 | **DoramasYTProvider** | 7 | mx | AsianDrama | Storm-ext Fork by redblacker8 | Unchanged |
| 13 | **Dubbindo** | 2 | id | AsianDrama | cs-karma | Unchanged |
| 14 | **Dutamovie** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 15 | **FilmapikProvider** | 21 | id | Movie, TvSeries, AsianDrama, Anime | TheAlyss Repo | Unchanged |
| 16 | **Filmkita** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 17 | **Filmlokal** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 18 | **Idlix** | 3 | id | Movie, TvSeries | Nonton Indo | Unchanged |
| 19 | **IdlixProvider** | 31 | id | TvSeries, Movie, Anime, AsianDrama | Phisher Repo | Updated (verified by candidate policy) |
| 20 | **Indomax** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 21 | **Kawanfilm** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 22 | **KlikXXi** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 23 | **KoreanTurk** | 7 | tr | AsianDrama | MegaRepo Verified Immutable Recovery | Unchanged |
| 24 | **Kuramanime** | 5 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 25 | **Kuronime** | 2 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 26 | **LayarKaca** | 18 | id | Movie, TvSeries | cs-karma | Unchanged |
| 27 | **LayarKacaProvider** | 11 | id | AsianDrama, TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 28 | **LayarWarna** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 29 | **LK21** | 4 | id | Movie | Nonton Indo | Unchanged |
| 30 | **MidasXXi** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 31 | **Nekokun** | 5 | id | Anime | cs-karma | Unchanged |
| 32 | **Nekopoi** | 1 | id | NSFW | Nonton Indo | Unchanged |
| 33 | **Ngefilm** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 34 | **Nimegami** | 2 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 35 | **Nomat** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 36 | **OHLI24** | 8 | ko | AsianDrama, TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 37 | **Oploverz** | 2 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 38 | **Otakudesu** | 1 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 39 | **Pahe** | 3 | id | Movie, TvSeries | Nonton Indo | Unchanged |
| 40 | **Pencurimovie** | 9 | id | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 41 | **Pinoymoviepedia** | 6 | fil | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 42 | **Pmsm** | 11 | id | Movie, TvSeries | Phisher Repo | Updated (verified by candidate policy) |
| 43 | **Pusatmovie** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 44 | **Rebahin** | 1 | id | Movie, TvSeries | Nonton Indo | Unchanged |
| 45 | **Sarangfilm** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 46 | **Savefilm** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 47 | **SemiRebahin** | 1 | id | NSFW | Nonton Indo | Unchanged |
| 48 | **Sokuja** | 4 | id | AnimeMovie, OVA, Anime | Nonton Indo | Unchanged |
| 49 | **WGFilm21** | 1 | id | Movie, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 50 | **YlnimeProvider** | 6 | id | Anime, TvSeries, Movie | TheAlyss Repo | Unchanged |

### 📡 Live — 46 plugins

CloudStream display prefix: `[Live]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **ARD** | 5 | de | Movie, TvSeries, Live | Bnyro German Providers (reviewed pins) | Unchanged |
| 2 | **BasketballReplays** | 6 | en | Live | cs-karma | Unchanged |
| 3 | **BdixBdipTV** | 10 | bn | Live | Redowan CloudStream | Unchanged |
| 4 | **BdixCloudTV** | 6 | bn | Live | Redowan CloudStream | Unchanged |
| 5 | **BdixMyMovieBazarTV** | 6 | bn | Live | Redowan CloudStream | Deferred: previous metadata, unverified upstream bytes |
| 6 | **BdixRoarZoneTV** | 6 | bn | Live | Redowan CloudStream | Deferred: previous metadata, unverified upstream bytes |
| 7 | **CablevisionHdProvider** | 7 | mx | Live | Storm-ext Fork by redblacker8 | Unchanged |
| 8 | **CalcioStreaming** | 22 | it | Live | DieGon Repository | Unchanged |
| 9 | **CanliTV** | 10 | tr | Live | MegaRepo Verified Immutable Recovery | Unchanged |
| 10 | **CricifyProvider** | 78 | ta | Live | CNC Repo (All Language) | Unchanged |
| 11 | **DamiTVProvider** | 32 | en | Live | raghav repo | Unchanged |
| 12 | **Footballia** | 9 | en | Live | cs-karma | Unchanged |
| 13 | **FullMatchShows** | 4 | en | Movie, Others, live | Re-3arabi | Unchanged |
| 14 | **FullRaces** | 16 | en | Live, Others | cs-karma | Unchanged |
| 15 | **Huhu** | 7 |  | Live | DieGon Repository | Unchanged |
| 16 | **InatBox** | 24 | tr | Movie, TvSeries, Live | MegaRepo Verified Immutable Recovery | Unchanged |
| 17 | **IndianTVProvider** | 6 |  | Live | MegaRepo Verified Immutable Recovery | Unchanged |
| 18 | **IPTV** | 1 |  | Live | doGior's Had Enough | Unchanged |
| 19 | **IPTVPlayer** | 11 | hi | Live | Phisher Repo | Updated (verified by candidate policy) |
| 20 | **IPTVProvider** | 9 |  | Live | MegaRepo Verified Immutable Recovery | Unchanged |
| 21 | **IzziGoProvider** | 18 | mx | Movie, TvSeries, Live | Storm-ext Fork by redblacker8 | Unchanged |
| 22 | **LIVETVProvider** | 47 | en | Live | raghav repo | Unchanged |
| 23 | **LivXowProvider** | 27 | ta | Live | CNC Repo (All Language) | Unchanged |
| 24 | **NetNaija-box** | 8 | en | Movie, TvSeries, Live | raghav repo | Unchanged |
| 25 | **PlayFyProvider** | 21 | ta | Live | CNC Repo (All Language) | Unchanged |
| 26 | **PlayZTVProvider** | 53 | ta | Live | CNC Repo (All Language) | Unchanged |
| 27 | **PublicSportsIPTV** | 6 | en | Live | Phisher Repo | Updated (verified by candidate policy) |
| 28 | **QuickIPTV** | 9 | en | Live | Phisher Repo | Updated (verified by candidate policy) |
| 29 | **RadioIndiaProvider** | 35 | ta | Live | CNC Repo (All Language) | Unchanged |
| 30 | **RecTV** | 97 | tr | Movie, Live, TvSeries | MegaRepo Verified Immutable Recovery | Unchanged |
| 31 | **ReplayZone** | 4 | en | Live | raghav repo | Deferred: previous metadata, unverified upstream bytes |
| 32 | **SKTechProvider** | 65 | ta | Live | CNC Repo (All Language) | Unchanged |
| 33 | **SportzxProvider** | 36 | ta | Live | CNC Repo (All Language) | Unchanged |
| 34 | **StreamCenter** | 14 | it | TvSeries, Movie, AsianDrama, Anime, Torrent, Live, Others | doGior's Had Enough | Unchanged |
| 35 | **Streamed** | 31 | en | Live | cs-karma | Unchanged |
| 36 | **Syrialive** | 4 | ar | TvSeries, Live | Re-3arabi | Unchanged |
| 37 | **TamilUltraProvider** | 42 | ta | Live | CNC Repo (All Language) | Unchanged |
| 38 | **TV** | 5 |  | Live | DieGon Repository | Unchanged |
| 39 | **TVGarden** | 12 | en | Live | cs-karma | Unchanged |
| 40 | **TwitchProvider** | 2 |  | Live | ReCloudStream Official Extensions | Unchanged |
| 41 | **Vavoo** | 7 |  | Live | doGior's Had Enough | Unchanged |
| 42 | **WatchWrestling** | 21 | en | Live | cs-karma | Unchanged |
| 43 | **XtreamIPTVProvider** | 1 |  | Live | MegaRepo Verified Immutable Recovery | Unchanged |
| 44 | **Yacintv** | 6 | ar | TvSeries, Live, Movie | Re-3arabi | Unchanged |
| 45 | **YoutubeProvider** | 1 |  | Other, Live, TvSeries | ReCloudStream Official Extensions | Unchanged |
| 46 | **ZDF** | 1 | de | Movie, TvSeries, Live, Documentary | Bnyro German Providers (reviewed pins) | Unchanged |

### 🏟️ Sports — 2 plugins

CloudStream display prefix: `[Sports]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **FootReplays** | 6 | en | Others | Redowan CloudStream | Unchanged |
| 2 | **FullReplays** | 6 | en | Others | Redowan CloudStream | Deferred: previous metadata, unverified upstream bytes |

### 🛠️ Tools — 13 plugins

CloudStream display prefix: `[Tools]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **Jellyfin** | 12 | en | TvSeries, Anime, Movie, Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 2 | **M3UPlaylistPlayerProvider** | 22 | en | Live | CNC Repo (All Language) | Unchanged |
| 3 | **RandomEpisode** | 1 | en | Others | RandomEpisode (reviewed publisher pin) | Unchanged |
| 4 | **SectionOrganizer** | 4 |  | All | DieGon Repository | Unchanged |
| 5 | **Stremio** | 14 | it | TvSeries, Movie | DieGon Repository | Unchanged |
| 6 | **StremioAddon** | 24 | en | TvSeries, Movie, Torrent | Phisher Repo | Updated (verified by candidate policy) |
| 7 | **StremioProvider** | 7 |  | TvSeries, Anime, Movie | MegaRepo Verified Immutable Recovery | Unchanged |
| 8 | **StremioX** | 33 | en | TvSeries, Movie | Phisher Repo | Updated (verified by candidate policy) |
| 9 | **SubscriptionManager** | 18 |  | Movie, TvSeries | CNC Repo (All Language) | Unchanged |
| 10 | **SyncPlugin** | 5 | uk | Others | CakesTwix UK/UA | Unchanged |
| 11 | **SyncStream** | 11 |  | Others | DieGon Repository | Unchanged |
| 12 | **Torrentio** | 9 | it | Movie, TvSeries, Torrent, Documentary | DieGon Repository | Unchanged |
| 13 | **WatchParty** | 5 |  | Others | DieGon Repository | Unchanged |

### 🔞 Adult — 74 plugins

CloudStream display prefix: `[Adult]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **actionviewphotography** | 12 | en | NSFW | CXXX | Unchanged |
| 2 | **AllPornStream** | 7 | en | NSFW | CXXX | Unchanged |
| 3 | **AnimeIdHentai** | 2 | en | NSFW | CXXX | Unchanged |
| 4 | **Asianpinay** | 3 | en | NSFW | CXXX | Unchanged |
| 5 | **Cam4** | 1 | en | NSFW | CXXX | Unchanged |
| 6 | **Chatrubate** | 4 | en | NSFW | CXXX | Unchanged |
| 7 | **CornHubProvider** | 3 | en | NSFW | CXXX | Unchanged |
| 8 | **Desisins** | 4 | hi | NSFW | CXXX | Unchanged |
| 9 | **DesiXFlix** | 4 | en | NSFW | CXXX | Unchanged |
| 10 | **Eporner** | 14 | en | NSFW | CXXX | Unchanged |
| 11 | **FreePornVideos** | 5 | en | NSFW | CXXX | Unchanged |
| 12 | **FullPorner** | 2 | en | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 13 | **FXPrnHD** | 4 | en | NSFW | CXXX | Unchanged |
| 14 | **Hahomoe** | 8 | en | NSFW | CXXX | Unchanged |
| 15 | **Hanime** | 9 | en | NSFW | CXXX | Unchanged |
| 16 | **Happy2hub** | 2 | en | NSFW | CXXX | Unchanged |
| 17 | **HdAbla** | 2 | tr | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 18 | **HentaiCity** | 1 | en | NSFW | CXXX | Unchanged |
| 19 | **HentaiHaven** | 7 | en | NSFW | CXXX | Unchanged |
| 20 | **HentaiPro** | 2 | en | NSFW | CXXX | Unchanged |
| 21 | **HentaiUkrProvider** | 6 | uk | NSFW | CakesTwix UK/UA | Unchanged |
| 22 | **Hqporner** | 4 | en | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 23 | **HStream** | 2 | en | NSFW | CXXX | Unchanged |
| 24 | **IncestFlix** | 2 | en | NSFW | CXXX | Unchanged |
| 25 | **InternetChicks** | 5 | en | NSFW | CXXX | Unchanged |
| 26 | **ixiporn** | 17 | en | NSFW | CXXX | Unchanged |
| 27 | **JavFreeProvider** | 9 | en | NSFW | CXXX | Deferred: previous metadata, unverified upstream bytes |
| 28 | **JavGuru** | 8 | en | NSFW | CXXX | Unchanged |
| 29 | **JAVHd** | 9 | en | NSFW | CXXX | Unchanged |
| 30 | **JavMost** | 6 | en | NSFW | CXXX | Unchanged |
| 31 | **JAVPoint** | 14 | en | NSFW | CXXX | Unchanged |
| 32 | **Javtiful** | 3 | en | NSFW | CXXX | Unchanged |
| 33 | **Javx** | 3 | en | NSFW | CXXX | Unchanged |
| 34 | **Kalite18** | 2 | tr | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 35 | **KRX18** | 2 | en | NSFW | CXXX | Unchanged |
| 36 | **Longvideos** | 3 | en | NSFW | CXXX | Unchanged |
| 37 | **Mangoporn** | 3 | en | NSFW | CXXX | Unchanged |
| 38 | **MissAV** | 11 | en | NSFW | CXXX | Unchanged |
| 39 | **NetflavProvider** | 3 |  | NSFW | CXXX | Unchanged |
| 40 | **NoodleMagazineProvider** | 14 | en | NSFW | CXXX | Unchanged |
| 41 | **Onlyjerk** | 10 | en | NSFW | CXXX | Unchanged |
| 42 | **OpJav** | 7 | en | NSFW | CXXX | Deferred: previous metadata, unverified upstream bytes |
| 43 | **Paradisehill** | 1 | en | NSFW | CXXX | Unchanged |
| 44 | **Perverzija** | 7 | en | NSFW | CXXX | Unchanged |
| 45 | **Porn4fans** | 5 | en | NSFW | CXXX | Unchanged |
| 46 | **Porngrey** | 1 | en | NSFW | CXXX | Unchanged |
| 47 | **PornHits** | 9 | en | NSFW | CXXX | Unchanged |
| 48 | **Pornhoarder** | 8 | en | NSFW | CXXX | Unchanged |
| 49 | **Pornken** | 5 | en | NSFW | CXXX | Unchanged |
| 50 | **Pornmz** | 3 | en | NSFW | CXXX | Unchanged |
| 51 | **PornoAnne** | 3 | tr | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 52 | **Pornobae** | 3 | en | NSFW | CXXX | Unchanged |
| 53 | **PornOne** | 3 | en | NSFW | CXXX | Unchanged |
| 54 | **Porntrex** | 4 | en | NSFW | CXXX | Unchanged |
| 55 | **Sextb** | 3 | en | NSFW | CXXX | Unchanged |
| 56 | **spankbang** | 14 | en | NSFW | CXXX | Unchanged |
| 57 | **SuperJav** | 7 | en | NSFW | CXXX | Unchanged |
| 58 | **SxyPrn** | 8 | en | NSFW | CXXX | Unchanged |
| 59 | **TollyPro** | 26 | hi | NSFW | CXXX | Unchanged |
| 60 | **TrendyPorn** | 4 | en | NSFW | CXXX | Unchanged |
| 61 | **Uncut99** | 2 | hi | NSFW | CXXX | Unchanged |
| 62 | **UncutMaza** | 8 | hi | NSFW | CXXX | Unchanged |
| 63 | **Vlxx** | 7 | en | NSFW | CXXX | Unchanged |
| 64 | **Whoreshub** | 3 | en | NSFW | CXXX | Unchanged |
| 65 | **Xhamster** | 1 | vi | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 66 | **Xmaza** | 16 | en | NSFW | CXXX | Unchanged |
| 67 | **Xmovies4u** | 2 | en | NSFW | CXXX | Unchanged |
| 68 | **Xnhau** | 1 | vi | NSFW | CXXX | Unchanged |
| 69 | **XNXX** | 2 | en | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 70 | **XPrimeHub** | 7 | hi | NSFW | CXXX | Unchanged |
| 71 | **Xtapes** | 7 | en | NSFW | CXXX | Unchanged |
| 72 | **Xvideos** | 2 | en | NSFW | CXXX | Unchanged |
| 73 | **YesPornPlease** | 7 | en | NSFW | CXXX | Unchanged |
| 74 | **YMaal** | 1 | hi | NSFW | CXXX | Unchanged |

### 📦 Other — 42 plugins

CloudStream display prefix: `[Other]`

| # | Plugin | Ver. | Lang | Types | Source | Change |
| ---: | --- | ---: | --- | --- | --- | --- |
| 1 | **AllWish** | 18 | en | All | Phisher Repo | Deferred: previous metadata, unverified upstream bytes |
| 2 | **AniyomiProvider** | 8 |  | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 3 | **AriaOfSorrow** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 4 | **AvatarAirbender** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 5 | **C3TV** | 5 | de | Others | Bnyro German Providers (reviewed pins) | Unchanged |
| 6 | **Castlevania** | 8 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 7 | **Contra** | 10 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 8 | **Cross-Device Sync** | 9 |  |  | MegaRepo Verified Immutable Recovery | Unchanged |
| 9 | **DailymotionProvider** | 4 |  | Others | ReCloudStream Official Extensions | Unchanged |
| 10 | **DesertStrike** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 11 | **Doom** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 12 | **FlappyBird** | 8 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 13 | **Game2048** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 14 | **GoldenAudiobook** | 36 | en | Others | CNC Repo (All Language) | Unchanged |
| 15 | **GoldenAudiobooks** | 2 | en | Others | Phisher Repo | Updated (verified by candidate policy) |
| 16 | **IfsaLog** | 3 | tr | NSFW | MegaRepo Verified Immutable Recovery | Unchanged |
| 17 | **InternetArchiveProvider** | 1 |  | Others | ReCloudStream Official Extensions | Unchanged |
| 18 | **InvidiousProvider** | 9 |  | Others | ReCloudStream Official Extensions | Unchanged |
| 19 | **JackieChan** | 4 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 20 | **JPFilms** | 10 | en | AsianDrama | cs-karma | Unchanged |
| 21 | **KissKH** | 5 | en | AsianDrama | cs-karma | Unchanged |
| 22 | **LibriVoxAudiobook** | 36 | en | Others | CNC Repo (All Language) | Unchanged |
| 23 | **LittleMermaid** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 24 | **MedalOfHonor** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 25 | **Megakino** | 7 | de | Movie,Anime,Cartoon | Phisher Repo | Updated (verified by candidate policy) |
| 26 | **MegaProvider** | 2 | en |  | MegaRepo Verified Immutable Recovery | Unchanged |
| 27 | **MetalSlugAdvance** | 7 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 28 | **MinishCap** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 29 | **MonPlayerProvider** | 9 |  | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 30 | **Nebula** | 1 | en | Others | doGior's Had Enough | Unchanged |
| 31 | **OnePiece** | 16 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 32 | **OnShort** | 4 | en | AsianDrama | cs-karma | Unchanged |
| 33 | **Pokemon** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 34 | **PrinceOfPersia** | 10 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 35 | **SeriousSam** | 4 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 36 | **SuperMario** | 14 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 37 | **TekkenAdvance** | 7 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 38 | **TombRaider** | 1 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |
| 39 | **Ultima** | 65 | en | All | Phisher Repo | Unchanged |
| 40 | **UltimaBeta** | 7 | en | All | MegaRepo Verified Immutable Recovery | Unchanged |
| 41 | **YouTube** | 15 |  | Others | doGior's Had Enough | Unchanged |
| 42 | **Zelda** | 8 | en | Others | MegaRepo Verified Immutable Recovery | Unchanged |


Source duplicate decisions below describe initial upstream selection; the guarded integrity gate may defer that candidate or preserve a verified older binary.

## 🔁 Duplicate handling

When the same plugin is published by more than one source, the highest version is preferred; source priority breaks version ties. Unreachable candidates are skipped in favor of a reachable alternative when possible.

| Plugin | Selected | Skipped |
| --- | --- | --- |
| AltaDefinizione | DieGon Repository v25 | doGior's Had Enough v8 (lower version) |
| AltadefinizioneProvider | MegaRepo Verified Immutable Recovery v1 | Gian-Fr Italian Provider v1 (lower source priority) |
| AniKoto | CNC Repo (All Language) v12 | Phisher Repo v9 (lower version) |
| Anilight | Phisher Repo v6 | raghav repo v2 (lower version) |
| AnimeciX | MegaRepo Verified Immutable Recovery v21 | Turkish Providers Repository \| @KekikAkademi v21 (lower source priority) |
| Animedubhindi | Phisher Repo v14 | Desi Extensions v5 (lower version) |
| AnimeHayProvider | MegaRepo Verified Immutable Recovery v11 | Vietnamese CloudStream Index v11 (lower source priority) |
| AnimeTH | raghav repo v7 | MegaRepo Verified Immutable Recovery v1 (lower version) |
| AnimeUnity | doGior's Had Enough v30 | DieGon Repository v21 (lower version) |
| AnimeVietsubProvider | MegaRepo Verified Immutable Recovery v14 | Vietnamese CloudStream Index v14 (lower source priority) |
| AnimeWorld | DieGon Repository v20 | doGior's Had Enough v18 (lower version) |
| AnimeWorld | DieGon Repository v20 | cs-karma v5 (lower version) |
| Animexin | Phisher Repo v31 | Nonton Indo v1 (lower version) |
| AniPM | raghav repo v11 | Phisher Repo v6 (lower version) |
| AniyomiProvider | MegaRepo Verified Immutable Recovery v8 | Aniyomi Compat v8 (lower source priority) |
| Anizone | Phisher Repo v18 | Desi Extensions v4 (lower version) |
| Anv | raghav repo v8 | MegaRepo Verified Immutable Recovery v1 (lower version) |
| AriaOfSorrow | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| Arte | DieGon Repository v5 | doGior's Had Enough v4 (lower version) |
| AvatarAirbender | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| BanglaPlex | Phisher Repo v12 | Redowan CloudStream v5 (lower version) |
| BelgeselX | MegaRepo Verified Immutable Recovery v12 | Turkish Providers Repository \| @KekikAkademi v12 (lower source priority) |
| BingedReview | MegaRepo Verified Immutable Recovery v3 | Cinephile v3 (lower source priority) |
| BluPhimProvider | MegaRepo Verified Immutable Recovery v16 | Vietnamese CloudStream Index v16 (lower source priority) |
| Bollyflix | Phisher Repo v36 | CSX v33 (lower version) |
| CalcioStreaming | DieGon Repository v22 | doGior's Had Enough v15 (lower version) |
| CanliTV | MegaRepo Verified Immutable Recovery v10 | Turkish Providers Repository \| @KekikAkademi v10 (lower source priority) |
| Castlevania | MegaRepo Verified Immutable Recovery v8 | Ayu CloudStream Games v8 (lower source priority) |
| Cinedoze | Adam Knight Custom Providers v1 | Redowan CloudStream v1 (lower source priority) |
| CizgiMax | MegaRepo Verified Immutable Recovery v8 | Turkish Providers Repository \| @KekikAkademi v8 (lower source priority) |
| Contra | MegaRepo Verified Immutable Recovery v10 | Ayu CloudStream Games v10 (lower source priority) |
| Ddizi | MegaRepo Verified Immutable Recovery v10 | Turkish Providers Repository \| @KekikAkademi v10 (lower source priority) |
| DesertStrike | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| DiziBox | MegaRepo Verified Immutable Recovery v23 | Turkish Providers Repository \| @KekikAkademi v23 (lower source priority) |
| DiziKorea | MegaRepo Verified Immutable Recovery v29 | Turkish Providers Repository \| @KekikAkademi v29 (lower source priority) |
| Dizilla | MegaRepo Verified Immutable Recovery v39 | Turkish Providers Repository \| @KekikAkademi v39 (lower source priority) |
| DiziMom | MegaRepo Verified Immutable Recovery v35 | Turkish Providers Repository \| @KekikAkademi v35 (lower source priority) |
| DiziPal | MegaRepo Verified Immutable Recovery v32 | Turkish Providers Repository \| @KekikAkademi v32 (lower source priority) |
| DiziYou | MegaRepo Verified Immutable Recovery v23 | Turkish Providers Repository \| @KekikAkademi v23 (lower source priority) |
| Donghub | MegaRepo Verified Immutable Recovery v4 | Nonton Indo v4 (lower source priority) |
| Doom | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| DramaDrip | MegaRepo Verified Immutable Recovery v3 | Kim Recovery Builds v3 (lower source priority) |
| DramaFull | MegaRepo Verified Immutable Recovery v1 | StreamPlay Recovery Builds v1 (lower source priority) |
| Dutamovie | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| FilmBip | MegaRepo Verified Immutable Recovery v11 | Turkish Providers Repository \| @KekikAkademi v11 (lower source priority) |
| Filmkita | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| Filmlokal | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| FilmMakinesi | MegaRepo Verified Immutable Recovery v40 | Turkish Providers Repository \| @KekikAkademi v40 (lower source priority) |
| FilmModu | MegaRepo Verified Immutable Recovery v15 | Turkish Providers Repository \| @KekikAkademi v15 (lower source priority) |
| FlappyBird | MegaRepo Verified Immutable Recovery v8 | Ayu CloudStream Games v8 (lower source priority) |
| FullHDFilm | MegaRepo Verified Immutable Recovery v35 | Turkish Providers Repository \| @KekikAkademi v35 (lower source priority) |
| FullHDFilmizlesene | MegaRepo Verified Immutable Recovery v27 | Turkish Providers Repository \| @KekikAkademi v27 (lower source priority) |
| FullPorner | MegaRepo Verified Immutable Recovery v2 | Turkish Providers Repository \| @KekikAkademi v2 (lower source priority) |
| FullPorner | MegaRepo Verified Immutable Recovery v2 | CXXX v2 (lower source priority) |
| Game2048 | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| GoTaku | raghav repo v15 | Phisher Repo v4 (lower version) |
| GuardaSerieProvider | MegaRepo Verified Immutable Recovery v1 | Gian-Fr Italian Provider v1 (lower source priority) |
| Hanime | CXXX v9 | Nonton Indo v4 (lower version) |
| HdAbla | MegaRepo Verified Immutable Recovery v2 | Turkish Providers Repository \| @KekikAkademi v2 (lower source priority) |
| HDFilmCehennemi | MegaRepo Verified Immutable Recovery v23 | Turkish Providers Repository \| @KekikAkademi v23 (lower source priority) |
| HDhub4u | Phisher Repo v69 | Desi Extensions v4 (lower version) |
| HDhub4u | Phisher Repo v69 | raghav repo v1 (lower version) |
| HHkungfuProvider | MegaRepo Verified Immutable Recovery v5 | Vietnamese CloudStream Index v5 (lower source priority) |
| HHPandaProvider | MegaRepo Verified Immutable Recovery v12 | Vietnamese CloudStream Index v12 (lower source priority) |
| Hqporner | MegaRepo Verified Immutable Recovery v4 | Turkish Providers Repository \| @KekikAkademi v4 (lower source priority) |
| Hqporner | MegaRepo Verified Immutable Recovery v4 | CXXX v3 (lower version) |
| Idlix | Nonton Indo v10 | CloudX-V2 v1 (lower version) |
| IfsaLog | MegaRepo Verified Immutable Recovery v3 | Turkish Providers Repository \| @KekikAkademi v3 (lower source priority) |
| InatBox | MegaRepo Verified Immutable Recovery v24 | Turkish Providers Repository \| @KekikAkademi v24 (lower source priority) |
| India4Movies | Desi Extensions v2 | Adam Knight Custom Providers v1 (lower version) |
| IndianTVProvider | MegaRepo Verified Immutable Recovery v6 | Kim Recovery Builds v6 (lower source priority) |
| Indomax | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| IPTVProvider | MegaRepo Verified Immutable Recovery v9 | Tearrs Vietnamese Extension v9 (lower source priority) |
| JackieChan | MegaRepo Verified Immutable Recovery v4 | Ayu CloudStream Games v4 (lower source priority) |
| JetFilmizle | MegaRepo Verified Immutable Recovery v41 | Turkish Providers Repository \| @KekikAkademi v41 (lower source priority) |
| JustPlay | raghav repo v67 | MegaRepo Verified Immutable Recovery v12 (lower version) |
| Kalite18 | MegaRepo Verified Immutable Recovery v2 | Turkish Providers Repository \| @KekikAkademi v2 (lower source priority) |
| Kawanfilm | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| KKPhimProvider | MegaRepo Verified Immutable Recovery v10 | Vietnamese CloudStream Index v10 (lower source priority) |
| KlikXXi | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| KoreanTurk | MegaRepo Verified Immutable Recovery v7 | Turkish Providers Repository \| @KekikAkademi v7 (lower source priority) |
| Krmzy | cs-karma v2 | Re-3arabi v2 (lower source priority) |
| KultFilmler | MegaRepo Verified Immutable Recovery v14 | Turkish Providers Repository \| @KekikAkademi v14 (lower source priority) |
| Latanime | cs-karma v9 | Phisher Repo v6 (lower version) |
| LayarKaca | cs-karma v18 | CloudX-V2 v1 (lower version) |
| LayarWarna | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| LittleMermaid | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| MedalOfHonor | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| MegaProvider | MegaRepo Verified Immutable Recovery v2 | Mega Repository v2 (lower source priority) |
| MetalSlugAdvance | MegaRepo Verified Immutable Recovery v7 | Ayu CloudStream Games v7 (lower source priority) |
| MidasXXi | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| MinishCap | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| MonPlayerProvider | MegaRepo Verified Immutable Recovery v9 | Tearrs Vietnamese Extension v9 (lower source priority) |
| MovieBox | Desi Extensions v15 | Nonton Indo v6 (lower version) |
| MovieBox | Desi Extensions v15 | CloudX-V2 v1 (lower version) |
| MovieBoxProvider | CNC Repo (All Language) v58 | Phisher Repo v54 (lower version) |
| MovieBoxProvider | CNC Repo (All Language) v58 | TheAlyss Repo v11 (lower version) |
| Movies4u | Phisher Repo v31 | Desi Extensions v1 (lower version) |
| MoviesDrive | Phisher Repo v44 | CSX v33 (lower version) |
| MoviesDrive | Phisher Repo v44 | Desi Extensions v19 (lower version) |
| Moviesmod | Phisher Repo v45 | CSX v33 (lower version) |
| Moviesmod | Phisher Repo v45 | Desi Extensions v3 (lower version) |
| Mp4Moviez | Redowan CloudStream v4 | Cinephile v1 (lower version) |
| NetflixMirror | MegaRepo Verified Immutable Recovery v32 | Turkish Providers Repository \| @KekikAkademi v32 (lower source priority) |
| NetflixMirrorProvider | MegaRepo Verified Immutable Recovery v44 | StreamPlay Recovery Builds v44 (lower source priority) |
| NetMovie | MegaRepo Verified Immutable Recovery v1 | Desi Extensions v1 (lower source priority) |
| Ngefilm | MegaRepo Verified Immutable Recovery v1 | Nonton Indo v1 (lower source priority) |
| Ngefilm | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| Nomat | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| OHiTVProvider | MegaRepo Verified Immutable Recovery v2 | Vietnamese CloudStream Index v2 (lower source priority) |
| OnePiece | MegaRepo Verified Immutable Recovery v16 | Ayu CloudStream Games v16 (lower source priority) |
| OPhimProvider | MegaRepo Verified Immutable Recovery v10 | Vietnamese CloudStream Index v10 (lower source priority) |
| Pencurimovie | Phisher Repo v9 | CloudX-V2 v1 (lower version) |
| PhimLongTiengProvider | MegaRepo Verified Immutable Recovery v12 | Vietnamese CloudStream Index v12 (lower source priority) |
| PhimMoiProvider | MegaRepo Verified Immutable Recovery v9 | Vietnamese CloudStream Index v9 (lower source priority) |
| PhimTuoiThoProvider | MegaRepo Verified Immutable Recovery v5 | Vietnamese CloudStream Index v5 (lower source priority) |
| Pokemon | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| PornoAnne | MegaRepo Verified Immutable Recovery v3 | Turkish Providers Repository \| @KekikAkademi v3 (lower source priority) |
| PpvProvider | Storm-ext Fork by redblacker8 v4 | CNC Repo (All Language) v4 (lower source priority) |
| PrinceOfPersia | MegaRepo Verified Immutable Recovery v10 | Ayu CloudStream Games v10 (lower source priority) |
| Pusatmovie | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| RareFilmm | CloudStreamHub Recovery Builds v20 | Turkish Providers Repository \| @KekikAkademi v3 (lower version) |
| ReAnime | raghav repo v15 | Phisher Repo v7 (lower version) |
| RecTV | MegaRepo Verified Immutable Recovery v97 | Turkish Providers Repository \| @KekikAkademi v97 (lower source priority) |
| Rowdy | MegaRepo Verified Immutable Recovery v21 | Rowdy Recovery Builds v21 (lower source priority) |
| Sarangfilm | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| Savefilm | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| SeriousSam | MegaRepo Verified Immutable Recovery v4 | Ayu CloudStream Games v4 (lower source priority) |
| SetFilmIzle | MegaRepo Verified Immutable Recovery v24 | Turkish Providers Repository \| @KekikAkademi v24 (lower source priority) |
| SezonlukDizi | MegaRepo Verified Immutable Recovery v6 | Turkish Providers Repository \| @KekikAkademi v6 (lower source priority) |
| SinemaCX | MegaRepo Verified Immutable Recovery v18 | Turkish Providers Repository \| @KekikAkademi v18 (lower source priority) |
| SkymoviesHD | MegaRepo Verified Immutable Recovery v1 | Cinephile v1 (lower source priority) |
| Sokuja | Nonton Indo v4 | cs-karma v3 (lower version) |
| StreamHubOne | Desi Extensions v109 | MegaRepo Verified Immutable Recovery v63 (lower version) |
| StreamingCommunity | DieGon Repository v54 | doGior's Had Enough v35 (lower version) |
| StremioProvider | MegaRepo Verified Immutable Recovery v7 | Tearrs Vietnamese Extension v7 (lower source priority) |
| SuperFilmGeldi | MegaRepo Verified Immutable Recovery v22 | Turkish Providers Repository \| @KekikAkademi v22 (lower source priority) |
| SuperMario | MegaRepo Verified Immutable Recovery v14 | Ayu CloudStream Games v14 (lower source priority) |
| SyncProvider | MegaRepo Verified Immutable Recovery v9 | Tearrs Vietnamese Extension v9 (lower source priority) |
| TekkenAdvance | MegaRepo Verified Immutable Recovery v7 | Ayu CloudStream Games v7 (lower source priority) |
| TheMoviesFlix | raghav repo v28 | Redowan CloudStream v8 (lower version) |
| TLCtr | MegaRepo Verified Immutable Recovery v19 | Turkish Providers Repository \| @KekikAkademi v19 (lower source priority) |
| TombRaider | MegaRepo Verified Immutable Recovery v1 | Ayu CloudStream Games v1 (lower source priority) |
| TorrentsV1 | raghav repo v28 | MegaRepo Verified Immutable Recovery v22 (lower version) |
| TRanimaci | MegaRepo Verified Immutable Recovery v17 | Turkish Providers Repository \| @KekikAkademi v17 (lower source priority) |
| TRasyalog | MegaRepo Verified Immutable Recovery v52 | Turkish Providers Repository \| @KekikAkademi v52 (lower source priority) |
| TurkAnime | MegaRepo Verified Immutable Recovery v14 | Turkish Providers Repository \| @KekikAkademi v14 (lower source priority) |
| TV | DieGon Repository v5 | doGior's Had Enough v3 (lower version) |
| TVGarden | cs-karma v12 | Re-3arabi v3 (lower version) |
| TvPhimProvider | MegaRepo Verified Immutable Recovery v11 | Vietnamese CloudStream Index v11 (lower source priority) |
| UgurFilm | MegaRepo Verified Immutable Recovery v13 | Turkish Providers Repository \| @KekikAkademi v13 (lower source priority) |
| UltimaBeta | MegaRepo Verified Immutable Recovery v7 | Kim Recovery Builds v7 (lower source priority) |
| VegaMovies | Phisher Repo v94 | CSX v82 (lower version) |
| VegaMovies | Phisher Repo v94 | Desi Extensions v21 (lower version) |
| VegaMovies | Phisher Repo v94 | raghav repo v11 (lower version) |
| VipPhimProvider | MegaRepo Verified Immutable Recovery v9 | Vietnamese CloudStream Index v9 (lower source priority) |
| ViStreamProvider | MegaRepo Verified Immutable Recovery v35 | Tearrs Vietnamese Extension v35 (lower source priority) |
| Watch2Movies | MegaRepo Verified Immutable Recovery v5 | Turkish Providers Repository \| @KekikAkademi v5 (lower source priority) |
| WatchParty | Phisher Repo v5 | DieGon Repository v5 (lower source priority) |
| WebteIzle | MegaRepo Verified Immutable Recovery v15 | Turkish Providers Repository \| @KekikAkademi v15 (lower source priority) |
| WGFilm21 | MegaRepo Verified Immutable Recovery v1 | CloudX-V2 v1 (lower source priority) |
| Xhamster | MegaRepo Verified Immutable Recovery v1 | Turkish Providers Repository \| @KekikAkademi v1 (lower source priority) |
| Xhamster | MegaRepo Verified Immutable Recovery v1 | CXXX v1 (lower source priority) |
| XNXX | MegaRepo Verified Immutable Recovery v2 | Turkish Providers Repository \| @KekikAkademi v2 (lower source priority) |
| XNXX | MegaRepo Verified Immutable Recovery v2 | CXXX v2 (lower source priority) |
| XonProvider | CNC Repo (All Language) v37 | Phisher Repo v12 (lower version) |
| XtreamIPTVProvider | MegaRepo Verified Immutable Recovery v1 | Tearrs Vietnamese Extension v1 (lower source priority) |
| YanHH3DProvider | MegaRepo Verified Immutable Recovery v16 | Vietnamese CloudStream Index v16 (lower source priority) |
| YouTube | doGior's Had Enough v15 | Re-3arabi v3 (lower version) |
| Zelda | MegaRepo Verified Immutable Recovery v8 | Ayu CloudStream Games v8 (lower source priority) |

## 🤖 Automation & monitoring

- Guarded production aggregation is scheduled daily at **00:17 UTC** and on relevant configuration changes; GitHub may delay scheduled runs.
- A separate read-only package integrity audit is scheduled daily at **03:43 UTC**; it compares upstream metadata and rotates direct package SHA-256 checks without modifying published manifests.
- Custom-provider website health runs every day at **01:30 UTC** and on custom provider source changes.
- Publication pushes retry automatically up to **3 times** before a workflow is marked failed.
- Runtime health is advisory: a temporary provider-site outage is reported but does not remove or overwrite the last known-good production catalog.

## 🧭 Status files

- STATUS.md on the builds branch — detailed current health report
- BUILD_HISTORY.md on the builds branch — successful publication history
- merge-report.json on the builds branch — machine-readable build report
- provenance.json on the builds branch — original source/author provenance retained for maintenance
- RELEASE_NOTES.md on the builds branch — auto-generated notes for the latest production diff
- release-diff.json on the builds branch — machine-readable plugin/source/custom-provider change details

## 🛡️ Publication safety

Production is not overwritten when an active source index fails. A large unexpected catalog drop is also blocked by the safety gate, so the last known-good catalog remains live.

## 🧰 Repository architecture

This is an aggregator, not a source-code fork. Published CloudStream package URLs are consumed from upstream indexes; the installer-facing catalog is branded as maintained by Adam Knight, while original provenance is retained separately for maintenance and attribution.

## ⚖️ Disclaimer

This repository is an index/aggregation project and does not host video or media content. Package reachability does not guarantee that every third-party provider website is operational at runtime.

*Maintained by Adam Knight*
