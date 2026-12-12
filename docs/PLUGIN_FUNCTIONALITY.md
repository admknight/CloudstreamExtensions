# Plugin functionality qualification

**Coverage is not playback verification.** The coverage workflow is read-only.
It inventories every selected package by identity, version, SHA-256 and
published catalog commit, checks provenance consistency, and records advisory
local source observations. It does not install or execute packages, authorize
publication, retire plugins, or change production.

Use the existing integrity workflow for downloading and independently hashing
packages; the existing custom-provider monitor checks website availability.
Neither proves media playback. A declared upstream status is not a test.

## Runtime qualification for an authorized, security-reviewed provider

Use an isolated official CloudStream Android test environment with disposable
app data, no personal credentials or production write tokens. Pin the exact
approved package digest and client version. Allow only necessary approved
network destinations; do not bypass authentication, DRM, regional or other
access restrictions. Use an authorized public-domain, open-license or
owner-authorized test item, with an ordinary authorized access method.

1. Confirm installation, loading and provider registration.
2. Exercise the supported home/browse and/or search feature using a known fixture.
3. Open the expected content details and episode, if applicable.
4. Confirm that the link callback emits a usable authorized media link; a
   boolean success alone is insufficient.
5. Open in the normal player and confirm decoded video/audio for at least 30
   seconds (or complete playback of a shorter fixture). Record actual duration,
   errors, run reference and device/client information.
6. For utility extensions, instead exercise the stated features using synthetic
   data and disposable accounts where needed; avoid any real watch history or
   credentials. Verify effects and restart behavior.

Record identity, exact package SHA-256/version, client build, timestamp,
region/network environment, fixture reference and rights basis, each applicable
stage, and redacted logs or other test evidence. Distinguish PASS, FAIL,
RESTRICTED, NOT_APPLICABLE and NOT_TESTED by stage. Expire the result on a
package/client change; preserve historical results. Do not promote a result from
an HTTP probe, asserted status or a static code scan. Review any failed result
before deciding whether to repair or retire it under the existing gates.

The initial coverage report intentionally labels all packages NOT_TESTED.
It does not run an Android emulator or ingest runtime observations yet.

## Discovery checkpoint (2026-12-13 PKT)

Baseline: builds commit `333ce980d3fc2dcb24cebcd9db18a00f99ac80b2`.
542 published packages; 36 source indexes responsive in the merge report,
25 with selected provenance. Search additional repositories and compare
identities, not just repository names. No additions are approved here.

| Candidate | Discovery and disposition |
| --- | --- |
| [RandomEpisode](https://github.com/ahandro1/cloudstream-random-episode-plugin) | GPL-3.0; v1, new identity. Source includes private-field reflection and lifecycle hooks; compatibility and build provenance review required. |
| [CloudSync](https://github.com/ahandro1/cloudsync-plugin) | GPL-3.0; v3, new identity. GitHub app/device flow and AniList data sync; review credentials, scopes, privacy, exact build provenance and sandboxed functionality. Manifest also links RandomEpisode, so count it only once. |
| [DeviceSync](https://github.com/errorcode26/DeviceSync) | GPL-3.0; v31, new identity. Credential handling, private GitHub storage, LAN transfer of raw plugins and remote data reset require a separate security review. |
| [dcext](https://github.com/dcenhance/dcext) | 28 manifest entries, including PeerTube, Wayback Machine, Source Health, Netzkino and CSM. No governing source license or Kotlin source found in the inspected main tree; do not incorporate binaries. YouTube identity overlaps existing catalog. |
| [Live Hub](https://github.com/sika200581/cloudstream-live-hub) | Five manifest entries; no verified license in inspected tree. Do not integrate. |
| [CHZZK](https://github.com/ouor/cloudstream-chzzk) | Source present, no verified license. Do not integrate. |
| [YT-CS3](https://github.com/dwaraa/YT-CS3) | GPL-3.0; YouTube v7 already overlaps our YouTube identity v15. Do not overwrite based on a new repo alone. |

Software licensing and a successful checksum do not establish content rights,
security or runtime compatibility. Review only lawfully authorized functions
and fixtures. Preserve existing production plugins pending evidence.
