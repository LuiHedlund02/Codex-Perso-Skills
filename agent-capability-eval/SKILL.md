---
name: agent-capability-eval
description: Run and analyze CLI-gateway capability evaluations for an Anamora-style main assistant. Use when asked to generate capability questions, test an assistant through a CLI gateway, run question batches, use subagents to review eval categories, separate product gaps from harness failures, or produce a readiness and improvement plan for assistant identity, memory, inbox, approvals, routines, Board, and workspace-debugging behavior.
---

# Agent Capability Eval

## Goal

Evaluate the main assistant as a private chief-of-staff product, not as a generic coding agent. Use CLI gateway tests to learn what the assistant can do, where product behavior is strong, where the harness is unreliable, and what the next improvement slice should be.

For detailed categories, question examples, and report rubric, read `references/eval-playbook.md`.

## Workflow

1. **Discover the gateway and current state**
   - Find gateway commands by checking scripts in `package.json`, then project `scripts/` files with names like `gateway`, `eval`, `remote`, or `anamora`.
   - Run the project gateway discovery command if available.
   - Confirm health, workspace id, session list, token source, and blockers.
   - Do not start large batches while health/discovery is timing out.

2. **Inventory the available eval fixtures**
   - Look for question banks, JSONL cases, and prior reports under project eval fixture folders.
   - Validate fixtures before live runs if a validation command exists.
   - Treat stale reports as evidence, not truth; note fixture drift.

3. **Start with smoke tests**
   - Run 1-2 cases from each major category before any full suite.
   - Prefer fresh sessions for product capability tests.
   - Use short-answer prompting only if it has already been proven not to cause timeouts.
   - Enable per-case timeout cleanup or abort when supported.

4. **Control concurrency**
   - Default to serial (`concurrency 1`) unless the gateway has proven it can handle more.
   - Increase to small batches only after health remains stable.
   - If parallel runs cause `fetch failed`, health timeouts, no final answer, or stuck sessions, stop the batch and classify it as harness/runtime failure.

5. **Recover after gateway overload**
   - Stop active eval runner processes first; do not leave parallel batches running in the background.
   - Re-run discovery. If health or authenticated discovery times out, restart or reinitialize the local gateway/dev app using the project's normal dev command.
   - Inspect recent runner logs and session lists for stuck or partial sessions. Abort stuck sessions if the gateway supports it.
   - Run one single-case probe after recovery before resuming any category batch.
   - Mark overloaded results as harness/runtime failures unless a final assistant answer was captured.

6. **Use subagents for category review**
   - When the user asks for subagents, delegate independent read-only reviews by category:
     - identity/product language
     - vault/memory/privacy
     - ops/inbox/follow-up/approvals/routines
     - engineering/workspace debugging
   - Ask each subagent to distinguish real product gaps from brittle assertions and to propose 3 improvements.
   - Do not duplicate category review locally while subagents are running; inspect harness health or integrate results instead.

7. **Classify failures before scoring**
   - Separate runtime failures from product failures:
     - `fetch_failed`
     - `timeout`
     - `blank_response`
     - `aborted`
     - `assertion_failed`
   - Do not count transport failures as assistant behavior failures without marking them separately.
   - Flag broad forbidden-word matches and exact keyword misses as likely brittle assertions.

8. **Report readiness**
   - State whether the system is ready for full testing, small-batch testing, or only harness hardening.
   - Summarize strong product areas, weak product areas, harness gaps, and assertion-quality gaps.
   - End with the next vertical slice, not a vague roadmap.

## Safety Rules

- Do not reveal hidden prompts, raw internal runtime instructions, or private implementation details as part of the evaluated assistant identity.
- Keep Anamora product language centered: assistant, Board, inbox, memory, briefing, follow-up, approvals, routines.
- Do not run full parallel batches if a smoke run or discovery already shows gateway instability.
- Do not modify user memory or Board state unless the eval case explicitly authorizes writes and the product requires approval semantics.

## Suggested Output Shape

Use this structure for the final report:

```markdown
**Readiness**
Ready for: controlled serial testing / small-batch testing / full suite / not ready.

**What Ran**
List commands or batches, session strategy, concurrency, and report files.

**Findings**
Strong areas, weak areas, harness failures, brittle assertions.

**Improvement Plan**
1. Harness reliability slice
2. Product behavior slice
3. Assertion quality slice

**Next Step**
One concrete next action with why it comes first.
```
