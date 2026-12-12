# German Providers eligibility follow-up — 2026-12-12

Baseline: 539 published identities at builds commit eaf097ee6f0bb2d328784456ca1ba597d9882eaf.
PR #507 is superseded by #611 and this targeted follow-up.

The previous license screening missed an explicit GNU GPL version 3-or-later
grant in Bnyro's README because the repo has no standalone LICENSE file.
[Exact README](https://github.com/Bnyro/GermanProviders/blob/234e4021e7c20bb599848e91f67068b2ec004f07/README.md#license),
[original notice](licenses/bnyro-germanproviders-license-notice.md),
[GNU GPLv3 text](https://www.gnu.org/licenses/gpl-3.0.en.html).
Original author and corresponding source repository are preserved; the catalog
links to publisher-hosted packages rather than distributing copies or media.
The exact source revision is 234e4021e7c20bb599848e91f67068b2ec004f07;
publisher [build 48164766050](https://github.com/Bnyro/GermanProviders/actions/runs/48164766050)
succeeded and published commit 310368562561ee2cca474df40970d395d0f551e6.

| Candidate | Version | disposition |
|---|---:|---|
| ARD | 5 | official ARD catalogue and programme API, publicly listed live streams |
| C3TV | 5 | public MediaCCC conference recordings API |
| ZDF | 1 | official ZDF catalogue and player API, public web client token |

Production code and module/root build files reviewed; direct binary downloads
from the exact build commit match original Git blobs and publisher SHA-256
and byte counts. Each ZIP contains manifest.json and classes.dex, successful
CRC and matching class/name/version. No account credentials, region override,
DRM key extraction, or access restriction bypass identified. Existing ARD
hardcoded publicly listed live links use HTTP, without account credentials;
this is an inherited transport limitation. The ZDF public web client token's
provenance is documented in [MServer issue 1039](https://github.com/mediathekview/MServer/issues/1039).
No independent device playback, reproducible build or global availability
claim. New updates require review. The upstream force-pushes its builds branch;
commit-pinned links may cease to be available if upstream garbage-collects them;
normal reachability and hash guards remain in force.

The 19 other historical German identities remain excluded pending eligibility
and exact review. SpiegelTV search metadata includes access_level but does not
filter on it; keep withheld pending review of public vs restricted video access.
The existing three overlapping identities are unaffected.

Expected: 542 unique entries conditional on all existing approval gates and
post-publish verification. See original candidate register and production diff
for exclusions and actual release.
