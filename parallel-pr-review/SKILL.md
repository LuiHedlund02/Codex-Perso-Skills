---
name: parallel-pr-review
description: Review the current branch or pull request against main across multiple risk categories in parallel and summarize the result by category. Use when the user asks for a PR review, branch review, or "current branch vs main" analysis that should be split into separate agents for areas such as security, code quality, bugs, race conditions, test flakiness, or maintainability.
---

# Parallel PR Review

Review the current branch against `main` by splitting the requested review points across separate agents, waiting for all of them, then returning a concise summary for each point.

Prefer this skill when the user explicitly wants parallel review work or names distinct review categories. Treat the task as a code review, so findings come first and summaries stay brief.

## Workflow

1. Inspect the repository state before delegating.
2. Compute the review scope for `main...HEAD`.
3. Spawn one agent per requested review point.
4. Wait for all agents.
5. Merge the results into a category-by-category review summary.

## Build Context

Before spawning agents:

- Confirm the current branch and repo cleanliness with non-destructive git commands.
- Inspect the diff against `main` with commands such as:
  - `git status --short`
  - `git branch --show-current`
  - `git diff --stat main...HEAD`
  - `git diff --name-only main...HEAD`
  - `git diff main...HEAD -- <path>` for files the agents flag
- Read the changed files that matter so the main thread can synthesize results intelligently.
- Do not review unrelated local modifications outside the branch diff unless the user asks.

If `main` is missing locally, fetch or identify the correct base branch only when safe and necessary.

## Delegate

Spawn one agent per requested review point. Keep prompts concrete and category-specific. Give each agent the same repo context and tell it to inspect only `main...HEAD`.

For the standard six-point review, use these categories:

1. Security issues
2. Code quality
3. Bugs
4. Race conditions
5. Test flakiness
6. Maintainability

Prefer `explorer` agents for read-only analysis. Reuse the same structure for each prompt:

- State the category.
- State the comparison target: current branch vs `main`.
- Ask for concrete findings only.
- Require file and line references when possible.
- Ask the agent to say explicitly if it found no issues in its category.
- Ask for residual risk or uncertainty if confidence is limited.

Example prompt pattern:

```text
Review this branch against main for <category>. Inspect only changes in main...HEAD. Report concrete findings with severity, file references, and a short rationale. If you find no issues, say that explicitly and mention any residual risk or missing validation.
```

## Wait And Synthesize

After delegating:

- Wait for all agents before drafting the final answer.
- Read any files or hunks needed to verify surprising claims.
- Remove duplicate findings that appear in multiple categories.
- Keep each category separate even when there are no issues.

When the user asked for a review, present findings first. Order categories by the user-requested list unless there is a strong reason to reorder by severity.

Use this output shape:

```markdown
Security issue
- Finding or `No issues found.`

Code quality
- Finding or `No issues found.`

Bugs
- Finding or `No issues found.`

Race
- Finding or `No issues found.`

Test flakiness
- Finding or `No issues found.`

Maintainability
- Finding or `No issues found.`
```

For each finding:

- Include `[path](/abs/path):line` references when available.
- Describe the concrete failure mode or maintenance cost.
- Mention missing tests when that materially affects confidence.

## Guardrails

- Do not modify code unless the user asks for fixes.
- Do not invent findings to fill a category.
- Do not let one agent's conclusion replace direct verification when a claim looks weak or surprising.
- Do not review the whole repository when the request is scoped to the current PR or branch diff.
- Prefer concise synthesis over repeating each agent's full reasoning.

## Example Trigger

Use `$parallel-pr-review` to review the current PR against `main` for security issues, code quality, bugs, race conditions, test flakiness, and maintainability. Spawn one agent per point, wait for all of them, and summarize the result for each point.
