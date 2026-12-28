# Waiting period and undo for trusted updates

## Waiting period

Publishers in `trusted_upstream_policy.json` can update plugins that are already in the catalog without a manual review. Each new version first waits 48 hours (`waitingHours`, minimum 24).

- The clock starts when the daily build first sees the version. It is stored in `upgrade-waiting.json` on the `builds` branch.
- Every version has its own clock. The build publishes the newest version that has finished waiting, even when the publisher already has a newer one, so a plugin updated every day stays about two days behind instead of getting stuck.
- An older version is fetched from the publisher commit where the build first saw it, and its listing and SHA-256 must match what was recorded. If that file is gone, the version is skipped.
- A version is dropped when the publisher goes back to a lower version or changes its file. A version that was replaced because it was faulty can still be published if nobody withdraws it. Use the undo below for that.
- The catalog is built once a day, so a version usually goes live two to three days after release.
- One build releases at most 75 of these updates. The rest follow in the next build.
- The build summary lists every update that is waiting.

Updates approved by hand in `trusted_binary_approvals.json` do not wait.

## Undo an update

1. Open **Actions → Undo Plugin Update → Run workflow**.
2. Enter the plugin's internal name (separate several with commas) and a reason.

The workflow finds the last lower version in the `builds` history, checks its file again, records it in `plugin_rollbacks.json`, and starts a catalog build. The undone version stays blocked. A newer version can still arrive after its own waiting period. To allow the undone version again, delete its record.

**Limits**

- CloudStream only installs a higher version number. New installs get the restored version, but devices that already updated keep the undone one until a newer version is published or the user reinstalls the plugin.
- If a publisher can no longer be trusted, also remove it from `trusted_upstream_policy.json`. Undo only affects the plugins you name.
