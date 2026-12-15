---
name: vigiato
description: "Read-only Vigiato Persian game reviews, scores, gaming news, cinema, guides and hardware. Use when the user asks about Vigiato (vigiato.net) or wants game and film news, reviews or release dates in Iran."
---

# Vigiato

Read-only Vigiato Persian game reviews, scores, gaming news, cinema, guides and hardware.

The tools below come from the `vigiato-mcp` MCP server. If they are not available, install it with `claude mcp add vigiato -- uvx vigiato-mcp`, or add `"vigiato": {"command": "uvx", "args": ["vigiato-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `vgt_sections`: List editorial sections and IDs for filtering vgt_search by topic.
- `vgt_tags`: Find Vigiato tag IDs by game, franchise or topic name.
- `vgt_search`: Find recent Vigiato articles by keyword, section or tag with IDs for vgt_article.
- `vgt_reviews`: List game reviews with editorial ratings out of five and verdicts where available.
- `vgt_article`: Read an article excerpt, publication details and optional game review score by post ID.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `VIGIATO_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
