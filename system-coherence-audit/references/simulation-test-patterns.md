# Simulation Test Patterns

Use these patterns to propose executable verification scenarios. Choose the smallest test that proves the important cross-boundary behavior.

## End-To-End Happy Path Simulation

Use when a user or system journey should work across UI/API/domain/storage or CLI/domain/output.

Include:
- Initial state and fixtures
- User or command actions
- Expected state changes
- Expected visible output or downstream artifact
- Cleanup or isolation requirements

Best proof: one realistic journey that crosses the same boundaries production uses.

## Contract Or API Simulation

Use when producers and consumers depend on a route, schema, type, message, or file format.

Include:
- Contract source of truth
- Valid payload example
- Invalid or edge payload example
- Expected validation, response, serialization, or error behavior
- Consumer assertion when feasible

Best proof: the producer output is accepted by the real consumer without hand-built translation.

## Pipeline Dry-Run Simulation

Use when jobs, import/export flows, ETL, queues, schedulers, or batch commands need verification.

Include:
- Minimal input fixture
- Dry-run or isolated execution command
- Intermediate checkpoints
- Output sink or artifact assertion
- Error, retry, or idempotency expectation if visible

Best proof: a small fixture exercises the full pipeline without touching production systems.

## State Transition Simulation

Use when behavior depends on lifecycle states, permissions, flags, approvals, queues, or retries.

Include:
- Starting state
- Triggering action
- Expected state transition
- Rejected or invalid transition
- Persistence and event assertions

Best proof: both allowed and disallowed transitions are asserted at the boundary users or services call.

## Failure And Recovery Simulation

Use when the system has external dependencies, retry logic, fallback behavior, or partial failure modes.

Include:
- Dependency failure or mocked exception
- Expected user-facing or operator-facing behavior
- Retry, fallback, rollback, or compensation assertion
- Logging or telemetry expectation if present in the repo

Best proof: a real boundary failure does not silently corrupt state or leave work unobservable.

## Cross-Feature Workflow Simulation

Use when multiple features appear complete separately but may not cohere as one product workflow.

Include:
- Feature A output
- Feature B input
- Shared state, schema, or event contract
- Expected handoff behavior
- Verification that no manual bridge is required

Best proof: one feature's real output drives the next feature's real input in a test fixture.
