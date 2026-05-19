#!/usr/bin/env python
"""Read-only helper for querying the local Leadster DuckDB leads database."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any


DEFAULT_DB_PATH = Path.home() / "leads.duckdb"


def load_duckdb() -> Any:
    try:
        import duckdb
    except ModuleNotFoundError as exc:
        raise SystemExit("duckdb is not installed in this Python environment") from exc
    return duckdb


def resolve_db_path(value: str | None) -> Path:
    return Path(value or os.environ.get("DUCKDB_PATH") or DEFAULT_DB_PATH)


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def connect(db_path: Path) -> Any:
    if not db_path.exists():
        raise SystemExit(f"DuckDB database not found: {db_path}")
    return load_duckdb().connect(str(db_path), read_only=True)


def discover_table(conn: Any) -> str:
    rows = conn.execute("SHOW TABLES").fetchall()
    if not rows:
        raise SystemExit("No tables found in DuckDB database")
    return str(rows[0][0])


def schema(args: argparse.Namespace) -> int:
    conn = connect(resolve_db_path(args.db))
    try:
        table = discover_table(conn)
        rows = conn.execute(f"DESCRIBE {quote_identifier(table)}").fetchall()
        payload = {
            "database": str(resolve_db_path(args.db)),
            "table": table,
            "columns": [
                {
                    "name": row[0],
                    "type": row[1],
                    "nullable": row[2],
                }
                for row in rows
            ],
        }
        print(json.dumps(payload, indent=2))
        return 0
    finally:
        conn.close()


def add_ilike(
    conditions: list[str],
    values: list[Any],
    column: str,
    value: str | None,
) -> None:
    if value:
        conditions.append(f"{quote_identifier(column)} ILIKE ?")
        values.append(f"%{value}%")


def build_where(args: argparse.Namespace) -> tuple[str, list[Any]]:
    conditions: list[str] = []
    values: list[Any] = []

    for arg_name, column in [
        ("title", "title"),
        ("seniority", "seniority"),
        ("company", "company"),
        ("industry", "industry"),
        ("country", "country"),
        ("city", "city"),
        ("state", "state"),
        ("technologies", "technologies"),
        ("company_size", "company_size"),
    ]:
        add_ilike(conditions, values, column, getattr(args, arg_name))

    if args.keywords:
        pattern = f"%{args.keywords}%"
        conditions.append(
            "("
            '"title" ILIKE ? OR "company" ILIKE ? OR "industry" ILIKE ? '
            'OR "keywords" ILIKE ? OR "technologies" ILIKE ?'
            ")"
        )
        values.extend([pattern] * 5)

    if args.name:
        pattern = f"%{args.name}%"
        full_name_expr = "trim(coalesce(first_name, '') || ' ' || coalesce(last_name, ''))"
        conditions.append(
            f'("first_name" ILIKE ? OR "last_name" ILIKE ? OR {full_name_expr} ILIKE ?)'
        )
        values.extend([pattern, pattern, pattern])

    if not conditions:
        return "", values
    return "WHERE " + " AND ".join(conditions), values


def search(args: argparse.Namespace) -> int:
    conn = connect(resolve_db_path(args.db))
    try:
        table = quote_identifier(discover_table(conn))
        where_sql, values = build_where(args)
        full_name_expr = "trim(coalesce(first_name, '') || ' ' || coalesce(last_name, ''))"
        columns = [
            "name",
            "first_name",
            "last_name",
            "email",
            "linkedin_url",
            "phone",
            "title",
            "seniority",
            "company",
            "industry",
            "country",
            "city",
            "state",
            "keywords",
            "technologies",
            "company_size",
            "website",
            "source",
        ]
        select_sql = f"""
            SELECT
              {full_name_expr} AS name,
              first_name,
              last_name,
              email,
              linkedin_url,
              phone,
              title,
              seniority,
              company,
              industry,
              country,
              city,
              state,
              keywords,
              technologies,
              company_size,
              website,
              source
            FROM {table}
            {where_sql}
            LIMIT ? OFFSET ?
        """
        count_sql = f"SELECT COUNT(*) FROM {table} {where_sql}"
        total_count = conn.execute(count_sql, values).fetchone()[0]
        rows = conn.execute(select_sql, values + [args.limit, args.offset]).fetchall()
        records = [dict(zip(columns, row)) for row in rows]

        if args.format == "csv":
            writer = csv.DictWriter(sys.stdout, fieldnames=columns, lineterminator="\n")
            writer.writeheader()
            writer.writerows(records)
        else:
            print(
                json.dumps(
                    {
                        "total_count": total_count,
                        "returned": len(records),
                        "limit": args.limit,
                        "offset": args.offset,
                        "leads": records,
                    },
                    indent=2,
                    default=str,
                )
            )
        return 0
    finally:
        conn.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", help="DuckDB path. Defaults to DUCKDB_PATH or ~/leads.duckdb.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("schema", help="Print discovered table and column schema.")

    search_parser = subparsers.add_parser("search", help="Run a bounded lead search.")
    search_parser.add_argument("--title")
    search_parser.add_argument("--seniority")
    search_parser.add_argument("--company")
    search_parser.add_argument("--industry")
    search_parser.add_argument("--country")
    search_parser.add_argument("--city")
    search_parser.add_argument("--state")
    search_parser.add_argument("--keywords")
    search_parser.add_argument("--name")
    search_parser.add_argument("--company-size", dest="company_size")
    search_parser.add_argument("--technologies")
    search_parser.add_argument("--limit", type=int, default=50)
    search_parser.add_argument("--offset", type=int, default=0)
    search_parser.add_argument("--format", choices=("json", "csv"), default="json")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if getattr(args, "limit", 1) < 1:
        parser.error("--limit must be >= 1")
    if getattr(args, "offset", 0) < 0:
        parser.error("--offset must be >= 0")
    if args.command == "schema":
        return schema(args)
    if args.command == "search":
        return search(args)
    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
