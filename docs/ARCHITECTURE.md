# Architecture

## Design goals
- Keep orchestration and model transformation independently deployable.
- Preserve upstream provenance and licence boundaries.
- Make runtime state observable and truthful.
- Default to no autonomous external side effects.
- Support iPhone/Safari as a control surface; the phone is not the model host.

## Components
- **Agent Engine:** DeepSeek Harness-derived orchestration, sessions, plugins and events.
- **Model Gateway:** provider-neutral inference interface; optional Ollama and hosted APIs.
- **Model Lab:** isolated Heretic worker; transformations are opt-in and evaluated.
- **Safety & Policy:** explicit permissions, human approvals, audit events and resource limits.
- **Observability:** real agent/job state, logs, versions and test results. Unknown state is never shown as running.

## Data flow
1. User request enters the API gateway.
2. Policy checks identity, scope and permissions.
3. Agent Engine routes inference through Model Gateway.
4. A model-research request creates a separate Model Lab job.
5. The adapter records input revision, config hash, tool version and output digest.
6. Baseline and transformed models are evaluated.
7. Promotion requires explicit approval and a rollback reference.

## Deployment boundaries
- Agent Engine and Model Gateway may initially share a deployment.
- Heretic runs in its own constrained worker/container.
- Model weights/artifacts stay in external storage; Git stores manifests and checksums only.
- No paid infrastructure is enabled without explicit owner approval.
