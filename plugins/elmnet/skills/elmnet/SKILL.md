---
name: elmnet
description: "Search Persian research on Elmnet and check bibliographic records, related works and citations. Use when the user asks about Elmnet Research (elmnet.ir) or wants academic papers, journal issues, conference records or citation metadata in Iran."
---

# Elmnet Research

Search Persian research on Elmnet and check bibliographic records, related works and citations.

The tools below come from the `elmnet-mcp` MCP server. If they are not available, install it with `claude mcp add elmnet -- uvx elmnet-mcp`, or add `"elmnet": {"command": "uvx", "args": ["elmnet-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `elm_search`: Search Persian scholarly documents. lower_bound means there are more results than total.
- `elm_topics`: Return available year and document type counts, plus related and co-occurring keywords for a Persian query.
- `elm_record`: Get title, credited authors and publication metadata.
- `elm_related`: Find related records from the general recommendations for an Elmnet document.
- `elm_citation`: Get Elmnet's preformatted bibliographic reference when supplied.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ELMNET_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Search facets use Jalali years. Keep the publication year as shown and verify citations with the publisher.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
