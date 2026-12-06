# Folder naming — proposed migration, not implemented

**Recommendation for v1.1: change the display name to Stock Volatility Lab and retain `optiver-realized-volatility/` as the stable technical path.** This avoids an unnecessary deployment change while making the actual Plotly daily-price source explicit. No rename, redirect, import shim or Streamlit setting is changed in this update.

## What currently depends on the path

- Forecast entrypoint: `optiver-realized-volatility/forecast_app.py`; published source branch: `main`. The lead supplied the [live dashboard URL](https://xvbzr4uzzp8.streamlit.app/). Private deployment settings have not been inspected.
- The app resolves its default bundle relative to `__file__`: `research/forecast-D008/results/`. Merely moving the entrypoint would change that lookup. A wrapper that changes imports without auditing this behavior is unsafe.
- Project requirements, local launch commands, CI working directory/cache paths and relative README links use the existing directory.
- Frozen research, evidence ledgers, human decisions and existing GitHub links use `optiver-realized-volatility/research/`. GitHub does not provide general file-path redirects for renamed folders. A Git history rename alone does not preserve branch-based links.
- The original Optiver foundation and `app.py` are historical records, distinct from the daily forecasting dashboard.

## If a technical rename is approved later

1. **Inventory before editing.** Record the actual Streamlit repository, branch, entrypoint, Python version and deployed commit from the owner's settings. Record bundle hashes, current app behavior, branch/tag/commit links, relative imports and every CI/doc path. Do not infer deployed configuration from the public URL. Preserve `research-d001-d006-freeze` and its commit unchanged.
2. **Use a new migration branch and separate staging app.** A possible new runtime folder is `stock-volatility-lab/`. Keep the entire existing research tree and evidence at their current paths; do not move the frozen foundation. If the runtime is moved, explicitly resolve its bundle from that preserved tree. Audit Python imports and requirements discovery; a hyphenated folder is not a normal Python package name.
3. **Retain the old deployment entrypoint.** Design and test a compatibility launcher at `optiver-realized-volatility/forecast_app.py` before moving runtime files. It must resolve imports, bundle paths, caching and Streamlit page configuration correctly from both launch locations. Keep old README/research links valid; add pointers at legacy runtime paths where feasible. Do not assume a symlink or untested `runpy` wrapper is sufficient.
4. **Verify without changing research.** Compare saved artifacts byte-for-byte; test both entrypoints from repository root and project directories in a fresh install. Check every local link and pinned GitHub link, CI, desktop/mobile controls and the staging app. Verify the actual live URL on Safari separately. No model refit or reserved-period read is necessary.
5. **Review before any production change.** Present the migration diff and staging evidence for approval. The safest first deployment can continue using the old compatibility entrypoint. Any switch of the existing Streamlit app's configured path is a separately approved owner action. Do not delete/recreate the production app or promise uninterrupted migration without testing the hosting behavior.
6. **Rollback.** Retain the previous deployed commit and original entrypoint. If a later approved switch fails, restore that commit/path using the recorded settings. Keep compatibility paths indefinitely unless a separately approved deprecation addresses outstanding links.

Commit-pinned historical links continue to identify the old files as long as their commits remain available. Branch-based links require the legacy paths to remain. This is why retaining the existing folder is preferable for the current presentation release.
