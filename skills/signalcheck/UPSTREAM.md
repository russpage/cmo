# Upstream provenance

- Source repository: https://github.com/russpage/signalcheck
- Source commit: 91d59d437326e7b6968fbe62c529c7220194b04a
- Source path: `skills/signalcheck/`
- Import date: 2026-12-23
- License: MIT; retained verbatim in `LICENSE`.

The 48 files under the source path are copied without content changes. CMO adds this folder's README, provenance, description review and repository-level test workflow. The standalone repository's installer, plugin manifests, issue templates, authoring helper skill and scheduling template are not part of this portable copy; use the source distribution for those.

To update, inspect a pinned upstream revision, preserve any local changes and private site profiles, copy the complete portable skill together, and rerun its unit tests and local browser fixtures. Review CMO's descriptions against the resulting capabilities. Do not overwrite the CMO README or import upstream repository workflows without adapting their paths and permissions.

## Import validation

- All 48 upstream portable files match their original Git blob identities.
- CMO entry-point links, JSON/YAML and skill frontmatter passed local validation.
- All 112 unit tests passed locally.
- Local Chromium fixtures could not be rerun: the browser download was blocked and the system Chromium launcher had no installed binary.
- Upstream CI passed for the exact imported revision, including its Chromium fixture steps: https://github.com/russpage/signalcheck/actions/runs/38324191370
- CMO's added `.github/workflows/signalcheck.yml` runs unit tests and Chromium fixtures against local synthetic sites only. A workflow definition is not itself proof of a completed CMO run.
