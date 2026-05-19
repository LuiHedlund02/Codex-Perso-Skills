---
name: use-leadster-duckdb
description: Use when Codex needs to inspect, query, validate, export, or reason about the local Leadster DuckDB B2B leads database in the leadster-v2 repo, including people searches by title, seniority, company, industry, location, technologies, keywords, or schema checks for %USERPROFILE%\leads.duckdb / DUCKDB_PATH.
---

# Use Leadster DuckDB

## Overview

Use the local DuckDB lead database as a read-only source for people/lead searches and schema inspection. Prefer this skill over ad hoc SQL when the user asks to find leads from the DB, check available fields, debug DuckDB search behavior, or export bounded query results.

## Workflow

1. Resolve the database path from `DUCKDB_PATH`; if unset, use `%USERPROFILE%\leads.duckdb` or `%USERPROFILE%\leads.duckdb`.
2. Connect with DuckDB `read_only=True`.
3. Inspect schema before assuming columns if the task depends on exact field names.
4. Use parameterized filters, not string-built user values.
5. Keep result sets bounded. Default to small samples, and only export larger CSVs when the user asks.

## Repo Integration

In `leadster-v2`, the app wrapper lives at `backend/app/tools/duckdb_lookup.py` and the chat capability at `backend/app/capabilities/duckdb_search.py`.

The current local database table is `leads`. It uses `first_name` and `last_name`; it does not have a physical `name` column. If app code selects or filters `name`, synthesize it from `first_name` and `last_name`.

For direct CLI usage from `backend`:

```powershell
leadagent-agent people search --title "CEO" --country "Denmark" --limit 10 --output csv
leadagent-agent tools run duckdb_lookup --input-json '{"title":"CEO","country":"Denmark"}' --output csv
```

If those return counts but empty rows, check for the `name` column mismatch in the wrapper.

## Helper Script

Use `scripts/query_leads.py` for reliable bounded searches and schema checks without retyping connection code:

```powershell
python %USERPROFILE%\.codex\skills\use-leadster-duckdb\scripts\query_leads.py schema
python %USERPROFILE%\.codex\skills\use-leadster-duckdb\scripts\query_leads.py search --title "CEO" --country "Denmark" --limit 10 --format csv
```

The script:

- Opens the DB read-only.
- Discovers the first table via `SHOW TABLES`.
- Synthesizes `name` from `first_name` and `last_name`.
- Supports filters for title, seniority, company, industry, country, city, state, keywords, technologies, company size, and name.
- Emits JSON by default or CSV with `--format csv`.

## References

Read `references/schema.md` when you need the expected table columns, known app mismatch, or safe SQL examples.
