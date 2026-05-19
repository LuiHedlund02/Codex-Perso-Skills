# Output Format

Write the final answer as a ranked debt ledger. Keep it concise and evidence-first.

## Ranked Ledger

Use this structure:

```markdown
Delegation status: <sub-agents used with lanes, or blocker that prevented delegation>

**Ranked Debt Ledger**

1. [Priority] [Category] Short finding title
   Evidence: [file/symbol/command evidence]
   Why it matters: [specific impact]
   Risk if ignored: [concrete failure or maintenance cost]
   Fix size: [small | medium | large]
   Next action: [fix now | batch later | investigate first | intentionally ignore]
   Confidence: [high | medium | low]
```

Priority labels:

- P0: Critical risk to security, data integrity, deployability, or core runtime behavior.
- P1: High-leverage debt likely to block or slow near-term work.
- P2: Meaningful debt worth batching when touching the area.
- P3: Low-impact cleanup or optional improvement.

## No Strong Finding Format

When a lane finds no substantial issue, write:

```markdown
[Lane]: No strong finding. Reviewed [scope]. Residual risk: [what was not validated].
```

## Summary Shape

End with a short implementation-oriented summary:

- Top 1-3 fixes to consider first.
- Validation commands that would increase confidence.
- Explicit caveats for areas not reviewed deeply.

Do not include generic cleanup advice, broad rewrite recommendations, or findings without file evidence.
