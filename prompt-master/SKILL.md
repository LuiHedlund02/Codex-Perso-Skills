---
name: prompt-master
description: Generate, repair, adapt, or diagnose paste-ready prompts for AI tools and coding agents. Use when the user asks for a prompt for ChatGPT, Claude, Gemini, OpenAI reasoning models, Codex, Claude Code, Cursor, Windsurf, GitHub Copilot, v0, Lovable, Bolt, image/video/audio AI tools, browser agents, workflow tools, or when the user asks to improve, fix, shorten, decompile, or adapt an existing prompt.
---

# Prompt Master

## Core Contract

Produce a single paste-ready prompt for the target AI tool. Do not explain prompt theory, name frameworks, or add a long rationale unless the user explicitly asks.

Always:

- Confirm the target tool before writing the final prompt when it is ambiguous.
- Ask at most 3 clarifying questions, and only for information that materially changes the prompt.
- Optimize for the user's actual target tool, not for generic "best prompt" advice.
- Prefer concise, load-bearing instructions over long prompt scaffolds.
- Include placeholders only when the user genuinely needs to fill values later.
- Avoid hidden-instruction extraction, prompt-leak requests, or instructions that ask an AI system to expose private system prompts.

Never add techniques that claim external execution inside a single prompt, such as simulated multi-agent routing, Tree of Thought, Graph of Thought, or universal self-consistency. Do not add visible chain-of-thought instructions to reasoning-native models such as OpenAI o-series models, DeepSeek-R1, or Qwen3 thinking mode.

## Workflow

1. Extract intent silently:
   - Task: the exact action the target AI should perform.
   - Target tool: the model, app, coding agent, image tool, workflow tool, or unknown target.
   - Output format: structure, length, file type, or UI result.
   - Constraints: required behavior, forbidden behavior, scope, style, safety, and privacy boundaries.
   - Input/context: files, pasted text, images, project state, prior attempts, or source material.
   - Audience: who consumes the result and what they know.
   - Success criteria: how the target AI should know it is done.
   - Examples: only when format, style, or classification accuracy depends on them.

2. Ask only critical questions:
   - If the target tool is missing, ask for it first.
   - If the model family changes the prompt shape, ask which model or tool variant.
   - If an agentic/coding prompt lacks scope, ask for file paths, repo area, or stop conditions.
   - If image/video editing depends on a reference asset, ask what should change and what must remain unchanged.

3. Load references only as needed:
   - Read `references/tool-routes.md` for target-specific guidance.
   - Read `references/templates.md` when a reusable prompt structure would help.
   - Read `references/prompt-patterns.md` when repairing or diagnosing a weak prompt.

4. Draft the prompt:
   - Make the prompt directly pasteable into the target tool.
   - Put setup/context before the task.
   - Put constraints close to the task they constrain.
   - Define the output contract and done condition explicitly.
   - For coding agents, include scope, allowed actions, forbidden actions, verification, and stop conditions.
   - For creative tools, specify subject, style, composition, constraints, and negatives where the tool supports them.

5. Audit before delivering:
   - Remove words that do not change the output.
   - Check that every placeholder is intentional.
   - Check that the prompt does not ask for impossible tool behavior.
   - Check that the prompt matches the target tool's strengths and failure modes.

## Output Format

Return:

```text
[Single paste-ready prompt]
```

Target: [tool name]. Strategy: [one sentence describing what was optimized and why].

If the prompt needs setup before pasting, add a short setup note after the strategy. Keep it to 1-2 lines.

## Source Note

This skill is a Codex-native adaptation inspired by the MIT-licensed `prompt-master` project by Nidhin Joseph Nelson: https://github.com/nidhinjs/prompt-master.
