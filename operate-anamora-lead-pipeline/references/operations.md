# Anamora Lead Pipeline Operations

## Project

- Directory: `<path-to-anamora-lead-pipeline>`
- Database: `leadintel.sqlite`
- Built CLI: `node dist\cli.js`
- Main source files:
  - `src\cli.ts`: commands and orchestration
  - `src\repository.ts`: SQLite reads/writes and selection predicates
  - `src\exporter.ts`: CSV/JSONL export and contact compliance gate
  - `src\enrichment.ts`: AnyMailFinder waterfall
  - `src\scoring.ts`: deterministic scoring
  - `src\providers\ai.ts`, `src\providers\openai.ts`, `src\providers\pi.ts`: classifier providers

## Config

Required/important `.env` keys:

```dotenv
SERPER_API_KEY=
ANYMAILFINDER_API_KEY=
AI_PROVIDER=pi|openai
PI_MODEL_PROVIDER=openai-codex
PI_MODEL_ID=gpt-5.4-mini
PI_THINKING_LEVEL=medium
OPENAI_API_KEY=
OPENAI_MODEL=gpt-5.4-mini
LEADINTEL_DB=leadintel.sqlite
```

Never echo real keys. To check config safely:

```powershell
@'
const fs=require('fs');
const env=Object.fromEntries(fs.readFileSync('.env','utf8').split(/\r?\n/).filter(Boolean).map(l=>{const i=l.indexOf('='); return [l.slice(0,i), l.slice(i+1)]}));
console.log(JSON.stringify({
  AI_PROVIDER: env.AI_PROVIDER,
  PI_MODEL_PROVIDER: env.PI_MODEL_PROVIDER,
  PI_MODEL_ID: env.PI_MODEL_ID,
  PI_THINKING_LEVEL: env.PI_THINKING_LEVEL,
  OPENAI_MODEL: env.OPENAI_MODEL,
  OPENAI_API_KEY_SET: Boolean(env.OPENAI_API_KEY),
  ANYMAILFINDER_API_KEY_SET: Boolean(env.ANYMAILFINDER_API_KEY),
  SERPER_API_KEY_SET: Boolean(env.SERPER_API_KEY)
}, null, 2));
'@ | node -
```

## Commands

```powershell
npm run build
node dist\cli.js discover --limit 500
node dist\cli.js crawl --limit 1500 --pages 8
node dist\cli.js classify --limit 500 --concurrency 8
node dist\cli.js score
node dist\cli.js review-queue --limit 2500
node dist\cli.js enrich --limit 320 --min-total 72 --concurrency 8
node dist\cli.js export --format csv --min-total 72
node dist\cli.js query-report --min-total 72
node dist\cli.js query-prune-report --min-total 72 --min-runs 1
node dist\cli.js pause-query <id>
node dist\cli.js resume-query <id>
```

Provider caveat:

- With `AI_PROVIDER=pi`, `classify --concurrency N` is forced to 1. Previous failure mode from trying Pi concurrency was: `Agent is already processing. Specify streamingBehavior ('steer' or 'followUp') to queue the message.`
- With `AI_PROVIDER=openai` and `OPENAI_MODEL=gpt-5.4-mini`, classification concurrency has worked after a one-row smoke test.

## Count Checks

Use `better-sqlite3` in read-only mode:

