# Output Templates

Use these formats for architecture findings and handoffs.

## Candidate List

```markdown
## Architecture Candidates

1. <Candidate title>
   - Files:
   - Problem:
   - Deepening move:
   - Benefits:
   - Test impact:
   - Risk:
   - Suggested next step:
```

Candidate fields:

- Files: concrete files, modules, or symbols that support the finding.
- Problem: the friction caused by shallow modules, leaky interfaces, weak locality, or poor test surface.
- Deepening move: plain-English refactor direction, not a final interface.
- Benefits: explain leverage, locality, testability, and AI navigability.
- Test impact: what can be tested through the future interface and what tests may become obsolete.
- Risk: migration, behavior, compatibility, dependency, or ADR risks.
- Suggested next step: interface exploration, vertical-slice planning, ADR revisit, or no action.

## Selected Candidate Handoff

Use after the user selects one candidate and asks for next-step planning.

```markdown
## Selected Candidate
<candidate and why it matters>

## Current Friction
- <file-backed friction>

## Desired Deepening
- <behavior to move behind the interface>
- <caller knowledge to eliminate>
- <test surface to create>

## Constraints
- <domain terms, ADR constraints, compatibility concerns>
- <dependency category and adapter strategy>

## Vertical Slice Planning Brief
- First tracer bullet:
- Likely slices:
- HITL decisions:
- Parallelization notes:
- Validation gate:
```

## Interface Exploration Summary

Use after running parallel interface-design agents.

```markdown
## Interface Options

### Option A: <name>
- Interface:
- Leverage:
- Locality:
- Test surface:
- Tradeoffs:

### Option B: <name>
- Interface:
- Leverage:
- Locality:
- Test surface:
- Tradeoffs:

## Recommendation
<chosen option or hybrid and why>

## Planning Handoff
<brief for $vertical-slice-planning>
```

## Rejection For Small Tasks

```markdown
This does not need `$improve-codebase-architecture`.

Reason:
<ordinary bug fix, local cleanup, obvious implementation, or no architecture decision>

Do instead:
<short direct next step>
```
