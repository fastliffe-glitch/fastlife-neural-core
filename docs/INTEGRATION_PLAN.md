# Integration plan

## Phase 0 — provenance and safety
- Record exact upstream repositories and licence boundaries.
- Keep upstream repositories read-only.
- Define API contracts before importing code.

## Phase 1 — source audit
- Resolve exact DeepSeek Harness commit from `fastlife-code`.
- Inspect package manifests, build scripts, plugins, runtime permissions and safety notice.
- Resolve exact Heretic commit from `master`.
- Inspect Python dependencies, model-loading behavior, subprocess use, network access and default config.
- Generate SBOM and dependency/licence report.
- Do not copy model weights, secrets, caches or generated binaries.

## Phase 2 — contracts
- Implement provider-neutral model gateway interfaces.
- Implement Model Lab job manifest and status schema.
- Add contract tests with mocked workers.
- Define timeout, cancellation, retry and artifact retention behavior.

## Phase 3 — isolated adapter
- Package Heretic as an independent worker, preserving its upstream licence.
- Do not enable refusal-suppression defaults by default.
- Require explicit operator approval for transformations.
- Run baseline and post-transformation evaluations.

## Phase 4 — Harness integration
- Integrate the Agent Engine in a dedicated local directory or pinned submodule after review.
- Keep FASTLIFE-specific changes here.
- Never rewrite upstream history or push changes upstream.
- Add compatibility tests against pinned commits.

## Phase 5 — release
- CI, security scanning, SBOM, reproducible setup and licence review.
- Verify all displayed runtime statuses come from real process/event data.
- Publish only after tests pass and licence boundaries are reviewed.

## Source pinning
Every imported component needs repository URL, exact commit SHA, retrieval date, local path, licence identifier and local patch list. Branch names alone are not reproducible pins.
