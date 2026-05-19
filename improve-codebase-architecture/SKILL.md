---
name: improve-codebase-architecture
description: Use to find architecture improvement and refactoring opportunities that make a codebase more testable, navigable, and maintainable by deepening shallow modules, clarifying interfaces, improving seams, reducing coupling, and concentrating behavior behind better modules. Use for architecture audits, refactor candidate discovery, testability improvements, AI-navigability improvements, or requests inspired by Matt Pocock's improve-codebase-architecture skill. Do not use for ordinary bug fixes, small local cleanup, or implementation before the user selects a candidate.
---

# Improve Codebase Architecture

Find architecture deepening opportunities: refactors that turn shallow modules into deeper modules with stronger locality, clearer interfaces, better test surfaces, and improved AI navigability. This skill discovers and frames candidates; it does not implement them.

## Boundary

Keep initial architecture discovery read-only. Do not edit code, docs, ADRs, context files, tests, migrations, or generated artifacts while identifying candidates.

Use this workflow before `$vertical-slice-planning`. After the user selects a candidate, turn it into tracer-bullet refactor slices with `$vertical-slice-planning`. Use `$vertical-slice-delivery` only after the user asks to implement.

## Workflow

1. Read project context if present.
   - Inspect `AGENTS.md`, `CONTEXT.md`, `CONTEXT-MAP.md`, `docs/adr/`, package manifests, test configs, and architecture docs when present.
   - If domain docs or ADRs are missing, proceed silently. Do not suggest creating them upfront unless a concrete candidate would benefit from recording a term or decision.
2. Build a compact architecture map.
   - Identify major modules, interfaces, seams, adapters, entrypoints, test surfaces, and cross-module flows.
   - Look for code paths where understanding one behavior requires bouncing across many shallow modules.
   - Check churn, size, TODO/FIXME markers, fragile tests, duplicated orchestration, and hard-to-test paths.
3. Scout selectively.
   - For broad architecture audits in a multi-package, multi-app, or multi-surface repo, spawn read-only `explorer` subagents after the local architecture map.
   - Use at least two to four scout lanes unless the request is scoped to one small subsystem or the repo is too small to benefit.
   - Keep the main session responsible for synthesis, ranking, and verifying weak or surprising claims.
   - Give scouts concrete paths, symbols, and questions.
   - Require file evidence and prohibit edits, formatters, migrations, and cleanup.
4. Identify deepening candidates.
   - Apply the deletion test: if deleting a module makes complexity disappear, it is likely pass-through; if complexity reappears across callers, the module may be earning its keep.
   - Prefer candidates that concentrate behavior behind a smaller interface and improve tests through that interface.
   - Avoid vague "clean architecture" proposals without concrete files and failure modes.
5. Rank candidates.
   - Rank by leverage, locality, test improvement, AI navigability, implementation risk, and fit with existing ADRs or domain language.
   - If a candidate contradicts an ADR, surface it only when the friction is strong enough to justify reopening the decision.
6. Present candidates and next step.
   - Use the candidate output format in `references/output-template.md`.
   - Do not propose final interfaces in the first candidate list.
   - For a selected candidate, either frame an interface-design exploration or hand it to `$vertical-slice-planning` with a compact implementation-planning brief.

## Architecture Language

Use the vocabulary from `references/architecture-language.md` consistently: module, interface, implementation, depth, seam, adapter, leverage, and locality.

Avoid substituting vague terms when the architecture vocabulary is more precise. The point is to make suggestions comparable and easy to reason about.

## References

- Read `references/architecture-language.md` before writing candidate descriptions.
- Read `references/deepening-rubric.md` when evaluating depth, dependencies, seams, adapters, and test strategy.
- Read `references/scout-lanes.md` before spawning architecture scout subagents.
- Read `references/interface-design.md` when the user asks to explore alternative interfaces for a selected candidate.
- Read `references/output-template.md` before returning candidates or a planning handoff.

## Guardrails

- Do not implement during discovery.
- Do not auto-edit `CONTEXT.md`, ADRs, or docs; suggest follow-up updates only when they would prevent future confusion.
- Do not create interfaces for their own sake. One adapter is usually a hypothetical seam; two adapters make the seam real.
- Do not recommend splitting modules just because files are large.
- Do not recommend merging modules just because files are small.
- Do not rank style cleanup above changes that improve leverage, locality, tests, or navigability.
