---
name: zoomg
description: "Read-only Zoomg gaming, technology and cinema articles, reviews and discussion counts. Use when the user asks about Zoomg (zoomg.ir) or wants game and film news, reviews or release dates in Iran."
---

# Zoomg

Read-only Zoomg gaming, technology and cinema articles, reviews and discussion counts.

The tools below come from the `zoomg-mcp` MCP server. If they are not available, install it with `claude mcp add zoomg -- uvx zoomg-mcp`, or add `"zoomg": {"command": "uvx", "args": ["zoomg-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `zg_search`: Search Zoomg by keyword with article paths, author, summary and reading time.
- `zg_latest`: Browse the latest gaming, review, cinema, mobile or hardware articles by section.
- `zg_article`: Read an article excerpt, authors, dates and optional review verdict and score.
- `zg_activity`: Get public counts of comments, likes, questions and answers for a Zoomg article.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ZOOMG_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
