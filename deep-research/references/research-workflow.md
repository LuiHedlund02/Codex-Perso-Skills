# Research Workflow

Use this reference for broad, ambiguous, or high-stakes research tasks.

## Research Brief

Before browsing deeply, write a compact internal brief:

```text
Research question:
Decision supported:
Audience:
Scope:
Time horizon:
Success criteria:
Likely source classes:
Known constraints:
```

If any field materially changes the answer and cannot be inferred, ask the user before continuing.

## Source Plan

Map the research into source lanes:

- Official or primary sources.
- Independent expert analysis.
- Quantitative data, papers, benchmarks, or filings.
- User or practitioner experience.
- Opposing evidence and failure cases.
- Current pricing, policy, or version checks.

Use separate lanes only when they reduce blind spots. For narrow questions, one lane is enough.

For broad comparative research, open-source inspiration scans, vendor comparisons, market maps, or questions spanning three or more source classes, separate lanes are mandatory unless subagents are unavailable or the user explicitly asks for single-agent research.

## Evidence Ledger

Track evidence in this shape when the task is complex:

```markdown
| Claim | Source | Type | Date | Supports | Limits |
| --- | --- | --- | --- | --- | --- |
| <claim> | <link/title> | Primary/Secondary/Anecdotal | <date> | <what it proves> | <scope limits> |
```

Do not include the whole ledger in the final answer unless the user wants auditability.

## Subagent Patterns

Research scout:

```text
Research <source lane> for <question>. Focus on primary or high-quality sources. Return the best sources with links, dates, what each source supports, contradictions, and gaps. Do not produce a final recommendation.
```

Opposing-evidence scout:

```text
Find credible evidence against this tentative conclusion: <conclusion>. Return only sources that materially weaken, qualify, or contradict it, with dates and limitations.
```

Source-quality reviewer:

```text
Review this research brief for weak sourcing, stale claims, unsupported inference, missing primary sources, and citation mismatches. Return prioritized issues and what evidence would fix them.
```

Use fresh reviewers after substantial synthesis, especially for buying decisions, technical recommendations, or high-stakes topics.

## Open-Source Inspiration Scans

Use this workflow when the user asks what open-source projects can inspire a local app, product, architecture, or workflow.

First, map the local product shape:

- Product category and user workflow.
- Core modules, surfaces, and runtime constraints.
- Existing docs, roadmap, pain points, and architecture direction.
- What kind of inspiration is useful: UX patterns, architecture, plugin systems, memory/retrieval, workflows, observability, or testing.

Then spawn read-only scouts by lane:

Project discovery scout:

```text
Find open-source projects relevant to <local app shape>. Focus on active repositories with clear product or architecture overlap. Return project links, license, activity/currentness signals, what each project does well, and why it may or may not inspire this app. Do not make the final recommendation.
```

Product-pattern scout:

```text
Research open-source product and UX patterns relevant to <local workflows>. Focus on screens, workflows, information architecture, onboarding, task tracking, memory surfaces, or inspectability. Return projects, specific patterns, evidence links, and adaptation notes.
```

Architecture-pattern scout:

```text
Research open-source architecture patterns relevant to <local architecture>. Focus on module boundaries, plugin/tool systems, execution runtimes, memory/retrieval layers, local-first storage, background jobs, testing, and observability. Return projects, specific files/docs when available, tradeoffs, and adaptation notes.
```

Adversarial/license scout:

```text
Review the candidate open-source projects for weak fit, stale maintenance, license concerns, architectural mismatch, security/privacy risks, and patterns we should not copy. Return concerns with links and severity.
```

Synthesize into:

- Best projects to study first.
- Pattern to borrow from each.
- What not to copy.
- License or maintenance caveats.
- Concrete next steps for adapting the patterns into local vertical slices.

Do not rank projects only by popularity. Prefer projects with a pattern that maps cleanly to the local app's actual workflow or architecture.

## Adversarial Verification

Before finalizing:

- Check whether the recommendation changes under a different reasonable criterion.
- Search for credible negative evidence, known limitations, failures, or recent changes.
- Verify currentness of pricing, version, policy, availability, and legal claims.
- Confirm that each citation directly supports the sentence it appears beside.
- Label inference clearly when no source states the conclusion directly.

## Currentness Rules

- For news, pricing, product availability, regulations, software versions, public figures, sports, markets, and other changing facts, browse before answering.
- Use exact dates in the final answer when currentness matters.
- If sources disagree because they were published at different times, prefer the latest authoritative source and explain the timeline.
