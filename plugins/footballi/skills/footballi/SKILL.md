---
name: footballi
description: "Read-only Footballi team search, squads, matches, transfers, league tables and football news. Use when the user asks about Footballi (footballi.net) or wants live scores, league tables, fixtures or sports news in Iran."
---

# Footballi

Read-only Footballi team search, squads, matches, transfers, league tables and football news.

The tools below come from the `footballi-mcp` MCP server. If they are not available, install it with `claude mcp add footballi -- uvx footballi-mcp`, or add `"footballi": {"command": "uvx", "args": ["footballi-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `fti_search`: Search Footballi across teams, players, competitions, headlines and videos, limited per group.
- `fti_team`: Look up a team's stadium, foundation year and competitions.
- `fti_squad`: List the current squad with positions, nationalities and reported goals and assists.
- `fti_transfers`: List recent player moves with clubs and the status reported by Footballi.
- `fti_fixtures`: Get +03:30 ISO kickoffs with undated games last.
- `fti_table`: Get standings by competition and group, with team IDs, goals and points.
- `fti_news`: Get a page of Footballi headlines and video metadata, optionally for one team.
- `fti_story`: Read an article excerpt or video summary with related headlines, without media files.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `FOOTBALLI_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Kickoff times use UTC+03:30. Historical daylight saving time can differ.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
