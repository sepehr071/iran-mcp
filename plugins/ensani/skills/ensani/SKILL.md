---
name: ensani
description: "Search Persian humanities papers on Ensani and explore authors, subjects and journal issues. Use when the user asks about Ensani Humanities Research (ensani.ir) or wants academic papers, journal issues, conference records or citation metadata in Iran."
---

# Ensani Humanities Research

Search Persian humanities papers on Ensani and explore authors, subjects and journal issues.

The tools below come from the `ensani-mcp` MCP server. If they are not available, install it with `claude mcp add ensani -- uvx ensani-mcp`, or add `"ensani": {"command": "uvx", "args": ["ensani-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ens_search`: Search Persian humanities article titles and return IDs, authors, journal issues and subject tags.
- `ens_article`: Read article metadata, DOI, subject tags and the beginning of a public abstract.
- `ens_author`: List Ensani publications for one author, by date or view count.
- `ens_tag`: Find articles linked to a subject tag returned by ens_article or ens_search.
- `ens_issue`: List the articles in an Ensani journal issue and return its journal ID.
- `ens_journal`: Read publication details and issue IDs for an Ensani journal.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ENSANI_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Use the public record for bibliographic details. Do not claim to have read the full paper.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
