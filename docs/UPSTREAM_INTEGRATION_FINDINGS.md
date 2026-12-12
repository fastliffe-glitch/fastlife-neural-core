# Upstream integration findings

Audit snapshot: 2026-12-12. Upstream code is pinned as Git submodules; this document records what was inspected, not a full security audit.

## DeepSeek Harness

- The root package is a private pnpm monorepo at version 0.2.3-alpha.4, with Node engine ^24.22.3 || >=26.13.1 and pnpm 11.28.5.
- The CLI package apps/cli is a workspace package with a large set of internal workspace dependencies. It is not a standalone npm package that can be copied into this repository in isolation.
- The source includes a documented packages/bundle/headless profile. It runs one task per process, emits newline-delimited JSON events with --json, and exits after the task. This is a suitable first integration boundary rather than embedding the desktop UI.
- The headless documentation describes --permission-mode workspace-write and --approval-policy ask|never; it also states there is no live approval-response channel. FASTLIFE uses ask, never never, and treats any uncompleted final event as failure.
- The wrapper grants no extra directories. Run it only in a dedicated worktree and configure credentials outside Git.
- Upstream SAFETY.md describes the project as experimental/developer-preview and warns about model-generated code execution, plugins, and access to host resources. This is not a security certification.

## Heretic

- The inspected project version is 2.2.0.dev0, Python >=3.11, licensed AGPL-3.0-or-later in pyproject.toml.
- The console entry point is heretic = heretic.main:main; it is an interactive CLI, not a stable worker API.
- Its README states that the default configuration performs refusal suppression. The default TOML selects scorers/modifiers, references Hugging Face datasets and sets enable_shell = false. The setting exists because enabling it grants full system access to the Heretic session.
- The dependency set includes PyTorch, Transformers, Accelerate, bitsandbytes, datasets, Optuna, PEFT and lm-eval. Real execution can require substantial compute, storage and model downloads.
- FASTLIFE currently provides only a non-invasive CLI preflight probe. It does not launch a transformation or download a model.

## Integration decision

1. Keep both upstream projects as separately pinned submodules.
2. Use Harness headless as the first supervised orchestration interface.
3. Keep Heretic isolated as a later opt-in model-lab worker, not a tool callable by ordinary agents.
4. Require reviewed non-default configurations, resource quotas, no shell, artifact provenance and evaluation before any real transformation is enabled.
5. Keep the two upstream licence boundaries visible; do not apply a blanket MIT licence to Heretic-derived code.
