# Leadster DuckDB Schema

## Database

- Default path: `%USERPROFILE%\leads.duckdb`
- Environment override: `DUCKDB_PATH`
- Connection mode: read-only
- Main table observed locally: `leads`

## Observed Columns

```text
first_name VARCHAR
last_name VARCHAR
email VARCHAR
title VARCHAR
seniority VARCHAR
company VARCHAR
industry VARCHAR
company_size VARCHAR
linkedin_url VARCHAR
website VARCHAR
company_linkedin VARCHAR
keywords VARCHAR
technologies VARCHAR
city VARCHAR
state VARCHAR
country VARCHAR
phone VARCHAR
source VARCHAR
company_size_int INTEGER
company_size_min INTEGER
company_size_max INTEGER
```

## Important Mismatch

The `leadster-v2` wrapper currently models a `name` field, but the physical table has `first_name` and `last_name`. For direct SQL, use:

```sql
trim(coalesce(first_name, '') || ' ' || coalesce(last_name, '')) AS name
```

For name filtering:

```sql
WHERE first_name ILIKE ?
   OR last_name ILIKE ?
   OR trim(coalesce(first_name, '') || ' ' || coalesce(last_name, '')) ILIKE ?
```

## Safe Query Pattern

```python
import duckdb

conn = duckdb.connect(db_path, read_only=True)
rows = conn.execute(
    """
    SELECT
      trim(coalesce(first_name, '') || ' ' || coalesce(last_name, '')) AS name,
      email, linkedin_url, phone, title, seniority, company, industry,
      country, city, state, keywords, technologies, company_size
    FROM leads
    WHERE title ILIKE ? AND country ILIKE ?
    LIMIT ?
    """,
    ["%CEO%", "%Denmark%", 10],
).fetchall()
```

Prefer `LIMIT` for every exploratory query. Avoid broad exports unless explicitly requested.
