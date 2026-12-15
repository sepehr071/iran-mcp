---
name: gisoom
description: "Find Persian books, national bibliographic records, related authors and publishers on Gisoom. Use when the user asks about Gisoom Book Catalogue (gisoom.com) or wants ebooks, audiobooks or printed books in Iran."
---

# Gisoom Book Catalogue

Find Persian books, national bibliographic records, related authors and publishers on Gisoom.

The tools below come from the `gisoom-mcp` MCP server. If they are not available, install it with `claude mcp add gisoom -- uvx gisoom-mcp`, or add `"gisoom": {"command": "uvx", "args": ["gisoom-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `gis_search`: Get title suggestions and book IDs from Gisoom's quick search widget.
- `gis_lookup`: Find contributor, publisher or subject names and keys for gis_browse.
- `gis_browse`: List books by contributor, publisher or subject with Iranian calendar years and prices in Toman.
- `gis_book`: Get title, ISBNs, credit roles, language, year and page count.
- `gis_record`: Get the national bibliography number, publication statement, notes and subjects when available.
- `gis_related`: List other works, translations, publisher titles or similar subjects.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `GISOOM_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
