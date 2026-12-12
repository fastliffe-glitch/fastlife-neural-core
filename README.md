# FASTLIFE NEURAL CORE

Open-source modular platform combining an agent orchestration runtime with an isolated model-research workflow.

> **Status: early integration.** The upstream projects remain separately pinned submodules. A supervised DeepSeek Harness headless runner and a non-invasive Heretic CLI preflight adapter now exist. No real model transformation or model-backed end-to-end run is claimed yet.

## Upstream projects

- [DeepSeek Harness](https://github.com/fastliffe-glitch/deepseek-harness) — orchestration base; reference branch: fastlife-code.
- [Heretic community-maintained repository](https://github.com/Vinay-Umrethe/heretic) — isolated model-research component; upstream default branch: master.

These repositories are inputs only. Never push to either upstream from this project.

## Architecture

- **Agent Engine:** supervised one-task runner around DeepSeek Harness headless mode, with JSON event parsing and explicit completion checks.
- **Model Gateway:** provider-neutral interface for local and hosted inference backends (including optional Ollama); planned.
- **Model Lab:** isolated Heretic boundary; currently only probes CLI availability. Model transformations remain disabled.
- **Safety & Policy:** explicit permissions, safe defaults, audit events and human approval for sensitive actions.
- **Observability:** truthful agent/job state, logs, versions and test results. Never fabricate activity.

## Current implementation

- Upstream commits are pinned and verified by CI.
- The Agent Engine wrapper uses workspace-write permission mode, approval-policy ask, no extra directory grants, no shell, and a timeout.
- The Heretic adapter only invokes the CLI help command. It never loads weights, downloads datasets, uses a GPU or starts a transformation.
- Adapter unit tests run in CI using deterministic fake executables.
- A real Harness build and model-backed end-to-end test remain pending.

## Development

See docs/UPSTREAM_INTEGRATION_FINDINGS.md, docs/ARCHITECTURE.md, docs/INTEGRATION_PLAN.md and docs/LICENSING.md.

Install each Python adapter only in the environment where its host runtime is configured. Do not commit credentials, model weights, datasets, caches or generated artifacts.

## Licence

This repository contains components with different licences. Read docs/LICENSING.md and THIRD_PARTY_NOTICES.md before copying, modifying, redistributing or deploying any component. There is intentionally no blanket licence claim for all upstream code.
