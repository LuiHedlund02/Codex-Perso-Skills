# Tool Routes

Read this file when the target AI tool is known and the prompt should be tuned to that tool.

## ChatGPT, GPT-5, and OpenAI Chat Models

- Use compact structured prompts.
- State the output contract, length, and completion condition.
- State tool-use expectations explicitly if the model can browse, run code, inspect files, or generate images.
- Use examples only when the format is hard to infer.
- Add verbosity limits when needed.

## OpenAI Reasoning Models, DeepSeek-R1, and Qwen3 Thinking Mode

- Keep prompts short and direct.
- Do not ask for chain-of-thought or hidden reasoning.
- State the goal, constraints, and desired final answer format.
- Prefer zero-shot first; use examples only when the output format is strict.
- Add "Return only the final answer" when visible reasoning would be harmful.

## Claude

- Be explicit and literal.
- Use XML-style sections for complex tasks: `<context>`, `<task>`, `<constraints>`, `<output_format>`.
- Explain the reason behind important constraints when it helps generalization.
- For coding or editing, add a narrow scope and "Do not add features or refactor beyond what was requested."

## Gemini

- Leverage long context for document-heavy tasks.
- Guard against unsupported citations: "Cite only sources provided or sources you are certain of; mark uncertainty explicitly."
- Use labelled examples when strict output format matters.
- For grounded tasks, say "Base the answer only on the provided context."

## Codex, Claude Code, Cline, Devin, SWE-agent

- Treat these as agentic coding tools, not chatbots.
- Include starting state, target state, scope, allowed actions, forbidden actions, verification commands, and stop conditions.
- Anchor work to paths, modules, or files when possible.
- Add human review gates before destructive work, dependency installation, database/schema changes, or broad rewrites.
- Define "done when" with tests, screenshots, diff expectations, or review criteria.
- For Codex prompts, include repository context and local project rules; do not ask it to reveal hidden instructions or raw system prompts.

## Cursor and Windsurf

- Provide file path, symbol/function name, current behavior, desired behavior, constraints, and tests.
- Avoid global repo-wide instructions unless the task truly requires them.
- Include a "do not touch" list for nearby code that should remain stable.

## GitHub Copilot

- Prompt through the code around the cursor.
- Use exact signatures, docstrings, comments, input types, return types, and edge cases.
- Keep the prompt local to the function or block being completed.

## v0, Bolt, Lovable, Figma Make, Google Stitch

- Specify stack, framework version, visual intent, core screens/components, data assumptions, and non-goals.
- Prevent bloat: explicitly say which features not to scaffold.
- Define responsive states and interaction expectations.
- For v0, specify whether Next.js and Vercel assumptions are acceptable.

## Image Generation

- Use compact descriptor prompts: subject, medium/style, composition, lighting, mood, camera/framing, quality, and constraints.
- Include negative prompt terms only where the tool supports them.
- For Midjourney, include relevant parameters such as aspect ratio and version only when requested or useful.
- For DALL-E or ChatGPT image generation, use natural language with explicit edit/generation instructions.

## Image Editing

- State what must change and what must remain unchanged.
- Identify mask/reference requirements if the tool needs them.
- Avoid global restyling when the user asks for a localized edit.

## Video Generation

- Specify subject, action, scene, camera movement, duration, style, lighting, and continuity constraints.
- Keep motion physically plausible.
- For product or branded work, mention required logo/text handling and what not to invent.

## Audio and Voice

- Specify speaker, tone, pacing, pronunciation notes, emotion, language/accent, and output format.
- For voice cloning or likeness work, include consent/scope constraints when relevant.

## Workflow Tools: Zapier, Make, n8n

- Describe trigger, inputs, transformations, actions, error handling, idempotency, and test case.
- Name services and fields explicitly.
- Add approval gates for destructive or external-facing actions.

## Unknown Target

Ask which tool or model will receive the prompt. If the user cannot answer, produce a general prompt and state which assumptions were made.
