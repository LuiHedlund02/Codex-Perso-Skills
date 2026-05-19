---
name: operate-wuwei-mail-api
description: Operate the production Wu Wei Mail API as an AI-agent tool. Use when Codex needs to load or update leads, load email copy, manage campaign launch/pause state, inspect campaign status, inspect campaign lead states, fetch analytics, verify API-token access, or document/automate agent workflows against the deployed cold-email platform at <WUWEI_MAIL_HOST>.
---

# Operate Wu Wei Mail API

## Quick Start

Use the bundled helper first:

```powershell
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py list-campaigns
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py list-accounts
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py create-campaign --file campaign.json
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py status <campaign_id>
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py analytics <campaign_id>
python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py validate-launch <campaign_id>
```

The helper reads credentials from:

```text
%USERPROFILE%\.codex\secrets\wuwei-mail-api.env
```

Fallback environment variables:

```text
WUWEI_MAIL_BASE_URL=<WUWEI_MAIL_BASE_URL>
WUWEI_MAIL_API_TOKEN=<WUWEI_MAIL_API_TOKEN>
```

Do not print the token in final answers or commit it to a repository.

## Common Workflow

1. Create or find the campaign:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py list-campaigns
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py create-campaign --file campaign.json
   ```
2. Inspect the campaign before changing it:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py status <campaign_id>
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py analytics <campaign_id>
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py lead-states <campaign_id>
   ```
3. Load or update leads:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py upsert-leads --file leads.json --create-list-name "Agent Leads"
   ```
4. Attach leads and optionally sending accounts:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py list-accounts
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py add-leads-from-lists <campaign_id> --list-ids <list_id>
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py add-accounts <campaign_id> --account-ids <account_id>
   ```
5. Load campaign copy:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py copy <campaign_id> --file copy.json
   ```
6. Validate before launch:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py validate-launch <campaign_id>
   ```
7. Send a test email to a connected recipient account before launch:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py test-send <campaign_id> --recipient-account-id <recipient_account_id> --sender-account-id <sender_account_id>
   ```
8. Launch or pause only when explicitly requested:
   ```powershell
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py launch <campaign_id>
   python %USERPROFILE%\.codex\skills\operate-wuwei-mail-api\scripts\wuwei_api.py pause <campaign_id>
   ```

## References

Read only the reference needed for the task:

- `references/api-reference.md`: endpoint paths, scopes, payloads, examples, and response shapes.
- `references/repo-and-deploy-map.md`: local repo, production server, Docker Compose, migration, and secret locations.

## Operating Rules

- Treat `launch` and `pause` as live production actions. Validate first and state blockers.
- Treat `test-send` as a live email action. It does not advance campaign leads or analytics, but it sends a real email.
- Prefer JSON files for bulk lead or copy payloads instead of large inline shell strings.
- Keep campaign operations workspace-scoped through the bearer token.
- If a request needs UI auth-token management, use the app UI or `/api/developer/tokens` with a human JWT. The bundled API token is for `/api/external/v1`.
- If the secret file is missing, ask for permission to create a new token or use production SSH access to create one for `Wu Wei Work`.
