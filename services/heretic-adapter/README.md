# Heretic adapter (planned)

This directory is reserved for an adapter to a separately deployed Heretic worker.

It is not a copy of Heretic and does not claim model transformation currently works from this repository.

The adapter will submit validated job manifests conforming to `contracts/model-job.schema.json`, then report actual worker states and artifact digests.

Before implementation:
- Pin the Heretic upstream commit.
- Review its dependency and licence graph.
- Run it in an isolated worker with explicit resource limits.
- Do not enable upstream refusal-suppression defaults automatically.
- Add mocked contract tests and a small-model integration test.
