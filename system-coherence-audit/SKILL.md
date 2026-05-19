---
name: system-coherence-audit
description: Read-only whole-system coherence audits using local repo inspection and focused subagents to map discovered features, pipelines, integration boundaries, intended workflows, progress gaps, and simulated or integration tests that would prove the system works together as intended. Use when Codex is asked to explore a codebase with subagents to assess feature/pipeline coherence, end-to-end progress, integration readiness, product workflow completeness, or "does the whole system work as intended?" Do not use for ordinary technical debt audits, branch diff reviews, or implementation delivery.
---

# System Coherence Audit

Audit how well a repository's discovered features, pipelines, and integration boundaries appear to work together toward the product's intended behavior. Produce evidence-backed progress and coherence findings plus simulated test scenarios that could verify the system end to end.

This is an audit and test-design skill, not an implementation skill. Use `debt-cartographer` instead when the request is primarily about technical debt, maintainability, or architecture cleanup. Use `parallel-pr-review` for branch or PR review. Use `vertical-slice-planning` or `vertical-slice-delivery` when the user wants a feature plan or implementation.

## Read-Only Boundary

Do not modify repo files while using this skill unless the user separately asks for implementation after the audit.

Allowed:

- Read and search source files, docs, manifests, configs, tests, scripts, schema files, route definitions, CI config, and git history.
- Run tests, builds, typechecks, linters, dry-run commands, or static analysis when they do not rewrite tracked files.
- Spawn read-only explorer agents for broad systems after a local repo map.

Not allowed:

- Edit code, docs, configs, tests, lockfiles, generated tracked files, or snapshots.
- Run formatters, autofixers, migrations, generators, or update commands that rewrite tracked files.
- Claim a proposed test, workflow, or scenario passed unless it was actually executed.

If a useful verification command might mutate files, include it as a recommended next step instead of running it.

## Workflow

1. Build a local repo map before delegating.
   - Inspect repo state, manifests, package/workspace layout, entrypoints, services, routes, CLIs, jobs, pipelines, tests, docs, scripts, CI config, schemas, and generated/build directories.
   - Prefer `rg`, `rg --files`, `git status --short`, manifest files, test configs, route definitions, pipeline/job definitions, and existing check scripts.
   - Record what looks product-critical before spawning agents.
   - If the repo is empty or unauditable, stop the audit early and report `Blocked` with the evidence, unknowns, and the minimum next step needed to make the repo inspectable. Do not invent product workflows or product-specific tests.
2. Infer intended system behavior.
   - Use README/docs, product names, route labels, UI flows, API names, command names, tests, schemas, seed data, pipeline code, and comments.
   - Separate confirmed intent from inferred intent. Label inference when no explicit product documentation exists.
3. Spawn focused read-only explorer agents when the repo is broad.
   - Split by feature area, pipeline/data flow, integration boundary, user journey, or test surface.
   - Use prompts from `references/subagent-prompts.md`.
   - Require concrete evidence: file paths, symbols, routes, commands, schemas, tests, or observed command output.
   - Tell agents not to edit files, run formatters, apply migrations, or clean up issues.
   - Do not spawn agents when the local map shows there is no source, docs, tests, manifests, or pipeline surface to divide.
4. Synthesize the feature and pipeline inventory.
   - Group discovered capabilities by user journey, service boundary, data pipeline, or product area.
   - For each item, state evidence, apparent completion, connected dependencies, and existing verification.
5. Identify coherence gaps.
   - Look for missing handoffs, untested contracts, disconnected UI/API/domain pieces, partial workflows, stale docs, inconsistent schemas, duplicate concepts, unclear ownership, and pipelines without dry-run coverage.
   - Distinguish "not found" from "missing"; absence of evidence is a gap only when the repo shape implies the connection should exist.
6. Propose simulated or integration tests.
   - Load `references/simulation-test-patterns.md` before drafting scenarios.
   - For each scenario include: scenario name, intent verified, setup, steps, expected observations, mocks/fixtures, likely implementation location, and confidence level.
   - Prefer tests that prove cross-boundary behavior over shallow unit checks unless unit tests are the right first proof.
7. Report progress with calibrated confidence.
   - Load `references/output-format.md` before writing the final answer.
   - Do not use fake precision. Prefer labels such as High, Medium, Low, Blocked, or Unknown, backed by evidence.
   - Include unknowns and the next concrete verification steps.

## Evidence Standard

No file or command evidence means no confirmed claim. Use careful language:

- "Confirmed" when supported by concrete files, symbols, tests, docs, or command output.
- "Inferred" when the repo naming or structure implies intent but no direct statement exists.
- "Unknown" when the repo does not provide enough evidence.
- "Proposed" for simulations or tests that were designed but not run.

## References

- Read `references/subagent-prompts.md` before spawning explorer agents.
- Read `references/simulation-test-patterns.md` before proposing simulated or integration tests.
- Read `references/output-format.md` before writing the final audit report.
