# Sub-Agent Prompts

Use these templates for bounded, read-only sub-agent reviews. Replace bracketed fields with repo-specific context gathered by the main thread.

## Shared Rules

Include these rules in every prompt:

```text
You are performing a read-only technical debt review. Do not edit files, run formatters, apply migrations, or clean up issues. Inspect only the requested scope. Cite concrete files, symbols, and command output where possible. Separate confirmed facts from hypotheses. Return at most 5 findings. If you find no strong issues, say so explicitly.

Return:
- Scope reviewed
- Evidence files/symbols
- Findings, max 5
- Confidence for each finding
- Suggested validation command, if any
- Open questions
```

## Architecture And Boundaries

```text
Review [scope] for architecture and boundary debt. Focus on module boundaries, ownership, dependency direction, duplicated domain concepts, cross-layer coupling, and abstractions that make change risky. Use this repo context: [repo map]. Inspect these paths first: [paths]. Follow call paths only as needed to validate evidence.
```

## Correctness And Edge Cases

```text
Review [scope] for correctness debt. Focus on fragile assumptions, missing error handling, inconsistent state, edge cases, data integrity risks, and behavior likely to regress. Use this repo context: [repo map]. Inspect these paths first: [paths]. Prefer concrete execution paths over broad speculation.
```

## Maintainability And Coupling

```text
Review [scope] for maintainability debt. Focus on duplicated logic, oversized modules, non-local reasoning, unclear naming where it hides behavior, high coupling, dead code signals, and code that makes routine changes expensive. Use this repo context: [repo map]. Inspect these paths first: [paths].
```

## Testing And Validation

```text
Review [scope] for test debt. Focus on critical flows without tests, brittle or over-mocked tests, missing regression coverage, slow or flaky validation, and commands that fail to exercise important behavior. Use this repo context: [repo map]. Inspect these paths and test configs first: [paths].
```

## Operations, Reliability, Security, And Dependencies

```text
Review [scope] for operational, reliability, security, and dependency/build debt. Focus on observability, failure modes, concurrency, secret handling, authorization boundaries, unsafe parsing, risky dependencies, fragile scripts, and unreproducible setup. Use this repo context: [repo map]. Inspect these paths and manifests first: [paths].
```

## When To Use Fewer Agents

Use fewer agents when the user asks about a small file, a narrow bug-prone path, or a fast first-pass audit. Combine lanes explicitly, for example "architecture plus maintainability" or "correctness plus tests."

## When To Add Agents

Add a specialized agent only when the repo shape justifies it, such as a separate frontend, backend, data pipeline, infrastructure, or mobile app. Keep each added agent scoped to concrete paths and a distinct risk category.

## Plan Implementation Audits

When the user asks to review technical debt from several implemented plans, slices, milestones, or acceptance docs, use sub-agents after the main thread reads the plan list and maps likely implementation paths. This is mandatory for three or more plans/slices unless subagents are unavailable, the referenced files are missing, or the user explicitly asks for a single-agent audit.

Choose one of these split strategies:

- **By plan/slice**: one scout per plan when each plan owns a distinct feature or subsystem.
- **By subsystem**: one scout per implementation area when multiple plans touch the same files or runtime.
- **By risk lane**: architecture, correctness, maintainability, tests, and operations/security when the plans are tightly coupled.
- **Hybrid**: group small or tightly related plans together, then add one cross-cutting test/validation scout.

Use this prompt pattern:

```text
Review the implementation of [plan/slice/subsystem] for technical debt. Stay read-only. Compare the plan intent in [plan docs] against the implementation paths [paths]. Focus on concrete debt introduced or left behind by the implementation: incomplete acceptance criteria, duplicated logic, fragile seams, missing validation, risky TODOs, dead compatibility paths, or tests that do not prove the promised behavior. Cite files, symbols, and plan text. Return at most 5 findings with confidence and suggested validation.
```

For large plan sets, prefer two passes:

1. Scouts inspect plan/slice scopes independently.
2. The main session synthesizes cross-cutting debt, deduplicates findings, and ranks by user impact, implementation risk, and maintenance cost.

Do not run targeted validation commands or write the final debt ledger before scout results are back, unless a Mandatory Delegation Gate blocker applies.

Do not let one scout inspect every plan deeply unless the user explicitly wants a single-agent audit.
