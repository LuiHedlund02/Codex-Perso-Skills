# Output Format

Use this structure by default. Keep findings evidence-backed and concise.

```markdown
## System Map
- Repo shape:
- Main entrypoints:
- Feature areas:
- Pipelines/jobs:
- Existing verification:

## Coherence Summary
- Overall coherence: High | Medium | Low | Blocked | Unknown
- Most coherent paths:
- Least proven paths:
- Main reason for confidence level:

## Discovered Features And Pipelines
| Area | What Exists | Evidence | Verification | Confidence |
| --- | --- | --- | --- | --- |
| <area> | <capability or flow> | <files/symbols/commands> | <tests/checks or none found> | <level> |

## Intended Workflows Inferred
- <workflow>: confirmed or inferred intent, current implemented path, evidence, and unknowns.

## Coherence Gaps
1. <Gap title>
   - Evidence:
   - Why it matters:
   - Confidence:
   - Suggested verification:

## Proposed Simulated Tests
| Scenario | Intent Verified | Setup | Steps | Expected Observations | Mocks/Fixtures | Likely Location | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <name> | <intent> | <setup> | <steps> | <observations> | <fixtures> | <path/test type> | <level> |

## Unknowns And Next Verification
- Unknowns:
- Commands worth running:
- Tests worth implementing first:
```

## Reporting Rules

- Lead with what the system appears able to prove today.
- Separate confirmed facts, inferred intent, and proposed tests.
- Do not include fake percentages unless the repo already defines measurable milestones.
- Mention subagent lanes used and how their findings were synthesized when delegation happened.
- If no subagents were used for a broad audit, explain why.
- Keep proposed tests implementation-ready but do not imply they exist.

## Empty Or Uninspectable Repo

When no source, docs, manifests, tests, scripts, commits, or pipeline definitions are available, use this compact shape instead of the full report:

```markdown
## Coherence Summary
- Overall coherence: Blocked
- Reason: <what is missing>
- Evidence: <commands/files showing the repo is empty or unauditable>

## What Can Be Confirmed
- <repo shell facts only>

## What Cannot Be Assessed
- Product features
- Pipelines/jobs
- Integration boundaries
- Intended workflows
- Product-specific simulated tests

## Next Verification
- <minimum step to provide or locate an inspectable codebase>
```

Do not propose product-specific simulations in this case. Bootstrap checks are acceptable only when clearly labeled as non-product checks.
