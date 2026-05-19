# Delegation Patterns

Use these prompt patterns as starting points. Keep each prompt concrete to the repository, task, paths, and risks already discovered by the orchestrator.

## Scout Prompt

```text
Scout this repository area for <goal>. Stay read-only. Focus on <paths/modules/features>. Return: relevant files and symbols, existing conventions, likely implementation points, tests or validation commands, and concrete risks. Cite file paths and line numbers when useful. Do not edit files, run formatters, apply migrations, or perform cleanup.
```

Use scouts before implementation when the repo surface area is broad, unfamiliar, or split across several modules. Keep scouting bounded; broad discovery is useful only when it informs the immediate implementation plan.

For multi-slice handoff plans, spawn scouts for later slices while the main session handles the first blocking slice when the scouts can stay read-only and non-overlapping.

## Worker Prompt

```text
Implement the <vertical slice name> slice for <goal>. You own <paths/modules>. Other agents may be working elsewhere in the codebase, so do not revert edits you did not make and adjust to concurrent changes. Keep changes within your ownership unless you find a blocker; report the blocker instead of expanding scope. Add or update focused tests for your slice. Final response must list files changed, behavior changed, tests run, and remaining risks.
```

Use workers as the default implementation unit for multi-slice delivery after the main session has established any blocking contract. If two workers need the same file, sequence them or keep one lane read-only.

For plans with three or more slices, identify the worker sequence before editing. If no worker can safely run in parallel, still use workers sequentially:

1. Main session defines the next slice contract and ownership.
2. Spawn one worker for that slice.
3. Wait for the worker, review its changed files, and integrate.
4. Run targeted validation for that slice.
5. Spawn the next worker only after shared-file or contract dependencies are settled.

Keep the work local only for immediate contract-setting, conflict resolution, final integration, or tiny single-file fixes where a worker would add no quality.

## Reviewer Prompt

```text
Review the current implementation for <risk category or slice>. Stay read-only. Inspect <paths/diff/scope>. Report only concrete findings with severity, file and line references, and a short failure mode. If you find no issues, say that explicitly and mention residual risk or missing validation. Do not edit files.
```

Use fresh reviewers after substantial changes, high-risk refactors, security-sensitive work, or when the main session may be biased by implementation context.

For a blocking first slice in a larger plan, spawn a reviewer as soon as the first slice has a reviewable diff, while the main session continues with a non-overlapping next step.

## Validator Checklist

- Confirm repo-native validation commands from AGENTS.md, package scripts, CI config, or local conventions.
- Run targeted tests for changed behavior before broad checks when available.
- Run broader tests, typechecks, lint, or builds when the blast radius justifies it.
- Exercise one realistic user path for UI changes.
- Exercise the changed contract for API or integration changes.
- Treat skipped critical validation as residual risk in the final response.

## Handoff Artifact Formats

Scout artifact:

```text
Scope:
Relevant files:
Conventions:
Implementation points:
Validation commands:
Risks:
```

Worker artifact:

```text
Files changed:
Behavior changed:
Tests added/updated:
Commands run:
Risks/blockers:
```

Reviewer artifact:

```text
Findings:
Missing validation:
Residual risk:
```

Validator artifact:

```text
Commands/manual paths:
Result:
Unresolved blockers:
```

## Delegation Status

Include this in the final response for multi-slice delivery:

```text
Delegation status:
- Used: <scout/worker/reviewer lanes>
- Not used because: <only if a blocker applied>
- Worker mode: <parallel / sequential / mixed>
- Main-thread local work: <blocking slice or integration work>
```
