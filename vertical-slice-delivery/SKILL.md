---
name: vertical-slice-delivery
description: Use when planning or delivering a non-trivial software change that benefits from codebase scouting, vertical-slice decomposition, parallel subagents, bounded implementation workers, independent review, or staged validation. Use for requests mentioning subagents, scout/worker/reviewer workflows, vertical slices, parallel implementation, fresh review, multi-agent delivery, or executing a multi-slice handoff plan. Do not use for small single-file fixes or tightly sequential edits.
---

# Vertical Slice Delivery

Deliver non-trivial software changes by keeping the main Codex session as the orchestrator while using subagents for bounded scouting, implementation workers, and fresh review. Prefer vertical user-visible slices over horizontal layer splits unless the layers are genuinely independent.

## Delegation Triage

Use this workflow when parallelism or fresh context will materially improve quality, coverage, or speed. Keep the work local when the task is small, single-file, tightly sequential, mostly mechanical, or blocked on one immediate decision.

For a handoff plan with three or more slices, or with two or more AFK/parallel-ready lanes, subagent use is mandatory after the initial local map. Keep the immediate blocking slice local only when its contract must be established by the main session first, but use worker agents for subsequent implementation slices even when they must run sequentially. Spawn non-overlapping sidecar scouts or reviewers for later lanes before running final validation or claiming delivery progress across the whole plan.

Do not continue as a single-agent delivery in these cases unless one of these blockers applies:

- The subagent tool is unavailable or the active agent limit prevents spawning.
- The repo or referenced files are missing, so there is no safe scope to delegate.
- The plan has one truly blocking slice and no safe scout, review, or worker handoff until that slice is complete.
- The user explicitly asks for single-agent execution.

If a blocker applies, state it clearly in the final answer under "Delegation status."

Before spawning agents:

- Inspect the repo locally enough to identify entrypoints, conventions, likely files, test commands, and existing user changes.
- Define the next local critical-path task; do not delegate work that blocks the very next step.
- Split work into bounded worker handoffs. Run workers in parallel when ownership is disjoint; run them sequentially when slices share files, depend on a contract, or must be integrated one at a time.
- Prefer `explorer` agents for read-only scouting and review.
- Prefer `worker` agents for implementation slices with explicit ownership, whether parallel or sequential. Keep only the immediate blocking contract/integration work local.

## Workflow

1. Scout the codebase before implementation.
   - Use local inspection first, then spawn focused read-only scouts when the surface area is broad.
   - Ask scouts for concrete files, symbols, conventions, risks, and validation commands.
   - Require evidence; no file evidence means no claim.
2. Design vertical slices.
   - Slice by user-visible capability or end-to-end behavior.
   - A slice should include its UI/API/domain/test changes where feasible.
   - Avoid defaulting to "frontend agent", "backend agent", and "test agent"; that often creates integration gaps.
   - Lock product, API, data, and privacy decisions that would otherwise force workers to guess.
3. Contract each lane.
   - State the exact responsibility, owned paths or modules, expected behavior, tests, and output artifact.
   - Tell workers they are not alone in the codebase, must not revert others' edits, and must accommodate concurrent changes.
   - Do not assign overlapping write scopes in parallel unless one lane is explicitly read-only; sequence workers when write scopes overlap.
4. Execute and integrate.
   - Keep orchestration, sequencing, conflict resolution, and final synthesis in the main session.
   - For multi-slice plans, use worker agents as the default implementation unit after the first local contract slice is clear.
   - If work cannot be parallelized, spawn one worker for the next bounded slice, wait for it, review and integrate, then spawn the next worker.
   - While workers run, do non-overlapping local work instead of waiting by reflex.
   - Review each worker's changed paths and reported risks before integrating.
   - For multi-slice plans, do not spend the entire turn on the first local slice if read-only scouts, reviewers, or later independent workers can run safely in parallel.
5. Review with fresh context.
   - Spawn read-only reviewers after substantial implementation or risky refactors.
   - Keep reviewer prompts focused on concrete risks: correctness, security, regressions, tests, maintainability, or user flow.
   - Require findings with file and line references, or an explicit "no findings" result.
6. Validate and close.
   - Run repo-native tests, typechecks, builds, linters, or targeted checks.
   - For UI changes, exercise at least one realistic user path in a browser when feasible.
   - For API changes, hit the endpoint or run integration tests against the changed contract when feasible.
   - Do not finalize with unresolved high-priority review findings, skipped critical tests, or no exercised realistic path for a user-facing change.

## Handoff Standards

Every subagent should return a compact artifact the orchestrator can act on:

- Scouts: relevant files, architecture notes, conventions, risks, and validation commands.
- Workers: files changed, behavior changed, tests added or updated, commands run, and remaining risks.
- Reviewers: prioritized findings with file references, missing validation, and residual risk.
- Validators: commands or manual paths exercised, pass/fail result, and any unresolved blockers.

Read `references/delegation-patterns.md` when writing scout, worker, reviewer, or validator prompts.

## Guardrails

- Do not spawn subagents just because the feature sounds complex; first identify bounded handoffs that reduce risk, preserve ownership, or keep review context fresh.
- Do not let subagents make product or architecture decisions that the main session has not framed.
- Do not recursively delegate unless the user explicitly asks for that level of orchestration.
- Do not ask multiple agents to edit the same file in parallel.
- Do not use a reviewer that has already seen the implementation reasoning when fresh review matters.
- Do not paste long agent transcripts into the final answer; synthesize verified outcomes.
