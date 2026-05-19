---
name: vertical-slice-planning
description: Use when turning a feature idea, bug fix, refactor, PRD, or rough plan into a decision-complete implementation plan built from tracer-bullet vertical slices. Use before vertical-slice-delivery when the work may need codebase scouting, user decisions, dependency mapping, HITL/AFK classification, parallel subagent lanes, or a handoff plan for implementation. Do not use for immediate small fixes where the implementation path is already obvious.
---

# Vertical Slice Planning

Create a plan that can be handed to `$vertical-slice-delivery` without forcing implementation agents to guess. Emphasize tracer-bullet vertical slices: each slice should deliver a narrow, complete, independently verifiable path through the system.

## Planning Boundary

This is a planning skill, not an implementation skill. Do not edit code, run formatters, apply migrations, or start worker agents to implement. Read/search the repo as needed, and use read-only scouts only when they materially improve the plan.

Use `$vertical-slice-delivery` after this skill when the user asks to execute the approved plan.

## Workflow

1. Gather enough context.
   - Synthesize the current conversation first; do not re-interview for facts already provided.
   - Explore the repo when current architecture, tests, or constraints are discoverable.
   - Ask only for product, UX, API, data, risk, or scope decisions that cannot be safely inferred.
2. Define the target behavior.
   - State the problem from the user's perspective.
   - List the observable user or system behaviors the plan must deliver.
   - Separate must-have behavior from speculative enhancements.
3. Identify planning decisions.
   - Resolve interfaces, contracts, data shape, permissions, migration needs, compatibility, and testing strategy before slicing.
   - If several credible designs exist, present the tradeoff and recommend one.
   - Mark unresolved choices as HITL blockers instead of letting implementation workers guess.
4. Draft tracer-bullet vertical slices.
   - Each slice should be demoable, testable, or otherwise verifiable on its own.
   - Prefer many thin slices over a few thick ones.
   - Slice by end-to-end behavior, not by repository layer.
   - Avoid "schema slice", "API slice", "UI slice", and "tests slice" unless the work is genuinely layer-only.
5. Classify and sequence slices.
   - Mark each slice as `AFK` when it can be implemented without more human decisions.
   - Mark each slice as `HITL` when it requires a user, design, product, security, or architectural decision.
   - Record blockers and dependencies explicitly.
   - Identify which AFK slices can run in parallel and which files/modules must not be edited concurrently.
6. Produce the handoff plan.
   - Include slice title, type, behavior, acceptance criteria, dependencies, likely ownership boundaries, validation, and subagent suitability.
   - Call out the first slice that proves the path end-to-end.
   - Include a delivery note describing how `$vertical-slice-delivery` should scout, assign workers, review, and validate.

## Slice Quality Bar

A good slice:

- Produces observable behavior, not just internal structure.
- Cuts through every layer needed for that behavior.
- Has clear acceptance criteria written as outcomes.
- Can be reviewed and validated independently.
- Minimizes shared mutable work with other slices.
- Leaves the codebase working when completed.

A poor slice:

- Groups work by layer because that is how the repo is organized.
- Requires several other slices before anything can be verified.
- Pushes product/API/privacy decisions into implementation.
- Assigns multiple agents to the same files at the same time.
- Describes implementation chores but not user-visible behavior.

## Output Shape

Use this shape by default:

```markdown
## Summary
<problem, recommended approach, and first tracer bullet>

## Decisions
- <locked decision>
- <HITL decision still required, if any>

## Vertical Slices
1. <Title> - <AFK/HITL>
   - Behavior:
   - Acceptance:
   - Blocked by:
   - Parallelization:
   - Validation:

## Delivery Handoff
- Scout focus:
- Worker lanes:
- Review focus:
- Validation gate:

## Out Of Scope
- <explicit non-goals>
```

Read `references/planning-patterns.md` for HITL/AFK guidance, parallelization checks, and example slice wording.

## Guardrails

- Do not plan horizontal implementation batches unless the user explicitly wants them and the tradeoff is stated.
- Do not create a plan that depends on hidden assumptions; either lock the decision or mark it HITL.
- Do not overfit the plan to exact file paths when behavior-level ownership is enough.
- Do not produce a giant implementation script; produce slices that preserve working software after each step.
- Do not invoke `$vertical-slice-delivery` automatically unless the user asks to implement.
