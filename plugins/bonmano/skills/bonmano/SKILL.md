---
name: bonmano
description: "Unofficial read-only Bonmano catalog with coffee profiles, brewing methods, stock and prices. Use when the user asks about Bonmano (bonmano.com) or wants recipes, food, coffee or groceries in Iran."
---

# Bonmano

Unofficial read-only Bonmano catalog with coffee profiles, brewing methods, stock and prices.

The tools below come from the `bonmano-mcp` MCP server. If they are not available, install it with `claude mcp add bonmano -- uvx bonmano-mcp`, or add `"bonmano": {"command": "uvx", "args": ["bonmano-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `bmn_filters`: List term IDs to filter coffee by caffeine, brewing method, acidity or bean species.
- `bmn_search`: Search Bonmano by name, category, brewing method, caffeine, acidity or species.
- `bmn_categories`: List matching categories and catalog counts for use in bmn_search.
- `bmn_product`: Check stock, prices and bean varieties, brewing methods, tasting notes and package sizes for one product.
- `bmn_compare`: Compare selected products in your order, including prices and attributes.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `BONMANO_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
