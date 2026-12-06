# Project 001 — safe-merge review

**Review snapshot:** 2026-12-06. [Draft PR #1](https://github.com/patelkavitarepo/Data-analytics-portfolio/pull/1), head `05eb5058a8ecde3a1aeb95e004e44c42ebe708e6`, reviewed against `main` at `2784a8b9da3f81cfc0ec09a4522ce07ac028cd5d`.

**Conclusion:** do not merge the current branch unchanged. Resolve two documentation conflicts and review its repository-wide integration assumptions before preparing a tested merge candidate. This is a read-only review; PR #1 and its branch were not modified, rebased, merged or deployed.

## What was verified

- GitHub reports PR #1 open, draft and not mergeable. It contains two commits and 24 changed files relative to its original merge base.
- A `git merge-tree --write-tree` simulation against current `main` reported **README.md (add/add)** and **Read me.md (content)** conflicts. This command wrote temporary Git objects, not a working-tree merge or commit. It found no other textual conflicts; that does not establish runtime compatibility.
- The [existing PR CI run](https://github.com/patelkavitarepo/Data-analytics-portfolio/actions/runs/42706341348) completed successfully for the existing head. This is historical branch evidence, not a test of an updated merge candidate. The branch's validation record distinguishes its original 14-test run from the later 16-test deployment-preparation run.
- The project adds its own app, SQLite store/analytics, source provenance, bundled CSV, tests and CI, plus seven integration files outside the app directory: a workflow, root README, legacy Read me, requirements, pytest configuration, Streamlit configuration and a root ignore file. The integration risks are expanded below.

## Required integration decisions and changes

| Area | Observed issue or risk | Required before a safe merge |
| --- | --- | --- |
| Homepage conflicts | PR #1's older homepage lists only Project 001; current `main` presents Projects 002/006 and links Project 001's actual branch. | Preserve the current portfolio content and add/update Project 001's row to its eventual `main` path. Preserve the legacy Read me pointer. Do not replace either file with the old branch version. |
| Root `requirements.txt` | The proposed file delegates only to `stock-market-dashboard/requirements.txt`; it is not a portfolio-wide dependency specification. Project 006 pins Streamlit 1.45.1, while Projects 001/002 require at least 1.50. | Prefer project-local dependency files and isolated environments. Do not combine all projects into one dependency set. Decide whether the root delegator is needed at all, review Codespaces' root install hook, and verify dependency discovery for each app without changing the existing deployments. |
| Root `.streamlit/config.toml` | PR #1 introduces a dark root theme. Project 002 currently has its own light project configuration. | Keep app-specific configuration isolated; review root defaults and any keys not overridden locally. Test actual launch modes and separate staging deployments. Do not copy the old theme into other projects or change production settings to resolve a merge. |
| Root `pytest.ini` | It restricts default discovery to `stock-market-dashboard/tests` and sets a single project's import path. Project 002 has its own pytest.ini; Project 006 does not. | Avoid making repository-root `pytest` silently skip other projects. Prefer project-local configuration and explicit per-project CI working directories; review changed tests that currently assert root/project config equality and root requirement delegation. |
| Ignore rules | A new root `.gitignore` excludes virtual environments, caches, SQLite and work directories. | Check intended scope and existing per-project protections; retain raw-data/credential exclusions and do not accidentally ignore a future intended artifact. |
| Workflow | PR #1 adds `.github/workflows/stock-dashboard.yml`, running Python 3.11/3.12 tests on every push/PR. | Preserve existing workflows; ensure the new job installs/runs only Project 001's dependencies/tests. Verify the updated merge candidate across projects in separate jobs/environments. Review path filters as an implementation choice, not a reason to weaken checks. |
| Source and public claims | Bundled source is historical Plotly data; corporate-action adjustment status and redistribution rights are not independently established. | Retain provenance/checksums and price-versus-total-return limitations. Do not label the app live market data, claim deployment/Safari checks not performed, or imply permission beyond the documented source terms. |

Streamlit's [dependency documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies) gives entrypoint-directory dependency files precedence over root files. Its [current hosting limitations](https://docs.streamlit.io/deploy/streamlit-community-cloud/status) describe root initialization and project-level configuration overrides. The [file-organization page](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization) also describes root configuration. Because the guidance and behavior can differ by version/launch mode, verify the installed and hosted versions rather than assume the root files are harmless or will always override project files. No actual cross-app breakage is claimed from static review alone.

## Evidence needed from a later merge candidate

1. Prepare an isolated integration branch from current `main`; incorporate Project 001 and explicitly resolve the README conflicts. Show the complete resulting diff before changing PR #1 or its branch. This documentation task does not authorize that implementation.
2. Verify all Project 002 app/model/configuration/bundle blobs and frozen research remain unchanged, with no reserved-period reads or retraining. Check Project 006's synthetic-only publication stays isolated.
3. Run Project 001's Python 3.11/3.12 checks and a fresh runtime-only installation. Recheck CSV provenance/hash, idempotent SQLite bootstrap, unrelated-working-directory launch, controls, downloads and mobile layout using its existing approved historical bundle. Generated SQLite stays untracked.
4. Run the existing Project 002 and Project 006 regression suites in their own environments against the integration candidate. This is compatibility testing, not new empirical research. Record actual outputs and warnings; historical green checks alone are insufficient.
5. Verify theme and dependency discovery using separate staging apps or equivalent isolated launch checks. Record production deployment branches/entrypoints privately with the owner; do not change them. No production restart, path switch or replacement app is required for this review.
6. Update Project 001's deployment documentation and homepage links only to reflect the resulting approved state. Keep its existing branch/entrypoint available until the owner decides whether any deployment should move.
7. Obtain explicit owner approval of the resulting tested PR before merging. Do not merge or close PR #1 as part of this cleanup.

**Not performed here:** conflict resolution, dependency installation, Project 001 test reruns, new deployment checks or source-data reads. The review establishes integration work required; it does not certify a future candidate as safe.
