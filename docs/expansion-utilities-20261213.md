# Newly discovered plugins: targeted admission — 2026-12-13 (PKT)

Locked production baseline: builds `333ce980d3fc2dcb24cebcd9db18a00f99ac80b2`,
542 identities. Scope: candidates identified in the December 13 discovery
checkpoint in [PLUGIN_FUNCTIONALITY.md](PLUGIN_FUNCTIONALITY.md). This
admission uses the existing exact-package approval, read-only candidate CI,
guarded production publication and independent post-publication audit. No
existing identity may be removed or modified by this source registration.

## RandomEpisode — admit exact v1 only

Review date is December 12 UTC (December 13 PKT), consistent with the
existing approval gate comparing against the CI runner date.

- [Source commit](https://github.com/ahandro1/cloudstream-random-episode-plugin/tree/70587ac97bf676ff1c3879abbe651209202d0ca6);
  [GPL-3.0 license](https://github.com/ahandro1/cloudstream-random-episode-plugin/blob/70587ac97bf676ff1c3879abbe651209202d0ca6/LICENSE),
  identical to [retained GPL text](licenses/GPL-3.0.txt). Author and original
  corresponding source repository are preserved in catalog metadata.
- [Publisher CI run 47909120850](https://github.com/ahandro1/cloudstream-random-episode-plugin/actions/runs/47909120850)
  succeeded at the exact source commit. [Committed manifest](https://github.com/ahandro1/cloudstream-random-episode-plugin/blob/c67da8e932f6782b75d289e81ac194a1c4bd01e4/plugins.json)
  and [build commit](https://github.com/ahandro1/cloudstream-random-episode-plugin/commit/c67da8e932f6782b75d289e81ac194a1c4bd01e4)
  link the package to that source. Exact immutable package bytes match publisher
  index SHA-256, byte length and Git blob ID. ZIP CRC verified; archive contains
  manifest and DEX only; manifest names RandomEpisode v1, class
  com.randomepisode.RandomEpisodePlugin.
- Reviewed all six production Kotlin files, Android manifest, module and root
  build files and publisher workflow. Utility adds random episode buttons, reads
  episode list fields by reflection, invokes the normal host episode-play event,
  and saves a TV layout preference. No network access, credentials, new media
  source or content restriction bypass identified in its production Kotlin.
- Compatibility limitations: uses private host view-model fields, resource names,
  fragment lifecycle and TV view hierarchy; a host update can break it. Unload
  unhooks lifecycle listeners but existing page UI modifications can remain
  until recreation. Publisher builds against pre-release stubs and mutable
  Gradle plugin snapshot; exact source-to-build claim is publisher CI evidence,
  not independently reproducible compilation. No Android execution was
  performed; upstream status 1 is preserved, not independently certified.
- Narrow allowlist, exact immutable pin and approval only. No linked catalog
  inclusion or automatic upgrade policy. Upstream force-pushes its builds branch,
  so continued pin availability is monitored through existing integrity gates.

## Other discovery dispositions

| Candidate | Version / count | Disposition and evidence |
| --- | --- | --- |
| CloudSync | 3 | Hold. GPL-3.0, package digest, size and archive CRC passed previously. [Config.kt at exact source](https://github.com/ahandro1/cloudsync-plugin/blob/d72d7324544b1eade940b6b3d139c0bd3fbafe9a/CloudSync/src/main/kotlin/com/cloudsync/Config.kt#L28-L38) stores access/refresh tokens in ordinary SharedPreferences; lines 83–84 also store AniList tokens. Confidentiality within a shared plugin host, app scope and sync/recovery safety need separate qualification with disposable data and accounts. No claim of malicious behavior. |
| DeviceSync | 31 | Hold. GPL-3.0, package digest, size and archive CRC passed previously. [GitHubAuth.kt](https://github.com/errorcode26/DeviceSync/blob/ee6e6264e02926e35e845a5fe6b65381d45a5f05/DeviceSync/src/main/kotlin/com/devicesync/GitHubAuth.kt#L88-L104) requests broad repo scope for device flow. [SyncEngine.kt](https://github.com/errorcode26/DeviceSync/blob/ee6e6264e02926e35e845a5fe6b65381d45a5f05/DeviceSync/src/main/kotlin/com/devicesync/SyncEngine.kt#L383-L389) sends bearer headers over LAN HTTP. [SyncServer.kt](https://github.com/errorcode26/DeviceSync/blob/ee6e6264e02926e35e845a5fe6b65381d45a5f05/DeviceSync/src/main/kotlin/com/devicesync/SyncServer.kt#L285-L322) can install a peer-supplied package after comparing its bytes to peer-supplied hash, not a separately approved publisher fingerprint. Higher-risk authenticated sync and peer installation paths require security qualification. |
| dcext | 28 | Hold; no verified source/license for published binaries, including PeerTube, Wayback Machine and Source Health; some names overlap. |
| Live Hub | 5 | Hold; no verified license in inspected source tree. |
| YT-CS3 | 1 | Existing identity YouTube v15 supersedes candidate v7; no replacement. |
| CHZZK | Source repository | Hold; source license not verified. |

Expected release delta: +1 (543 total), conditional on unchanged existing
gates, full CI and post-publication comparison. Functional runtime tests remain
separate from package integrity; **do not represent the utility as tested on an
Android device**.
