---
name: football360
description: "Read-only Football 360 competitions, tables, fixtures, results and Persian news. Use when the user asks about Football 360 (football360.ir) or wants live scores, league tables, fixtures or sports news in Iran."
---

# Football 360

Read-only Football 360 competitions, tables, fixtures, results and Persian news.

The tools below come from the `football360-mcp` MCP server. If they are not available, install it with `claude mcp add football360 -- uvx football360-mcp`, or add `"football360": {"command": "uvx", "args": ["football360-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `f360_competitions`: Find Football 360 competitions with current season IDs for fixtures and tables.
- `f360_season`: Check season dates, competition format and whether a standings table is available.
- `f360_standings`: Read each stage's standings, points, goal difference and recent form in source order.
- `f360_matches`: List Tehran kickoffs, newest first for finished games and earliest first otherwise.
- `f360_news`: Get recent Football 360 headlines with publication times and article links.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `FOOTBALL360_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
