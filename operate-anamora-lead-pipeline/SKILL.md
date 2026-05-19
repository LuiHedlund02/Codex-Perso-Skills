---
name: operate-anamora-lead-pipeline
description: Operate the local Anamora Lead Intelligence pipeline from any Codex session. Use when the user asks to find leads, run bigger searches, classify/crawl/score/enrich/export leads, inspect lead counts, explain why contacts are missing, create exportable CSVs, tune query quality, or work in/around the product directory <path-to-anamora-lead-pipeline>.
---

# Operate Anamora Lead Pipeline

## Start Here

Work in `<path-to-anamora-lead-pipeline>` unless the user explicitly gives another clone. This is a local TypeScript CLI backed by SQLite:

```powershell
Set-Location "<path-to-anamora-lead-pipeline>"
npm run build
node dist\cli.js --help
```

Read [references/operations.md](references/operations.md) when you need exact commands, count queries, export rules, model/provider notes, or troubleshooting details.

## Operating Rules

- Treat lead production as a stateful local pipeline, not a stateless script. Inspect current DB/export state before running expensive stages.
- Do not print API keys or `.env` contents verbatim. If checking config, print booleans/redacted summaries.
- Prefer `dist\cli.js` after `npm run build`; use `npm run dev -- ...` only when editing source and not yet built.
- Use read-only checks in parallel, but avoid launching multiple write-heavy CLI stages against `leadintel.sqlite`.
- Respect the export gate: CSV rows only contain contact info when a buyer contact has valid email status, source, source URL, lawful basis, and active suppression status.
- Be candid when the user asks for "more leads": discovery/crawl/classification can increase high-score leads, but exportable lead volume is usually limited by enrichment coverage.

## Default Lead Workflow

1. Inspect counts and latest exports.
2. If needed, prune or pause obviously poor query sources before a big discovery run.
3. Run `discover`, then `crawl`.
4. Run `classify`, then `score`.
5. Check high-score rows vs exportable contact coverage.
6. Run `enrich` for high-score rows missing exportable contacts.
7. Export the full high-score CSV and create an exportable-only CSV.
8. Report paths and counts: scored, high-score, exportable, missing contacts, enrichment attempts/credits.

## Parallelism Guidance

- `classify --concurrency N` is useful only when `AI_PROVIDER=openai`.
- If `AI_PROVIDER=pi`, the code forces classifier concurrency to 1 because the Pi session is single-flight.
- `enrich --concurrency N` can run bounded parallel provider requests; use moderate values like 6-8 unless rate limits appear.
- Do not run multiple simultaneous `crawl`, `classify`, `score`, `enrich`, or `export` commands unless you have checked process state and DB lock risk.

## Common Deliverables

For "give me a CSV with exportable leads," produce:

- Full export from `node dist\cli.js export --format csv --min-total 72`.
- Exportable-only CSV filtered to `contact_compliance_status = exportable` and nonblank `buyer_email`.
- A short status summary with exact file paths and row counts.

For "why are contacts missing," inspect:

- high-score count at `scores.total_score >= 72`
- exportable contacts passing the gate
- enrichment attempts by status
- whether companies are unclassified, uncrawled, not high-score, or enriched as `not_found`

## Validation

After source edits, run:

```powershell
npm run typecheck
npm test
npm run build
```

After operational runs, validate with DB counts and CSV row counts before telling the user the export is ready.
