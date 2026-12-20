# Hosting on Fly.io (use the journal from an iPad or phone)

The normal setup runs the MCP server on your own computer over stdio. A device that can't run `npx` (an iPad, a phone) needs the journal hosted instead. `agent-trading-journal serve` runs the **dashboard and a remote MCP endpoint on one port**, protected by one secret token.

```
iPad ──▶ Claude app (custom connector) ──▶ https://<app>.fly.dev/mcp/<token>   (agent logs trades)
iPad ──▶ Safari ──────────────────────────▶ https://<app>.fly.dev/              (you view the dashboard)
                                              └─ SQLite + screenshots on a Fly volume (/data)
```

## Deploy

Needs [`flyctl`](https://fly.io/docs/flyctl/install/) and a Fly.io account (a card is required; a 256 MB machine plus a 1 GB volume costs a few dollars a month).

```bash
git clone <this repo> && cd <this repo>
fly auth login

# 1. pick a unique app name: edit `app = "..."` in fly.toml, then
fly launch --no-deploy --copy-config

# 2. a volume for the database (one machine, one volume)
fly volumes create journal_data --size 1

# 3. the secret: long and random. Save it in your password manager.
fly secrets set JOURNAL_TOKEN="$(openssl rand -hex 24)"

# 4. ship it (--ha=false: SQLite needs exactly one machine)
fly deploy --ha=false
```

Check it: `curl https://<app>.fly.dev/healthz` prints `ok`.

## Connect

- **Dashboard**: open `https://<app>.fly.dev/` in Safari. The browser asks for a login: any username, and the token as the password.
- **Agent**: in the Claude app, add a custom connector (Settings → Connectors) with the URL
  `https://<app>.fly.dev/mcp/<token>`.
  The token is in the URL because custom-connector forms usually have no header field. Clients that can send headers should use `https://<app>.fly.dev/mcp` with `Authorization: Bearer <token>`.
- Then say *"Set up my trading journal"* and the onboarding interview runs as usual.

Any MCP client that supports remote (Streamable HTTP) servers works the same way.

## What's different when hosted

| | Local (stdio) | Hosted |
|---|---|---|
| Screenshots | `add_screenshot` copies a file by path | the agent sends the image as `image_base64`. Chat images are not files on the server, so very large ones can fail; keep them small |
| `import_statement` | available | not available (no file access on the host) |
| `export_review`, `export_strategy` | can write a file | return the text only (`path` is refused) |
| Dashboard tools | `start_dashboard` ... | not exposed (the dashboard is always on) |
| Auth | none (localhost only) | one token, with failed attempts throttled per IP |

The agent never calls an LLM from the server; nothing leaves the volume except what you view or the agent reads.

## Operations

- **Rotate the token**: `fly secrets set JOURNAL_TOKEN=<new>` (restarts the app), then update the connector URL.
- **Back up**: Fly takes daily volume snapshots (`fly volumes snapshots list`). For a manual copy, `fly ssh sftp get /data/journal.db` while idle (and `journal.db-wal` if it exists).
- **Logs**: `fly logs`. The server does not log request URLs itself, but Fly's proxy may, and the token is in the connector URL: treat that URL as a password.
- **Extra dashboard languages**: put `<code>.json` files in `/data/locales` (see [locales.md](locales.md)).
- **Run locally to try it**: `JOURNAL_TOKEN=some-secret-of-16+chars PORT=8080 npx agent-trading-journal serve`.

## Security notes

- Anyone with the token can read and change the journal. There is a single user and a single secret.
- Always use the `https://` URL. Fly redirects plain HTTP, but a connector should never be set up with `http://`.
- This is a personal journal, not a multi-tenant service. Don't share the token.
