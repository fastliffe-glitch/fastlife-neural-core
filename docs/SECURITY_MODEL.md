# Security model

## Trust boundaries
- Browser/mobile UI: untrusted client.
- API gateway: authenticated entry point.
- Agent Engine: privileged orchestration process.
- Plugins/tools: separate capabilities; least privilege.
- Model Lab worker: isolated, resource-constrained process.
- Model artifacts: untrusted until validated.

## Required controls
- Store tokens only in deployment secret stores or local secret managers.
- Never print secrets into logs, chat, test output or Git.
- Authenticate non-local API requests and use TLS.
- Apply per-tool allowlists and explicit scopes.
- Require human approval for purchases, financial transactions, publishing, destructive operations and external account changes.
- Apply CPU, RAM, GPU, disk, wall-clock and network limits to model jobs.
- Validate artifact paths and hashes; reject path traversal and unexpected file types.
- Redact credentials and personal data from logs.
- Pin dependencies and scan them before release.

## Model transformation safeguards
- Transformation is opt-in and disabled by default.
- Record baseline model digest, config digest, tool version and output digest.
- Run capability, factuality, safety and regression evaluations.
- Never promote a transformed model automatically.
- Provide rollback to the original model revision.
