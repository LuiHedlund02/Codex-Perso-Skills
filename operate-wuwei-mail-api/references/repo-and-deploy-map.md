# Wu Wei Mail Repo And Deploy Map

## Local Paths

- Repo: `<path-to-wuwei-mail-repo>`
- Skill: `%USERPROFILE%\.codex\skills\operate-wuwei-mail-api`
- Local API secret: `%USERPROFILE%\.codex\secrets\wuwei-mail-api.env`

## Production

- Base URL: `<WUWEI_MAIL_BASE_URL>`
- SSH host: `<deploy-user>@<deploy-host>`
- SSH key: `<path-to-deploy-ssh-key>`
- App root: `/srv/wuwei-mail`
- Compose file: `/srv/wuwei-mail/docker-compose.app.yml`
- Backend source: `/srv/wuwei-mail/backend`
- Frontend source: `/srv/wuwei-mail/frontend`
- Nginx config: `/srv/wuwei-mail/nginx`
- Backups: `/srv/wuwei-mail/.deploy-backups`

## Containers

Run on the server:

```bash
cd /srv/wuwei-mail
docker compose -f docker-compose.app.yml ps
docker compose -f docker-compose.app.yml logs --tail=200 api
docker compose -f docker-compose.app.yml exec -T api alembic current
```

Services:

- `api`: FastAPI backend on container port `8000`.
- `frontend`: Next.js app on container port `3000`.
- `worker`: Celery worker.
- `beat`: Celery beat.
- `postgres`: production Postgres.
- `redis`: production Redis.
- `nginx`: public HTTP/HTTPS proxy.

## Deployment Notes

- Frontend Docker builds require `NEXT_PUBLIC_API_URL` during `next build`; `frontend/Dockerfile` defines `ARG NEXT_PUBLIC_API_URL` and exports it to the builder stage.
- Alembic uses `DATABASE_URL` from `app.config.get_settings()` rather than the hardcoded `alembic.ini` URL.
- Production migration history includes server-side revisions through `023_composio_refs`; the API-token table was applied as `024_add_workspace_api_tokens`.

## Credential Handling

Do not paste bearer tokens into prompts, final answers, git commits, or skill markdown. Use:

```powershell
%USERPROFILE%\.codex\secrets\wuwei-mail-api.env
```

Expected keys:

```text
WUWEI_MAIL_BASE_URL=<WUWEI_MAIL_BASE_URL>
WUWEI_MAIL_API_TOKEN=<WUWEI_MAIL_API_TOKEN>
WUWEI_MAIL_WORKSPACE_ID=...
WUWEI_MAIL_TOKEN_ID=...
WUWEI_MAIL_TOKEN_PREFIX=...
```
