# Subagent Prompts

Use these prompt templates after the main session has built a compact local repo map. Keep agents read-only and bounded. Replace bracketed placeholders before spawning.

## Feature Inventory Scout

```text
You are doing a read-only feature inventory for [repo/subsystem]. Do not edit files, run formatters, apply migrations, or clean up issues.

Inspect [paths or areas]. Identify implemented product features, user-visible workflows, routes, commands, jobs, or service capabilities. For each item, report:
- Feature or capability name
- Evidence: files, symbols, routes, tests, docs, or commands
- Apparent entrypoint and dependencies
- Existing verification, if any
- Confidence: High, Medium, Low, or Unknown

Do not speculate beyond evidence. Label inferred intent separately from confirmed behavior.
```

## Pipeline And Data-Flow Scout

```text
You are doing a read-only pipeline and data-flow audit for [repo/subsystem]. Do not edit files, run formatters, apply migrations, or clean up issues.

Inspect [paths or areas]. Map pipelines, background jobs, import/export flows, ETL steps, event flows, queues, schedulers, external service calls, database writes, and downstream consumers. For each flow, report:
- Trigger or source
- Transform or processing steps
- Output or sink
- Error/retry behavior, if visible
- Existing tests or dry-run commands
- Evidence with file paths and symbols
- Coherence risks or missing handoffs
```

## Test Coverage Scout

```text
You are doing a read-only test surface audit for [repo/subsystem]. Do not edit files, run formatters, apply migrations, or clean up issues.

Inspect tests, test configs, CI commands, scripts, fixtures, snapshots, and docs. Report:
- Existing test types and commands
- Product workflows, APIs, or pipelines that are covered
- Important workflows that appear unverified
- Useful fixtures or helpers for future simulated tests
- Flaky, skipped, disabled, or stale tests if found
- Evidence with file paths and command names
```

## Integration Boundary Scout

```text
You are doing a read-only integration boundary audit for [repo/subsystem]. Do not edit files, run formatters, apply migrations, or clean up issues.

Inspect [paths or areas]. Identify boundaries between UI, API, domain services, database, queues, external APIs, CLIs, jobs, and generated artifacts. For each boundary, report:
- Producer and consumer
- Contract shape: route, schema, type, message, file, table, or command
- Validation or serialization behavior
- Existing tests or contract checks
- Mismatch risks or missing verification
- Evidence with file paths and symbols
```

## User Journey Scout

```text
You are doing a read-only user journey coherence audit for [journey or product area]. Do not edit files, run formatters, apply migrations, or clean up issues.

Trace the journey across UI, API, domain logic, storage, jobs, notifications, and outputs where applicable. Report:
- Intended journey inferred from docs, names, routes, or tests
- Implemented path with file evidence
- Missing or unclear steps
- State changes and dependencies
- Existing tests that prove the journey
- Proposed simulation points that would verify the journey end to end
```
