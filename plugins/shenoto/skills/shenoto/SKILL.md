---
name: shenoto
description: "Read-only Shenoto Persian podcast channels, episodes, audiobooks and categories. Use when the user asks about Shenoto (shenoto.com) or wants online videos, TV schedules, podcasts, audiobooks or radio archives in Iran."
---

# Shenoto

Read-only Shenoto Persian podcast channels, episodes, audiobooks and categories.

The tools below come from the `shenoto-mcp` MCP server. If they are not available, install it with `claude mcp add shenoto -- uvx shenoto-mcp`, or add `"shenoto": {"command": "uvx", "args": ["shenoto-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `shn_search`: Search one Shenoto catalog for channels, episodes or audiobooks by keyword.
- `shn_categories`: Find podcast categories and subcategories with IDs for shn_browse.
- `shn_browse`: List podcast channels for one Shenoto category.
- `shn_channel`: Return a podcast description, categories, subscribers and listen count.
- `shn_episodes`: List a podcast's episodes with IDs for shn_album.
- `shn_album`: Read an episode or audiobook description, duration and contributor credits.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `SHENOTO_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
