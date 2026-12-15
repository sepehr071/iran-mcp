---
name: kojaro
description: "Read-only Kojaro search for Persian destination guides, sights, travel tips and visit details. Use when the user asks about Kojaro travel directory (kojaro.com) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Kojaro travel directory

Read-only Kojaro search for Persian destination guides, sights, travel tips and visit details.

The tools below come from the `kojaro-mcp` MCP server. If they are not available, install it with `claude mcp add kojaro -- uvx kojaro-mcp`, or add `"kojaro": {"command": "uvx", "args": ["kojaro-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `kj_search`: Find guides by place or keyword, sorted by relevance or recency.
- `kj_browse`: Browse the newest attractions, regional guides, trip ideas, tips or accommodation features.
- `kj_discussed`: Read Kojaro's weekly travel discussion ranking.
- `kj_guide`: Read the title, topics and publication dates of a Kojaro travel guide.
- `kj_sections`: Find sections, links and published visit details.
- `kj_related`: Find distinct internal guide links on a Kojaro article page.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KOJARO_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
