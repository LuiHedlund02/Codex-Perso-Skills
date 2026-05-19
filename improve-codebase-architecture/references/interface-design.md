# Interface Design

Use this when the user selects a deepening candidate and wants to explore the shape of the deeper module before planning implementation.

## Frame The Problem

Before spawning design agents, write a compact brief:

- Candidate and files involved.
- Current friction and why the module is shallow.
- Domain terms from repo docs, if any.
- Constraints any new interface must satisfy.
- Dependency category from `deepening-rubric.md`.
- What behavior should move behind the seam.
- What tests should survive internal refactors.

Include a small illustrative code sketch only when it clarifies constraints. Do not present the sketch as the preferred design.

## Parallel Interface Exploration

Spawn independent read-only agents only when alternative interface designs would materially improve the decision. Give each agent the same candidate brief, but a different design constraint:

- Minimal interface: aim for one to three entry points and maximum leverage per entry point.
- Flexible interface: support known variations and extension points without leaking internals.
- Common-caller interface: make the highest-frequency caller trivial and safe.
- Ports-and-adapters interface: use when the candidate crosses a remote-owned or true-external seam.

Each agent should return:

```markdown
## Interface
<entry points, parameters, return values, invariants, ordering, error modes>

## Usage
<how callers use it>

## Hidden Implementation
<what moves behind the seam>

## Dependency Strategy
<dependency category, adapters, test stand-ins>

## Tradeoffs
<depth, locality, weak spots, migration risk>
```

## Compare Designs

Present designs sequentially, then compare them by:

- Depth: how much behavior sits behind the interface.
- Locality: where changes and bugs concentrate.
- Seam placement: whether variation belongs there.
- Test surface: what tests can move to interface-level behavior.
- Migration path: how safely the repo can move from current shape.

Give a recommendation. If a hybrid is stronger than any single proposal, say so and explain the combined interface.

## Handoff To Vertical Slice Planning

After the preferred interface is chosen or recommended, include a `$vertical-slice-planning` handoff brief in the same response. Do not leave the user with only interface options.

The handoff must include:

- Target behavior and interface.
- First tracer-bullet refactor slice.
- Compatibility or migration constraints.
- Tests that prove the deeper module through its interface.
- Files or modules likely to be owned by each implementation lane.
