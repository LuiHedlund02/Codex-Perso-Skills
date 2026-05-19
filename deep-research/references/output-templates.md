# Output Templates

Choose the smallest output that satisfies the user.

## Decision Brief

Use by default.

```markdown
## Answer
<direct answer or recommendation>

## Evidence
- <claim> - <source, date if relevant>
- <claim> - <source, date if relevant>

## Confidence
<High/medium/low. Explain the evidence quality, currentness, and disagreement level.>

## Caveats
- <uncertainty, missing source, conflicting evidence, scope limit>

## Next Steps
- <practical action, follow-up check, or decision step>
```

## Comparison Matrix

Use for vendor, product, library, or policy comparisons.

```markdown
## Recommendation
<best option and why>

| Option | Best For | Evidence | Tradeoffs | Confidence |
| --- | --- | --- | --- | --- |
| <option> | <fit> | <source-backed facts> | <limits> | <high/medium/low> |

## Why Not The Others
- <option>: <short reason>

## Caveats
<uncertainties and what would change the recommendation>
```

## Open-Source Inspiration Brief

Use when researching open-source projects to improve a local app.

```markdown
## Recommendation
<top projects/patterns to study first and why>

## Local Fit
<brief local app shape and decision criteria used>

## Project Patterns
| Project | Pattern To Study | Evidence | Adaptation | Caveats |
| --- | --- | --- | --- | --- |
| <project> | <specific pattern> | <repo/docs/activity/license> | <how to adapt locally> | <limits> |

## What Not To Copy
- <pattern/project risk>

## Research Delegation
- <scout lanes used, or blocker>

## Next Steps
- <vertical-slice or architecture follow-up>
```

Prefer fewer, stronger projects over a long list. Each selected project should map to a concrete local product or architecture improvement.

## Claim Verification

Use when the user asks whether a claim is true.

```markdown
## Verdict
<True / mostly true / mixed / unsupported / false>

## What The Evidence Shows
- <evidence with source and date>

## What Is Inference
- <reasoned conclusion not directly stated by sources>

## Contradictions Or Gaps
- <conflicts, outdated claims, missing evidence>

## Confidence
<high/medium/low and why>
```

## Research Report

Use only when the user asks for a deeper artifact.

```markdown
## Executive Summary
<answer and recommendation>

## Method
<source plan and scope>

## Findings
<grouped findings with citations>

## Evidence Table
<compact source ledger>

## Analysis
<interpretation, tradeoffs, and decision criteria>

## Caveats
<uncertainties and contradictions>

## Next Steps
<actions or additional research>
```
