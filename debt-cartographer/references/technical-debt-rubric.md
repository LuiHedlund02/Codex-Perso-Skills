# Technical Debt Rubric

Use this rubric to classify and rank findings. A finding is valid only when it has concrete code or repository evidence and explains why the debt matters.

## Categories

- Correctness debt: fragile behavior, hidden assumptions, weak error handling, unhandled edge cases, inconsistent state, or likely regressions.
- Design debt: unclear boundaries, mixed responsibilities, cyclic dependencies, duplicated domain concepts, or abstractions that block change.
- Maintainability debt: hard-to-read control flow, repeated logic, oversized modules, excessive coupling, dead paths, or non-local reasoning requirements.
- Test debt: critical flows without coverage, brittle mocks, missing regression tests, tests that do not assert meaningful behavior, or slow/flaky validation.
- Operational debt: poor observability, weak logging, missing metrics, unclear failure modes, hard-to-debug deployments, or manual recovery requirements.
- Performance and scalability debt: unbounded work, repeated expensive operations, inefficient data access, memory growth, missing pagination, or avoidable contention.
- Security debt: authorization ambiguity, unsafe parsing, secret handling issues, injection risk, insecure defaults, or weak trust boundaries.
- Dependency and build debt: stale or risky dependencies, fragile scripts, unused config, unclear build graph, unreproducible setup, or dead generated artifacts.

## Required Finding Fields

Every finding must include:

- Evidence: exact files, symbols, commands, or observed repo facts.
- Impact: the workflow, user path, developer task, or operational concern affected.
- Risk if ignored: likely failure mode, change cost, or compounding maintenance cost.
- Fix size: small, medium, or large.
- Next action: fix now, batch later, investigate first, or intentionally ignore.
- Confidence: high, medium, or low, based on evidence strength.

## Ranking Guidance

Prioritize findings that:

- Affect critical runtime behavior, data integrity, security, deployability, or developer velocity.
- Sit on high-churn or central code paths.
- Block safe feature work or make changes risky across multiple modules.
- Have clear evidence and a plausible remediation path.

Deprioritize findings that:

- Are mostly stylistic.
- Lack a concrete affected workflow.
- Require speculative rewrites without clear payoff.
- Are isolated in low-churn or deprecated areas.

## Challenge Weak Claims

Before accepting a finding, ask:

- Is there exact evidence, or just a feeling?
- Can the impact be described without vague terms like "messy" or "bad"?
- Is this debt, or simply a different acceptable design choice?
- Would fixing it materially reduce risk, speed future work, or improve reliability?
- Is the proposed next action proportional to the problem?
