# Test strategy

- Contract tests validate job manifests, worker responses and provider interfaces.
- Policy tests verify deny-by-default behavior and required human approvals.
- Integration tests run against isolated test workers and mock model providers.
- Regression tests compare baseline and transformed model metrics before promotion.

A suite is not green until CI or a reproducible local run reports the result.
