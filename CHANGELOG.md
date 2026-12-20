# Changelog

## Unreleased

- Hosted mode: `agent-trading-journal serve` runs the dashboard and a remote MCP endpoint (`/mcp`, Streamable HTTP) behind a token. Dockerfile, `fly.toml` and [docs/HOSTING.md](docs/HOSTING.md) for Fly.io, plus a `deploy` GitHub Actions workflow that creates the app and volume and deploys without a terminal.
- `add_screenshot` accepts `image_base64` (needed when hosted).
- Fix: `/api/risk` without an account returns 400 instead of 500.

## 0.1.0 (2026-09-24)

First public release.

- MCP server with 32 tools and 4 workflow prompts (onboarding, log trade from screenshot, weekly review, pre-session check).
- Onboarding interview that turns the trader's own strategy into custom fields and a rule checklist; strategies are versioned.
- R-based stats: per-field breakdowns, rule adherence (expectancy when rules are followed vs broken), daily calendar, streaks, MAE/MFE, Edge Score R1.
- Account risk guard for prop-firm style limits (`check_risk`).
- Statement import (MetaTrader 4/5, TradingView, IBKR, NinjaTrader, Tradovate and more) via `@luxalgo/journal-importers`.
- Markdown review export; local dashboard (EN/VI); demo data; CLI (`mcp`, `dashboard`, `demo`, `import`, `setup`).
