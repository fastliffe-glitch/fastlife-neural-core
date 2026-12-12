# Agent Engine adapter — supervised headless runner

This adapter uses the pinned DeepSeek Harness headless profile as a one-task process boundary.

## Usage

Install the adapter in the environment where the pinned Harness CLI has already been built and configured:

    python -m pip install -e services/agent-engine
    fastlife-agent --workspace /path/to/dedicated-worktree --task "Review the code and run the relevant tests"

The runner invokes the documented headless profile with workspace-write permissions, approval-policy ask and JSON events. The task is sent through standard input. The process runs in the selected workspace, without extra writable directories, shell interpolation, or automatic approval. A run is marked completed only when the process exits with code 0 and the JSON stream contains a final event whose reason is completed.

## Operational constraints

- Use a dedicated, disposable Git worktree; do not point the runner at a personal home directory.
- Configure provider credentials in the host environment, never in Git or task text.
- The headless profile is one task per process; it is not a persistent multi-agent server.
- The profile has no live approval-response channel. Calls requiring approval may fail rather than being approved automatically.
- The adapter enforces a task-size limit, a wall-clock timeout and an 8 MiB event-stream limit.
- This wrapper is tested with a deterministic fake CLI. A real Harness build and model-backed end-to-end run are still pending.

The upstream CLI requires the monorepo's supported Node/pnpm runtime and a built workspace; this repository does not pretend that the submodule alone is a ready-to-run binary.
