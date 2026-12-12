# Roadmap

## Bootstrap
- [x] Confirm public destination repository.
- [x] Record upstream repositories and initial licence metadata.
- [x] Create architecture scaffold branch.
- [x] Pin exact upstream commits and verify pins in CI.
- [x] Inspect primary package manifests, safety notes and Heretic configuration.

## Foundation
- [x] Supervised Harness headless runner adapter.
- [x] Heretic CLI preflight adapter (no model execution).
- [x] Unit tests for both adapter boundaries.
- [x] CI for pin verification and adapter unit tests.
- [ ] Model Gateway interface and provider adapters.
- [ ] Unified policy/audit event schema and persistent job store.

## Integration
- [ ] Build and verify the pinned Harness CLI in a reproducible environment.
- [ ] Real model-backed Harness end-to-end test.
- [ ] Heretic isolated worker with reviewed non-default configuration.
- [ ] Small-model Heretic integration test with resource quotas.
- [ ] Evaluation, promotion and rollback workflow.

## Release
- [ ] SBOM and dependency licence report.
- [ ] Security review and threat model.
- [ ] iPhone/Safari control panel documentation.
- [ ] Release checklist and provenance manifest.

A milestone is complete only when evidence (commit, test run or review) is linked.
