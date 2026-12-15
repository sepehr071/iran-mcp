---
name: noormags
description: "Search Persian scholarship on Noormags and browse article, author, journal and issue metadata. Use when the user asks about Noormags Journals (noormags.ir) or wants academic papers, journal issues, conference records or citation metadata in Iran."
---

# Noormags Journals

Search Persian scholarship on Noormags and browse article, author, journal and issue metadata.

The tools below come from the `noormags-mcp` MCP server. If they are not available, install it with `claude mcp add noormags -- uvx noormags-mcp`, or add `"noormags": {"command": "uvx", "args": ["noormags-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `nmg_suggest`: Get matching Persian search suggestions for Noormags.
- `nmg_search`: Search the Noormags index and return articles with author, issue and journal IDs.
- `nmg_article`: Get a Noormags article's authors, journal, page range and Jalali and Gregorian citation dates.
- `nmg_author`: List articles displayed on a public Noormags author page.
- `nmg_journal`: Read journal details, print and electronic ISSNs and an archive of issue IDs.
- `nmg_issue`: List public article entries in one Noormags issue, including front matter when indexed.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `NOORMAGS_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Distinguish article metadata and abstracts from full papers. Do not request restricted files.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
