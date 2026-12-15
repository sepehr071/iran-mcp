---
name: technosun
description: "Unofficial read-only TechnoSun catalog with retail prices, specifications and comparisons. Use when the user asks about TechnoSun (technosun.ir) or wants electronics, appliances or other goods in Iran."
---

# TechnoSun

Unofficial read-only TechnoSun catalog with retail prices, specifications and comparisons.

The tools below come from the `technosun-mcp` MCP server. If they are not available, install it with `claude mcp add technosun -- uvx technosun-mcp`, or add `"technosun": {"command": "uvx", "args": ["technosun-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `tsn_search`: Search the retail catalog.
- `tsn_filters`: Find IDs and match counts to narrow a keyword search.
- `tsn_suggest`: Return up to limit matches per group.
- `tsn_product`: Read up to 80 grouped specifications and retail variants with seller, warranty and quantity limits.
- `tsn_related`: Find related product IDs and prices from the detail page.
- `tsn_compare`: Compare prices and up to 80 technical fields in input order.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `TECHNOSUN_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
