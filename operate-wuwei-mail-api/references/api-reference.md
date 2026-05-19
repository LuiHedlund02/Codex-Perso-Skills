# Wu Wei Mail External API Reference

Base URL:

```text
<WUWEI_MAIL_BASE_URL>
```

Auth:

```http
Authorization: Bearer <WUWEI_MAIL_API_TOKEN>
Content-Type: application/json
```

Store a workspace-scoped API token in `%USERPROFILE%\.codex\secrets\wuwei-mail-api.env` or provide it through `WUWEI_MAIL_API_TOKEN`.

## Connected Accounts

`GET /api/external/v1/accounts`

Scope: `campaigns:read`

Returns connected workspace email accounts with sendability status:

```json
[
  {
    "id": "...",
    "email": "sender@example.com",
    "display_name": "Sender",
    "provider": "google",
    "provider_email": "sender@example.com",
    "is_active": true,
    "daily_limit": 50,
    "sent_today": 0,
    "health_score": 1.0,
    "warmup_enabled": false,
    "warmup_level": 0,
    "can_send": true,
    "sendability_reason": null
  }
]
```

Use this before assigning senders or sending test emails.

## Campaign Creation And Assignment

`GET /api/external/v1/campaigns`

Scope: `campaigns:read`

Returns all campaigns in the token workspace.

`POST /api/external/v1/campaigns`

Scope: `campaigns:write`

Payload:

```json
{
  "name": "Founder Outreach - Denmark",
  "description": "Agent-created outbound campaign",
  "timezone": "Europe/Copenhagen",
  "send_days": {
    "mon": true,
    "tue": true,
    "wed": true,
    "thu": true,
    "fri": true,
    "sat": false,
    "sun": false
  },
  "send_start_hour": 9,
  "send_end_hour": 17,
  "daily_limit": 50,
  "stop_on_reply": true,
  "track_opens": true,
  "track_clicks": true
}
```

Returns a normal campaign object and auto-creates a `Main Sequence`.

`PATCH /api/external/v1/campaigns/{campaign_id}`

Scope: `campaigns:write`

Payload can include any mutable campaign fields from creation.

`POST /api/external/v1/campaigns/{campaign_id}/leads`

Scope: `campaigns:write`

Payload:

```json
{
  "lead_ids": ["..."]
}
```

`POST /api/external/v1/campaigns/{campaign_id}/leads-from-lists`

Scope: `campaigns:write`

Payload:

```json
{
  "list_ids": ["..."]
}
```

`POST /api/external/v1/campaigns/{campaign_id}/accounts`

Scope: `campaigns:write`

Payload:

```json
{
  "account_ids": ["..."],
  "weights": [1]
}
```

Only account IDs belonging to the same workspace are added.

## Lead Loading

`POST /api/external/v1/leads/upsert-bulk`

Scope: `leads:write`

Payload:

```json
{
  "create_list_name": "Agent Leads",
  "list_id": null,
  "leads": [
    {
      "email": "person@example.com",
      "first_name": "Ada",
      "last_name": "Lovelace",
      "company": "Example Co",
      "title": "Founder",
      "phone": null,
      "linkedin_url": "https://linkedin.com/in/example",
      "website": "https://example.com",
      "city": "Copenhagen",
      "state": null,
      "country": "Denmark",
      "industry": "Software",
      "custom_fields": {
        "source": "agent",
        "segment": "founders"
      }
    }
  ]
}
```

Notes:

- `leads` length is 1 to 5000.
- Emails are normalized to lowercase.
- Existing leads are updated by workspace/email.
- `create_list_name` creates a list when `list_id` is omitted.
- New list memberships trigger list-membership workflows.
- Only newly created leads trigger new-lead workflows.

## Email Copy Loading

`POST /api/external/v1/campaigns/{campaign_id}/copy`

Scope: `campaigns:write`

Payload:

