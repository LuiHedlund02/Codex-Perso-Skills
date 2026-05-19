# Planning Patterns

Use these patterns to produce plans that are easy to execute with `vertical-slice-delivery`.

## Tracer-Bullet Slices

A tracer bullet proves the end-to-end path with the thinnest useful behavior. It is not a prototype that gets thrown away; it is a narrow production-quality path that future slices extend.

Prefer:

```text
Users can create one basic activity entry and see it in the project timeline.
```

Avoid:

```text
Create database schema, then API, then UI, then tests.
```

## HITL vs AFK

Use `AFK` for slices that can be implemented from the plan without more decisions.

Use `HITL` for slices blocked by:

- Product scope or UX ambiguity.
- Security, privacy, compliance, or data retention choices.
- Public API or schema compatibility decisions.
- Migration or rollback policy.
- Design review or stakeholder approval.

Prefer converting HITL slices to AFK by asking the smallest useful question before planning ends.

## Parallelization Check

For each slice, decide:

- Can it be implemented without waiting for another slice?
- Does it need a contract from another slice first?
- Which files or modules will likely be owned by one worker?
- Which shared files must be edited by only one worker?
- Can a worker use a mocked contract while another worker builds the real one?
- What validation proves the slice without depending on later slices?

Mark slices as:

- `Parallel-ready`: independent ownership and clear contract.
- `Sequenced`: depends on a prior slice or shared file.
- `Read-only`: useful for scout/review work, not implementation.
- `Blocked`: needs HITL decision.

## Decision Checklist

Resolve or explicitly mark:

- User-visible behavior and non-goals.
- Public interfaces, API contracts, or CLI shape.
- Data model, persistence, migration, and rollback expectations.
- Authorization, privacy, and sensitive data handling.
- Compatibility with existing behavior.
- Test strategy focused on observable behavior.
- Validation commands and manual paths.

## Slice Template

```markdown
### <Slice Title> - <AFK/HITL>

Behavior:
<One complete behavior this slice delivers.>

Acceptance:
- <Observable outcome>
- <Test or manual verification>

Blocked by:
<None, a prior slice, or a HITL decision.>

Parallelization:
<Parallel-ready / Sequenced / Read-only / Blocked, with ownership notes.>

Validation:
<Targeted tests, build/typecheck, browser/API/manual path.>
```

## Delivery Handoff Template

```markdown
Scout focus:
- <repo areas and risks to inspect first>

Worker lanes:
- <slice or lane name>: <owned behavior/modules, no overlapping write scope>

Review focus:
- <correctness/security/regression/test/UX concerns>

Validation gate:
- <commands and realistic behavior path required before final response>
```
