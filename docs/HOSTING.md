# Hosting on Fly.io (use the journal from an iPad or phone)

The normal setup runs the MCP server on your own computer over stdio. A device that can't run `npx` (an iPad, a phone) needs the journal hosted instead. `agent-trading-journal serve` runs the **dashboard and a remote MCP endpoint on one port**, protected by one secret token.

```
iPad ──▶ Claude app (custom connector) ──▶ https://<app>.fly.dev/mcp/<token>   (agent logs trades)
iPad ──▶ Safari ──────────────────────────▶ https://<app>.fly.dev/              (you view the dashboard)
                                              └─ SQLite + screenshots on a Fly volume (/data)
```

## Deploy from GitHub (no terminal needed)

Works from a browser on an iPad or phone. You need a [Fly.io](https://fly.io) account (a card is required; a 256 MB machine plus a 1 GB volume costs a few dollars a month).

1. **Get a Fly token.** In the Fly dashboard, open your account's Tokens page and create an access token. Copy it.
2. **Add repository secrets.** In the GitHub repo: Settings, Secrets and variables, Actions, then *New repository secret*:
   - `FLY_API_TOKEN`: the token from step 1.
   - `JOURNAL_TOKEN`: your journal password. Make it long and random (at least 16 characters; your password manager's generator is fine) and keep a copy: it is the dashboard password and part of the connector URL.
3. **Add a repository variable** (same page, *Variables* tab): `FLY_APP`, a globally unique app name such as `ace-journal-7k2`. Optionally `FLY_REGION` (for example `lhr`; the default is `iad`).
4. **Merge the pull request** that adds this workflow. GitHub only lists a manually-run workflow once it is on the default branch.
5. **Run it.** Actions tab, *deploy*, *Run workflow*. The first run creates the Fly app and the data volume, sets the token, deploys and checks `/healthz`. The last step prints the live URL. Every later push to `main` redeploys automatically; your data stays on the volume.

If a run fails, the error is in the failing step's log: a missing secret is named explicitly, and a name already taken on Fly means picking a different `FLY_APP`.

## Deploy from a terminal instead

Needs [`flyctl`](https://fly.io/docs/flyctl/install/).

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

- **Rotate the token**: change the `JOURNAL_TOKEN` repository secret and re-run the *deploy* workflow (or `fly secrets set JOURNAL_TOKEN=<new>`), then update the connector URL.
- **Back up**: Fly takes daily volume snapshots (`fly volumes snapshots list`). For a manual copy, `fly ssh sftp get /data/journal.db` while idle (and `journal.db-wal` if it exists).
- **Logs**: `fly logs`. The server does not log request URLs itself, but Fly's proxy may, and the token is in the connector URL: treat that URL as a password.
- **Extra dashboard languages**: put `<code>.json` files in `/data/locales` (see [locales.md](locales.md)).
- **Run locally to try it**: `JOURNAL_TOKEN=some-secret-of-16+chars PORT=8080 npx agent-trading-journal serve`.

## Security notes

- Anyone with the token can read and change the journal. There is a single user and a single secret.
- Always use the `https://` URL. Fly redirects plain HTTP, but a connector should never be set up with `http://`.
- This is a personal journal, not a multi-tenant service. Don't share the token.
