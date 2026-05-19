#!/usr/bin/env python3
"""Small CLI for the Wu Wei Mail external API."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


DEFAULT_SECRET_PATH = Path.home() / ".codex" / "secrets" / "wuwei-mail-api.env"
DEFAULT_BASE_URL = ""


def load_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def credentials(args: argparse.Namespace) -> tuple[str, str]:
    env_file = load_env_file(Path(args.secret_file).expanduser())
    base_url = args.base_url or os.getenv("WUWEI_MAIL_BASE_URL") or env_file.get("WUWEI_MAIL_BASE_URL") or DEFAULT_BASE_URL
    token = args.token or os.getenv("WUWEI_MAIL_API_TOKEN") or env_file.get("WUWEI_MAIL_API_TOKEN")
    if not base_url:
        raise SystemExit(
            "Missing WUWEI_MAIL_BASE_URL. Set it in the environment, pass "
            "--base-url, or add it to the secret file."
        )
    if not token:
        raise SystemExit(
            "Missing WUWEI_MAIL_API_TOKEN. Set it in the environment or "
            f"create {DEFAULT_SECRET_PATH}."
        )
    return base_url.rstrip("/"), token


def read_json_arg(value: str | None) -> Any:
    if value is None:
        return None
    path = Path(value)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8-sig"))
    return json.loads(value)


def request(base_url: str, token: str, method: str, path: str, body: Any = None) -> Any:
    if not path.startswith("/"):
        path = "/" + path
    data = None
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    }
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(base_url + path, data=data, method=method.upper(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            if not raw:
                return {"status": resp.status}
            return json.loads(raw)
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code} {method.upper()} {path}\n{raw}") from exc


def print_json(payload: Any) -> None:
    print(json.dumps(payload, indent=2, sort_keys=True))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Operate Wu Wei Mail's production external API.")
    parser.add_argument("--base-url", default=None)
    parser.add_argument("--token", default=None)
    parser.add_argument("--secret-file", default=str(DEFAULT_SECRET_PATH))
    sub = parser.add_subparsers(dest="command", required=True)

    raw = sub.add_parser("raw", help="Call any API path.")
    raw.add_argument("method")
    raw.add_argument("path")
    raw.add_argument("--json", default=None, help="Inline JSON object/array or path to a JSON file.")

    create_campaign = sub.add_parser("create-campaign", help="Create a campaign draft.")
    create_campaign.add_argument("--file", required=True, help="JSON file or inline JSON with campaign settings.")

    list_campaigns = sub.add_parser("list-campaigns", help="List campaigns in the token workspace.")
    list_campaigns.add_argument("--json", action="store_true", help="Print full JSON instead of a compact table.")

    list_accounts = sub.add_parser("list-accounts", help="List connected email accounts in the token workspace.")
    list_accounts.add_argument("--json", action="store_true", help="Print full JSON instead of a compact table.")

    update_campaign = sub.add_parser("update-campaign", help="Update campaign settings.")
    update_campaign.add_argument("campaign_id")
    update_campaign.add_argument("--file", required=True, help="JSON file or inline JSON with campaign fields.")

    add_leads = sub.add_parser("add-leads", help="Attach lead IDs to a campaign.")
    add_leads.add_argument("campaign_id")
    add_leads.add_argument("--lead-ids", nargs="+", required=True)

    add_lists = sub.add_parser("add-leads-from-lists", help="Attach all leads from one or more lead lists to a campaign.")
    add_lists.add_argument("campaign_id")
    add_lists.add_argument("--list-ids", nargs="+", required=True)

    add_accounts = sub.add_parser("add-accounts", help="Attach sending account IDs to a campaign.")
    add_accounts.add_argument("campaign_id")
    add_accounts.add_argument("--account-ids", nargs="+", required=True)
    add_accounts.add_argument("--weights", nargs="+", type=int, default=None)

    upsert = sub.add_parser("upsert-leads", help="Bulk create/update leads and optionally add them to a list.")
    upsert.add_argument("--file", required=True, help="JSON file containing either a lead array or full request body.")
    upsert.add_argument("--list-id", default=None)
    upsert.add_argument("--create-list-name", default=None)

    copy = sub.add_parser("copy", help="Load email copy into a campaign as a new step.")
    copy.add_argument("campaign_id")
    copy.add_argument("--file", required=True, help="JSON file with variants or full copy request body.")

    test_send = sub.add_parser("test-send", help="Send a campaign sequence test email without advancing campaign leads.")
    test_send.add_argument("campaign_id")
    recipient = test_send.add_mutually_exclusive_group(required=True)
    recipient.add_argument("--recipient-account-id", default=None)
    recipient.add_argument("--recipient-email", default=None)
    test_send.add_argument("--sender-account-id", default=None)
    test_send.add_argument("--sequence-id", default=None)
    test_send.add_argument("--step-id", default=None)
    test_send.add_argument("--variant-id", default=None)
    test_send.add_argument("--lead-overrides", default=None, help="Inline JSON object or path with test merge fields.")
    test_send.add_argument("--subject-prefix", default="[TEST] ")
    test_send.add_argument("--plain-text", action="store_true", help="Send as text/plain instead of HTML.")

    for name in ["status", "analytics", "lead-states", "validate-launch", "launch", "pause"]:
        cmd = sub.add_parser(name)
        cmd.add_argument("campaign_id")
        if name == "lead-states":
            cmd.add_argument("--skip", type=int, default=0)
            cmd.add_argument("--limit", type=int, default=100)

    return parser


def main() -> None:
    args = build_parser().parse_args()
    base_url, token = credentials(args)

    if args.command == "raw":
        payload = request(base_url, token, args.method, args.path, read_json_arg(args.json))
    elif args.command == "create-campaign":
        payload = request(base_url, token, "POST", "/api/external/v1/campaigns", read_json_arg(args.file))
    elif args.command == "list-campaigns":
        payload = request(base_url, token, "GET", "/api/external/v1/campaigns")
        if not args.json:
            rows = [
                {
                    "id": item.get("id"),
                    "name": item.get("name"),
                    "status": item.get("status"),
                    "daily_limit": item.get("daily_limit"),
                }
                for item in payload
            ]
            print_json(rows)
            return
    elif args.command == "list-accounts":
        payload = request(base_url, token, "GET", "/api/external/v1/accounts")
        if not args.json:
            rows = [
                {
                    "id": item.get("id"),
                    "email": item.get("email"),
                    "display_name": item.get("display_name"),
                    "provider": item.get("provider"),
                    "can_send": item.get("can_send"),
                    "sendability_reason": item.get("sendability_reason"),
                }
                for item in payload
            ]
            print_json(rows)
            return
    elif args.command == "update-campaign":
        payload = request(
            base_url,
            token,
            "PATCH",
            f"/api/external/v1/campaigns/{args.campaign_id}",
            read_json_arg(args.file),
        )
    elif args.command == "add-leads":
        payload = request(
            base_url,
            token,
            "POST",
            f"/api/external/v1/campaigns/{args.campaign_id}/leads",
            {"lead_ids": args.lead_ids},
        )
    elif args.command == "add-leads-from-lists":
        payload = request(
            base_url,
            token,
            "POST",
            f"/api/external/v1/campaigns/{args.campaign_id}/leads-from-lists",
            {"list_ids": args.list_ids},
        )
    elif args.command == "add-accounts":
        body = {"account_ids": args.account_ids}
        if args.weights is not None:
            body["weights"] = args.weights
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/accounts", body)
    elif args.command == "upsert-leads":
        body = read_json_arg(args.file)
        if isinstance(body, list):
            body = {"leads": body}
        if args.list_id:
            body["list_id"] = args.list_id
        if args.create_list_name:
            body["create_list_name"] = args.create_list_name
        payload = request(base_url, token, "POST", "/api/external/v1/leads/upsert-bulk", body)
    elif args.command == "copy":
        body = read_json_arg(args.file)
        if isinstance(body, list):
            body = {"variants": body}
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/copy", body)
    elif args.command == "test-send":
        body = {
            "subject_prefix": args.subject_prefix,
            "html": not args.plain_text,
        }
        if args.recipient_account_id:
            body["recipient_account_id"] = args.recipient_account_id
        if args.recipient_email:
            body["recipient_email"] = args.recipient_email
        if args.sender_account_id:
            body["sender_account_id"] = args.sender_account_id
        if args.sequence_id:
            body["sequence_id"] = args.sequence_id
        if args.step_id:
            body["step_id"] = args.step_id
        if args.variant_id:
            body["variant_id"] = args.variant_id
        if args.lead_overrides:
            body["lead_overrides"] = read_json_arg(args.lead_overrides)
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/send-test", body)
    elif args.command == "status":
        payload = request(base_url, token, "GET", f"/api/external/v1/campaigns/{args.campaign_id}/status")
    elif args.command == "analytics":
        payload = request(base_url, token, "GET", f"/api/external/v1/campaigns/{args.campaign_id}/analytics")
    elif args.command == "lead-states":
        query = urllib.parse.urlencode({"skip": args.skip, "limit": args.limit})
        payload = request(base_url, token, "GET", f"/api/external/v1/campaigns/{args.campaign_id}/lead-states?{query}")
    elif args.command == "validate-launch":
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/validate-launch", {})
    elif args.command == "launch":
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/launch", {})
    elif args.command == "pause":
        payload = request(base_url, token, "POST", f"/api/external/v1/campaigns/{args.campaign_id}/pause", {})
    else:
        raise AssertionError(args.command)

    print_json(payload)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
