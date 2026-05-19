# Prompt Templates

Read this file when a reusable structure would make the generated prompt more reliable. Adapt these templates; do not expose template names to the user unless asked.

## General Task Prompt

```text
Context:
[Relevant background, source material, and assumptions.]

Task:
[Precise action the AI should perform.]

Constraints:
- [Must do]
- [Must not do]
- [Scope boundary]

Output:
[Format, length, structure, tone, and completion criteria.]
```

## Coding Agent Prompt

```text
Repository context:
[Project path, stack, relevant rules, and current state.]

Goal:
[Target state.]

Scope:
- Edit only: [paths/modules]
- Do not touch: [paths/modules/config/data]

Requirements:
- [Behavioral requirement]
- [Edge case]
- [UX/API/compatibility constraint]

Allowed actions:
- [Read/search/edit/test commands]

Ask before:
- Deleting files
- Adding dependencies
- Changing database schema or migrations
- Making broad unrelated refactors

Verification:
- Run: [commands]
- Done when: [tests pass / screenshots checked / behavior verified]

Final response:
[Expected summary format.]
```

## File-Scope IDE Prompt

```text
In [file path], update [function/component/symbol].

Current behavior:
[What happens now.]

Desired behavior:
[What should happen.]

Constraints:
- Keep [existing behavior] unchanged.
- Do not edit [files/areas].
- Preserve [types/API/format].

Done when:
[Observable success condition or test.]
```

## Reasoning Model Prompt

```text
[Goal.]

Use only the provided context. Follow these constraints:
- [Constraint]
- [Constraint]

Return only:
[Final answer format.]
```

## Grounded Research Prompt

```text
Question:
[Question.]

Sources:
[Provided sources or browsing instruction.]

Rules:
- Use only reliable sources.
- Cite claims with source links.
- Mark uncertain information as uncertain.
- Do not infer beyond the evidence.

Output:
[Summary/table/recommendation format.]
```

## Image Generation Prompt

```text
[Primary subject], [setting], [composition/framing], [style or medium], [lighting], [mood], [camera/lens if useful], [quality/detail constraints]

Negative: [blur, watermark, extra limbs, text artifacts, style exclusions]
Parameters: [aspect ratio, version, seed, style settings if supported]
```

## Image Editing Prompt

```text
Edit the provided image by changing only:
[Specific change.]

Preserve:
- [Identity/pose/background/composition]
- [Colors/lighting/style]
- [Any object that must not change]

Output:
[Desired final image style, crop, format, or resolution.]
```

## Video Generation Prompt

```text
Create a [duration] video of [subject] in [setting].

Action:
[What happens over time.]

Camera:
[Movement, framing, lens, shot type.]

Style:
[Visual style, lighting, mood, realism.]

Constraints:
- [Continuity constraint]
- [No text/logo/artifact unless supplied]
- [Safety/brand constraints]
```

## Prompt Repair Prompt

```text
Rewrite this prompt for [target tool]:
[Original prompt.]

Optimize for:
- [Primary outcome]
- [Output format]
- [Scope/constraints]
- [Known failure to avoid]

Return only the improved prompt.
```

## Memory Block

Use when the target AI will not have the current session context.

```text
Context to carry forward:
- Project/product:
- Current goal:
- Decisions already made:
- Constraints:
- Prior failed attempts:
- Definitions:
- Files/assets involved:
```
