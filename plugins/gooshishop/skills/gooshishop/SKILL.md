---
name: gooshishop
description: "Unofficial read-only GooshiShop catalog with phone prices, specifications and available variants. Use when the user asks about GooshiShop (gooshishop.com) or wants electronics, appliances or other goods in Iran."
---

# GooshiShop

Unofficial read-only GooshiShop catalog with phone prices, specifications and available variants.

The tools below come from the `gooshishop-mcp` MCP server. If they are not available, install it with `claude mcp add gooshishop -- uvx gooshishop-mcp`, or add `"gooshishop": {"command": "uvx", "args": ["gooshishop-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `gsh_search`: Search devices by name and optionally storage and budget.
- `gsh_filters`: List storage codes, category counts and Toman price range for a keyword.
- `gsh_product`: Read the catalog's preselected offer, or supply both IDs from gsh_variants for an exact cash quote in Toman.
- `gsh_specs`: Filter hardware specifications by label, group or value.
- `gsh_variants`: List available combinations.
- `gsh_related`: Find alternatives from the product’s recommendation shelf.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `GOOSHISHOP_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Compare cash prices for the same storage, color and warranty combination.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
