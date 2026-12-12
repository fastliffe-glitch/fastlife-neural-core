# FASTLIFE NEURAL CORE

Open-source modular platform combining an agent orchestration runtime with an isolated model-research workflow.

> **Status: bootstrap / architecture scaffold.** This repository does not yet contain a merged copy of either upstream project, nor does it claim a working Heretic execution pipeline. Integrations will be added only after source, dependency, licence and test audits.

## Upstream projects

- [DeepSeek Harness](https://github.com/fastliffe-glitch/deepseek-harness) — intended orchestration base; reference branch: `fastlife-code`.
- [Heretic community-maintained repository](https://github.com/Vinay-Umrethe/heretic) — isolated model-research component; upstream default branch: `master`.

These repositories are inputs only. Never push to either upstream from this project.

## Architecture

- **Agent Engine:** orchestration and plugin runtime based on DeepSeek Harness.
- **Model Gateway:** provider-neutral interface for local and hosted inference backends (including optional Ollama).
- **Model Lab:** isolated adapter around Heretic; model transformation is opt-in and separately evaluated.
- **Safety & Policy:** explicit permissions, safe defaults, audit events and human approval for sensitive actions.
- **Observability:** truthful agent/job state, logs, versions and test results. Never fabricate activity.

## Current phase

1. Record provenance and licence boundaries.
2. Define stable API contracts between the agent runtime and model lab.
3. Build isolated adapters and contract tests.
4. Import upstream code only after compatibility, security and licence review.
5. Add CI and reproducible setup instructions.

## Licence

This repository contains components with different licences. Read [docs/LICENSING.md](docs/LICENSING.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) before copying, modifying, redistributing or deploying any component. There is intentionally no blanket licence claim for all upstream code.

## Safety

Read [SECURITY.md](SECURITY.md). Heretic's upstream default configuration is designed for refusal suppression; FASTLIFE NEURAL CORE will not enable that behavior by default. Every model transformation must be explicitly configured, isolated and evaluated.

## Development

The initial project scaffold is documentation and interface planning only. No model weights, API keys, credentials or generated model artifacts belong in Git.