```powershell
@'
const Database = require('better-sqlite3');
const db = new Database('leadintel.sqlite', { readonly: true });
const gate = `p.is_likely_buyer = 1 AND p.email IS NOT NULL AND trim(p.email) <> '' AND p.email_status = 'valid' AND NULLIF(trim(p.email_source), '') IS NOT NULL AND NULLIF(trim(p.contact_source_url), '') IS NOT NULL AND p.lawful_basis IN ('legitimate_interest_b2b','public_b2b_contact') AND COALESCE(p.suppression_status,'active') = 'active'`;
console.log(JSON.stringify({
  companies: db.prepare(`select count(*) total, sum(case when classification_status='ok' then 1 else 0 end) classified, sum(case when classification_status='pending' then 1 else 0 end) pending, sum(case when classification_status='failed' then 1 else 0 end) failed from companies`).get(),
  ready_to_classify: db.prepare(`select count(distinct c.id) count from companies c join pages p on p.company_id=c.id and p.scrape_status='ok' where c.classification_status in ('pending','failed')`).get(),
  crawl_jobs: db.prepare(`select status, count(*) count from crawl_jobs group by status order by status`).all(),
  pages: db.prepare(`select scrape_status, count(*) count from pages group by scrape_status order by scrape_status`).all(),
  scores: db.prepare(`select count(*) scored, sum(case when total_score >= 72 then 1 else 0 end) high_72, sum(case when total_score >= 80 then 1 else 0 end) high_80 from scores`).get(),
  exportable: db.prepare(`select count(*) contacts, count(distinct company_id) companies from people p where ${gate}`).get(),
  high_score_without_exportable: db.prepare(`select count(*) count from companies c join scores s on s.company_id=c.id where s.total_score >= 72 and not exists (select 1 from people p where p.company_id=c.id and ${gate})`).get(),
  enrichment_stats: db.prepare(`select provider, count(*) attempts, sum(case when status='enriched' then 1 else 0 end) enriched, sum(case when status in ('skipped','not_found','non_exportable') then 1 else 0 end) skipped, sum(case when status='failed' then 1 else 0 end) failed, sum(credits_charged) credits from enrichment_attempts group by provider`).all()
}, null, 2));
'@ | node -
```

## Exportable CSV

Full export:

```powershell
node dist\cli.js export --format csv --min-total 72
```

Create exportable-only CSV:

```powershell
$latest = Get-ChildItem exports\leads-*.csv | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$stamp = Get-Date -Format 'yyyy-MM-ddTHH-mm-ss-fff'
$out = Join-Path 'exports' "exportable-leads-$stamp.csv"
Import-Csv $latest.FullName |
  Where-Object { $_.contact_compliance_status -eq 'exportable' -and $_.buyer_email -and $_.buyer_email.Trim() -ne '' } |
  Export-Csv -NoTypeInformation -Encoding UTF8 $out
Write-Output "FULL=$($latest.FullName)"
Write-Output "FULL_ROWS=$((Import-Csv $latest.FullName | Measure-Object).Count)"
Write-Output "EXPORTABLE=$((Resolve-Path $out).Path)"
Write-Output "EXPORTABLE_ROWS=$((Import-Csv $out | Measure-Object).Count)"
```

Export columns that matter for contacts:

- `buyer_name`
- `buyer_title`
- `buyer_email`
- `buyer_email_status`
- `buyer_email_source`
- `buyer_contact_source_url`
- `buyer_lawful_basis`
- `contact_compliance_status`

Rows with `contact_compliance_status=withheld` are high-score leads without an exportable buyer contact.

## Contact Gate

The exporter includes a buyer contact only when a `people` row has:

- `is_likely_buyer = 1`
- nonblank `email`
- `email_status = valid`
- nonblank `email_source`
- nonblank `contact_source_url`
- `lawful_basis in ('legitimate_interest_b2b', 'public_b2b_contact')`
- `suppression_status` null or `active`

Do not bypass this gate unless the user explicitly asks for a non-compliant internal diagnostic export. Be explicit that such an export is not outreach-ready.

## Troubleshooting

If a long command is interrupted or times out:

1. Check whether a process is still running:

```powershell
Get-CimInstance Win32_Process -Filter "name = 'node.exe'" |
  Where-Object { $_.CommandLine -like '*dist\cli.js*' -or $_.CommandLine -like '*dist/cli.js*' } |
  Select-Object ProcessId,CreationDate,CommandLine
```

2. Do not rerun the same writer until you know whether the old process is still active.
3. If a classifier provider failure incorrectly marked many rows failed, inspect error groups before resetting anything:

```powershell
@'
const Database=require('better-sqlite3'); const db=new Database('leadintel.sqlite',{readonly:true});
console.table(db.prepare(`select classification_error error, count(*) count from companies where classification_status='failed' group by classification_error order by count desc limit 10`).all());
'@ | node -
```

4. Reset only known false operational failures, not true classification failures.

## Recent Known Baseline

On 2026-05-18 after a larger run:

- `2,039` companies classified/scored
- `635` high-score leads at `>=72`
- `495` exportable leads with valid buyer contact info
- `140` high-score leads missing exportable contact info
- AnyMailFinder total: `781` attempts, `495` enriched, `286` skipped/not found, `0` failed, `944` credits

Treat this as historical context only. Always re-check the local DB before reporting current numbers.
