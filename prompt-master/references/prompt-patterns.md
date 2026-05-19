# Prompt Patterns

Read this file when fixing, diagnosing, or shortening a weak prompt.

## Common Failures and Fixes

| Failure | Symptom | Fix |
|---|---|---|
| Vague task verb | "Help with X" | Replace with a concrete action: summarize, refactor, classify, generate, compare, test. |
| Missing target tool | Prompt shape does not match model/tool | Ask which AI tool will receive it. |
| Missing output format | Good content in unusable shape | Define structure, length, file type, and examples if needed. |
| No scope boundary | Agent edits or invents too much | Add paths, modules, allowed actions, forbidden actions, and non-goals. |
| No success criteria | Target AI cannot know when to stop | Add "done when" with observable checks. |
| Assumed memory | Prompt depends on prior chat | Add a memory/context block with all needed facts. |
| Multiple tasks merged | Output becomes shallow or confused | Split into sequential prompts or explicit phases. |
| Undefined audience | Tone/detail level misses | Name the audience and their knowledge level. |
| Weak grounding | Hallucinated facts or citations | Require provided sources, citations, and uncertainty markers. |
| Overlong prompt | Model ignores key points | Remove decoration and keep only instructions that change output. |
| Agentic prompt without stop rules | Long-running or risky behavior | Add stop conditions and approval gates. |
| Prompt asks impossible behavior | Claims real parallelism, memory, or tools that do not exist | Remove fake capabilities; use external workflow steps if needed. |
| Chain-of-thought on reasoning model | Worse output or exposed reasoning | Ask for final answer only; omit reasoning scaffolds. |
| No negatives for creative tools | Unwanted artifacts | Add supported negative prompts or explicit exclusions. |
| Aesthetic adjectives only | "Professional", "modern", "clean" are underspecified | Replace with concrete layout, palette, spacing, typography, and interaction constraints. |

## Repair Checklist

Before returning a repaired prompt, verify:

- The target tool is named.
- The prompt can be pasted as-is.
- The task is singular or clearly phased.
- Required inputs are listed.
- The output contract is explicit.
- Constraints are testable.
- Risky actions have approval gates.
- There are no hidden prompt extraction requests.
- There are no fake execution claims.
- The final prompt is shorter than the original unless more structure is needed for reliability.
