---
name: deep-research
description: Use for general web research that needs source-backed synthesis, current information, evidence comparison, claim verification, vendor or market analysis, technical option research, policy or regulatory research, open-source project inspiration scans, or a decision brief with citations. Emphasize primary sources, dated evidence, confidence levels, contradictions, and adversarial verification. Do not use for simple factual lookups or tasks that can be answered from local repo context alone.
---

# Deep Research

Produce source-backed research that helps the user make a decision. Optimize for evidence quality, synthesis, and uncertainty management rather than browsing volume.

## Research Triage

Use this skill when the task needs current or source-sensitive evidence, conflicting claims reconciled, vendor or option comparison, market or policy research, technical option research, or a recommendation with citations.

Do not use it for simple factual lookups, local repo questions, tasks already answered by supplied documents, or questions where a short direct answer is enough.

For broad comparative research, open-source inspiration scans, vendor comparisons, market maps, or research spanning three or more source categories, subagents are mandatory after the initial research brief and local context map. Use scouts to cover independent source lanes, then synthesize centrally.

Do not continue as a single-agent deep research pass in these cases unless one of these blockers applies:

- The subagent tool is unavailable or the active agent limit prevents spawning.
- The research question is narrow enough that one source class is clearly sufficient.
- The user explicitly asks for single-agent research.

If a blocker applies, state it clearly in the final answer under "Research delegation."

Before researching heavily:

- Identify the decision, claim, or question the research must answer.
- Define the time horizon, geography, domain, audience, and decision criteria when they matter.
- Decide whether browsing is mandatory because the topic is current, niche, high-stakes, or citation-sensitive.
- Ask only for missing intent that materially changes the research plan.

## Workflow

1. Frame the research question.
   - State the answerable question and the likely decision it supports.
   - Separate must-answer questions from nice-to-have context.
   - Name assumptions when the user has not specified scope.
2. Build a source plan.
   - Prefer primary sources: official docs, standards, laws, filings, datasets, papers, product pages, changelogs, pricing pages, and direct statements.
   - Use secondary sources for orientation, disagreement discovery, and expert context.
   - For technical research, use official documentation, source repos, release notes, papers, benchmarks with methodology, and issue trackers before blog summaries.
   - For high-stakes medical, legal, financial, or regulatory claims, browse and use authoritative sources.
3. Gather evidence.
   - Track publication or update dates for time-sensitive claims.
   - Record source type, relevance, direct evidence, and limitations.
   - Capture contradictions instead of smoothing them over.
   - Separate source claims from inference.
4. Use subagents for broad research lanes.
   - For broad comparative research, open-source inspiration scans, vendor comparisons, market maps, or three-or-more source categories, spawn read-only research scouts before final synthesis.
   - Spawn scouts for independent source lanes, such as official/source repos, product patterns, architecture patterns, community usage, licensing, papers, regulations, or opposing evidence.
   - Spawn a fresh reviewer for fact-checking, source-quality review, or adversarial counterevidence on substantial research.
   - Do not spawn agents for narrow lookups or when one source class is clearly sufficient.
5. Synthesize.
   - Answer directly before presenting evidence.
   - Compare options against the user's criteria.
   - State confidence as high, medium, or low with the reason.
   - Include caveats, missing evidence, and known disagreements.
6. Verify before finalizing.
   - Re-check the strongest claims against primary or independent sources.
   - Confirm dates, currentness, pricing, names, versions, and legal or policy details.
   - Remove weak claims that cannot be sourced.
   - Avoid citation theater: every citation should support the sentence it is attached to.

## Output Standard

Use a concise decision brief by default:

```markdown
## Answer
<direct answer or recommendation>

## Evidence
- <key evidence with citation and date when relevant>

## Confidence
<high/medium/low with why>

## Caveats
<uncertainties, conflicts, missing data>

## Next Steps
<practical follow-up actions>
```

Use a longer research report only when the user asks for depth, auditability, or a reusable artifact.

Read:

- `references/source-quality-rubric.md` when ranking or challenging sources.
- `references/research-workflow.md` when planning larger research tasks or subagent lanes.
- `references/output-templates.md` when choosing the final deliverable format.

## Guardrails

- Do not present stale facts as current.
- Do not treat SEO summaries, listicles, or unsourced blog posts as authority when primary evidence exists.
- Do not overstate certainty when sources conflict or coverage is thin.
- Do not bury the recommendation under a source dump.
- Do not use citations that merely mention the topic but do not support the claim.
- Do not quote long passages; summarize and cite instead.