```json
{
  "sequence_id": null,
  "order": 0,
  "wait_days": 0,
  "variants": [
    {
      "name": "A",
      "subject": "Quick question, {{first_name}}",
      "body": "Hi {{first_name}}, ...",
      "weight": 100
    }
  ]
}
```

Notes:

- `variants` length is 1 to 5.
- If `sequence_id` is omitted, the first campaign sequence is used; if none exists, `Main Sequence` is created.
- This creates a new email step and variants; it does not overwrite existing copy.

## Test Send

`POST /api/external/v1/campaigns/{campaign_id}/send-test`

Scope: `campaigns:launch`

Sends a real test email using campaign sequence copy without advancing campaign leads, changing lead state, or incrementing campaign analytics.

Payload to another connected account:

```json
{
  "recipient_account_id": "...",
  "sender_account_id": "...",
  "sequence_id": null,
  "step_id": null,
  "variant_id": null,
  "lead_overrides": {
    "first_name": "Lui",
    "company": "Wu Wei Work"
  },
  "subject_prefix": "[TEST] ",
  "html": true
}
```

Payload to an arbitrary recipient email:

```json
{
  "recipient_email": "test@example.com",
  "sender_account_id": "...",
  "subject_prefix": "[TEST] "
}
```

Notes:

- Provide exactly one of `recipient_account_id` or `recipient_email`.
- If `sender_account_id` is omitted, the API chooses the first sendable campaign account; if none are attached, it chooses the first sendable workspace account.
- If `step_id` or `variant_id` is omitted, the API uses the first email step and first variant.
- Merge tags render from recipient account display name and `lead_overrides`.
- The default subject prefix is `[TEST] ` to avoid confusing test sends with live outreach.

## Campaign Readiness And Control

`POST /api/external/v1/campaigns/{campaign_id}/validate-launch`

Scope: `campaigns:read`

Returns:

```json
{
  "campaign_id": "...",
  "ready": false,
  "blockers": ["No leads assigned", "No sending accounts assigned"],
  "warnings": [],
  "lead_count": 0,
  "account_count": 0,
  "sendable_account_count": 0,
  "variant_count": 1
}
```

`POST /api/external/v1/campaigns/{campaign_id}/launch`

Scope: `campaigns:launch`

- Launches only when validation has no blockers.
- Valid launch statuses are `draft` and `paused`.

`POST /api/external/v1/campaigns/{campaign_id}/pause`

Scope: `campaigns:launch`

## Campaign Status

`GET /api/external/v1/campaigns/{campaign_id}/status`

Scope: `campaigns:read`

Returns:

- `campaign`: campaign object with sequences, steps, and schedule settings.
- `analytics`: campaign stats.
- `lead_status_counts`: counts by campaign-lead status.
- `next_send_at`: earliest pending send time, if any.

## Campaign Lead States

`GET /api/external/v1/campaigns/{campaign_id}/lead-states?skip=0&limit=100`

Scope: `campaigns:read`

Limits:

- `skip >= 0`
- `1 <= limit <= 500`

Returns each campaign lead with:

- `campaign_lead_id`
- `lead_id`
- `email`
- `first_name`
- `last_name`
- `company`
- `status`
- `current_step`
- `next_send_at`
- `created_at`

## Analytics

`GET /api/external/v1/campaigns/{campaign_id}/analytics`

Scope: `analytics:read`

Returns campaign stats including:

- `total_sent`
- `total_opens`
- `total_clicks`
- `total_replies`
- `total_bounces`
- `open_rate`
- `click_rate`
- `reply_rate`
- `bounce_rate`
- `status`

## Developer Token Management

The external API token cannot manage tokens. Token management requires a human JWT:

- `GET /api/developer/tokens`
- `POST /api/developer/tokens`
- `PATCH /api/developer/tokens/{token_id}`
- `DELETE /api/developer/tokens/{token_id}`

Use Settings -> API Access in the UI for normal token management.
