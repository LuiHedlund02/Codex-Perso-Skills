---
name: debt-cartographer
description: Evidence-driven technical debt discovery and codebase exploration using read-only repo inspection plus focused sub-agents. Use when Codex is asked to find technical debt, map codebase hotspots, audit architecture or maintainability, investigate test/operational/security debt, perform a focused subsystem debt review, audit several implemented plans/slices, or run parallel sub-agent analysis across a repository rather than only reviewing a branch diff.
---

# Debt Cartographer

Map a repository, identify high-leverage technical debt, and return a ranked debt ledger backed by code evidence. Treat this as an investigative workflow: the goal is to find debt that creates real risk or slows change, not to criticize style.

Use `parallel-pr-review` instead when the user asks for a current branch or pull request review against `main`.

## Mandatory Delegation Gate

For whole-repo audits, multi-package repos, cross-cutting implementation reviews, or audits of several implemented plans/slices, spawn read-only sub-agents after the local repo map and before targeted validation or final synthesis.

Do not continue as a single-agent audit in these cases unless one of these blockers applies:

- The sub-agent tool is unavailable or the active agent limit prevents spawning.
- The repo or referenced plan files are missing, so there is no scope to delegate.
- The user explicitly asks for a single-agent audit.

If a blocker applies, state it clearly in the final answer under "Delegation status." Otherwise, include the sub-agent split used and synthesize their outputs.

## Workflow

1. Clarify scope from the user request.
   - If the user names a subsystem, feature, risk, or file set, keep the audit focused there.
   - If the user asks broadly, perform a whole-repo discovery pass and select hotspots.
2. Build a compact repo map before delegating.
   - Inspect repo state, manifests, commands, entrypoints, tests, architecture boundaries, and generated/build directories.
   - Prefer `rg`, `rg --files`, `git status --short`, `git log --name-only`, `git ls-files`, manifest files, test configs, and existing check scripts.
   - Identify likely hotspots from churn, size, complexity signals, test gaps, boundary crossings, TODO/FIXME/HACK markers, fragile build or dependency config, and user focus.
3. Read enough code locally to make delegation precise.
   - Give sub-agents concrete paths, symbols, commands, and scope limits.
   - Avoid sending agents to inspect the whole repo deeply unless broad discovery is the explicit request.
4. Spawn focused read-only sub-agents for broad or multi-scope audits.
   - For whole-repo audits, multi-package repos, cross-cutting implementation reviews, or audits of several implemented plans/slices, this step is mandatory unless the Mandatory Delegation Gate blocker applies.
   - Use at least two to five standard lanes from `references/subagent-prompts.md`.
   - For plan-implementation audits, split scouts by implemented plan, subsystem, or risk lane so the main session does not overfit to the first files it reads. A request naming three or more implemented plans/slices is broad by definition.
   - Keep prompts bounded and require concrete evidence.
   - Tell agents not to edit files, run formatters, apply migrations, or clean up issues.
   - Keep the main session responsible for deduplication, ranking, and verifying surprising or weak claims.
5. Synthesize findings into a ranked debt ledger.
   - Load `references/technical-debt-rubric.md` for categorization and ranking.
   - Load `references/output-format.md` for the final structure.
   - Deduplicate overlapping findings and verify surprising or weak claims before presenting them.

## Read-Only Boundary

Do not modify repo files while using this skill unless the user separately asks for implementation after the debt review.

Allowed:

- Read/search files, manifests, configs, docs, tests, and git history.
- Run tests, builds, typechecks, linters, dependency audits, or static analysis in non-rewriting modes.
- Run dry-run or reporting commands that do not alter tracked files.

Not allowed:

- Edit code, docs, configs, tests, lockfiles, or generated tracked artifacts.
- Run formatters, code generators, migrations, or autofix commands that rewrite files.
- Remove dead code or perform cleanup in the same run.

If a useful validation command might mutate files, report it as a suggested validation step instead of running it.

## Evidence Standard

No file evidence means no finding. Each accepted debt item must cite concrete files, symbols, command output, or reproducible repo facts. Separate confirmed facts from hypotheses and label confidence when evidence is incomplete.

Rank debt by impact, risk, and maintenance cost. Do not rank by aesthetics, personal preference, or abstract cleanliness.

## References

- Read `references/technical-debt-rubric.md` when classifying, challenging, or ranking findings.
- Read `references/subagent-prompts.md` before spawning debt-review sub-agents.
- Read `references/output-format.md` before writing the final answer.
