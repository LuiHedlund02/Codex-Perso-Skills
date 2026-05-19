# Scout Lanes

Use these read-only scout lanes for broad architecture audits after the main session has built a compact repo map. Do not spawn every lane automatically; choose the smallest set that covers the repo surfaces and user request.

## Default Broad-Audit Lanes

Persistence and state:

```text
Scout persistence and state modules for architecture deepening opportunities. Focus on store/repository modules, migrations, hydration, caching, data access, and tests. Return concrete files, shallow interfaces, duplicated caller knowledge, dependency category, test friction, and candidate deepening moves. Stay read-only and do not edit files.
```

Runtime and orchestration:

```text
Scout runtime/orchestration modules for architecture deepening opportunities. Focus on schedulers, workers, workflows, background jobs, event handling, and duplicated ordering or retry rules. Return concrete files, shallow modules, leaked interface facts, dependency category, test friction, and candidate deepening moves. Stay read-only and do not edit files.
```

UI and read models:

```text
Scout UI/read-model modules for architecture deepening opportunities. Focus on screens, selectors, projections, client state, duplicated grouping/filtering logic, and UI tests. Return concrete files, shallow interfaces, caller knowledge that could move behind a deeper read model, test friction, and candidate deepening moves. Stay read-only and do not edit files.
```

Integrations and side effects:

```text
Scout integrations and side-effect modules for architecture deepening opportunities. Focus on OAuth, email, calendar, filesystem, network APIs, queues, vendor vocabulary leakage, adapters, and failure handling. Return concrete files, seams, adapter opportunities, duplicated error handling, dependency category, and candidate deepening moves. Stay read-only and do not edit files.
```

Tests and domain language:

```text
Scout tests and domain language for architecture deepening opportunities. Focus on repeated setup, brittle mocks, tests that know internals, missing interface-level behavior tests, domain terms in docs, ADR constraints, and mismatches between product language and code names. Return concrete files, test friction, domain vocabulary issues, and candidate deepening moves. Stay read-only and do not edit files.
```

## When To Spawn Scouts

Spawn scouts by default when:

- The repo has multiple packages, apps, runtimes, or deployment surfaces.
- The user asks for a whole-codebase architecture audit.
- The initial map shows several plausible hotspots in different subsystems.
- The audit would otherwise overfit to the first files the main session happened to inspect.

Keep the audit local when:

- The user names one narrow subsystem.
- The repo is tiny.
- The task is a bug fix or ordinary cleanup.
- The main session needs one blocking fact before any parallel work would help.

## Synthesis Rules

- Do not paste scout reports verbatim.
- Deduplicate overlapping candidates.
- Verify surprising or weak scout claims before ranking.
- Prefer candidates backed by multiple files, repeated caller knowledge, or test friction.
- Say when a lane found no strong candidate.
