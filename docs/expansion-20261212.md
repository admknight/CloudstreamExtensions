# Historical expansion revalidation — 2026-12-12

PR #507 was an audit/draft, not an approved release. Revalidated its 237
candidate rows (234 unique identities), deduplicated by case-insensitive
internal name, against the historical 547-entry catalog and the current 535-entry
production baseline `60bc50d0efef1c1f53ed5b72278dd8dda2853cb0`.
No historical incremental candidate was already present in the current baseline.
The [candidate register](expansion-20261212-register.json) records source-level
screening and individual metadata dispositions. Cartoony's original hashed
index is no longer current; the canonical index was recovered.

## Exact reviewed additions

| Identity | Beta version | Bytes | Source revision | Publisher CI run |
|---|---:|---:|---|---|
| FranceTV | 47 | 23873 | b3ec146521f90252a58d7ecc7371f788ca93529b | 39829908156 |
| Novo19 | 50 | 23238 | b2e313afbf02f4ea94a26e12301d898e5ecc7d04 | 39834035885 |
| T18 | 55 | 22791 | 1b751d47eca3c713a9f8294e717dc65bcf0a6624 | 39838638698 |
| TV5MONDEPlus | 49 | 23323 | 0291132159785e380b4d58f940b2508222391b9c | 39833302693 |

The [upstream MIT notice](licenses/aslafy-z-cloudstream-plugins-MIT.txt) is
preserved. The respective source revisions, production Kotlin files, module
build configurations and publisher release CI were reviewed. All seven
incremental replay release packages were downloaded and matched their declared
sizes and SHA-256; their ZIP archives passed CRC checks. The four admitted
modules use public or anonymous broadcaster endpoints and ordinary playback
authorization; no credential collection, geographic override or DRM bypass was
observed. The review does not establish device playback, independent
reproducible builds, broadcaster consent for any particular viewing context, or
availability in every country. Upstream Beta status is preserved. The catalog
links to upstream binaries; it does not host broadcaster media.

The three additional MIT-licensed replay plugins (M6Plus, RMCPlus, TF1Plus) are
not admitted: separate account credential, session and relay security review is
needed. ARTE overlaps the existing Arte identity; the working entry is retained.

Only the exact stable index, narrowly scoped versioned release URL patterns,
matching module names, HTTPS release redirect hosts, and declared size/hash are
accepted by the replay transport. Release assets are not assumed immutable.
Four explicit binary approvals pin URL, identity, version, size and digest; a
new binary requires further approval. No other repository is newly approved.

## Release criteria

Expected catalog: 539 identities, including the four new candidates. Actual
publication requires successful read-only CI with all 535 existing identities
retained, successful guarded production publication, and independently verified
published hashes. The register records eligibility and exclusions, not a claim
of successful deployment. All other historical candidates (230 unique
identities, including three excluded replay modules) remain withheld pending
the recorded evidence or because of redistribution restrictions.
