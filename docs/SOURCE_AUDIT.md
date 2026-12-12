# Source audit — initial findings

Snapshot: 2026-12-12. This is a preliminary document-based audit, not a complete code/security audit.

## DeepSeek Harness

Source: https://github.com/fastliffe-glitch/deepseek-harness  
Reference: `fastlife-code`  
Pinned commit: `4a1bba5692b8a58fa39364825ff84273433bf68b`

Observed from upstream `package.json`:
- Package version: `0.2.3-alpha.4`.
- Root package declares MIT.
- Package manager: pnpm 11.28.5.
- Node engine: `^24.22.3 || >=26.13.1`.
- Monorepo workspaces include runtime, plugins, apps and native packages.
- Test/build surface is substantial; importing only the root package is not sufficient.

Observed from upstream `SAFETY.md`:
- The project identifies itself as experimental developer-preview software and says it has not undergone a security audit.
- It can execute model-generated code/commands, load third-party plugins and access resources made available to it, including network, processes, credentials and files.
- Sandboxing and approval prompts reduce risk but do not guarantee isolation.

Integration decision:
- Run with least privilege in a disposable/isolated environment.
- Review plugin permissions and command execution before enabling.
- Do not expose secrets or host files to the runtime by default.
- Require explicit approvals for consequential actions.
- Re-run upstream and FASTLIFE tests against the exact pinned commit before release.

## Heretic

Source: https://github.com/Vinay-Umrethe/heretic  
Reference: `master`  
Pinned commit: `ef05db7d05238808b1e84ef3436b9d049b1afec0`

Observed from upstream `pyproject.toml` and README:
- Package: `heretic-llm`, version `2.2.0.dev0`.
- Python requirement: >= 3.11.
- Core stack includes PyTorch, Transformers, Accelerate, bitsandbytes, datasets, Optuna, PEFT and Hugging Face tooling.
- PyTorch and torchvision versions are deliberately unspecified in project metadata; a reproducible hardware-specific lock is needed.
- The tool performs model-weight transformations and may require substantial RAM/VRAM, storage and compute. It is not an iPhone-native workload.
- The upstream README describes refusal suppression as its default behavior.
- The default config includes a refusal-rate scorer and a KL-divergence scorer, and uses an ARA modifier.
- The default config has `enable_shell = false`; keep it disabled. Do not enable interactive shell access in a worker.

Licence metadata needs clarification:
- GitHub repository metadata reports AGPL-3.0.
- The checked-in `pyproject.toml` declares AGPL-3.0-or-later.
- The checked-in licence text is the GNU AGPL version 3 text.
- Preserve the exact upstream files and do not independently relicense Heretic. Resolve this metadata discrepancy with the maintainers or qualified counsel before a release that redistributes it.

Integration decision:
- Keep Heretic in a separate submodule and isolated worker.
- Do not use the upstream refusal-suppression default as the FASTLIFE product default.
- Require an explicit reviewed configuration, baseline evaluation, output evaluation and human approval.
- Do not commit model weights or datasets.

## Audit limitations

This review covered repository metadata, selected manifest/configuration files and the upstream safety notice. It did not inspect every source file, transitive dependency, native binary, build script, plugin or workflow. No claim of security certification or runtime compatibility is made.
