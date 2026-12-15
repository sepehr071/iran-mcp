---
name: abzarreza
description: "Unofficial read-only Abzar Reza catalog for hardware, tools, stock and price comparisons. Use when the user asks about Abzar Reza (abzarreza.com) or wants electronics, appliances or other goods in Iran."
---

# Abzar Reza

Unofficial read-only Abzar Reza catalog for hardware, tools, stock and price comparisons.

The tools below come from the `abzarreza-mcp` MCP server. If they are not available, install it with `claude mcp add abzarreza -- uvx abzarreza-mcp`, or add `"abzarreza": {"command": "uvx", "args": ["abzarreza-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `azr_search`: Search Abzar Reza by keyword or category with optional stock, discount and price filters.
- `azr_categories`: List matching categories and catalog counts for use in azr_search.
- `azr_product`: Check stock, prices and power source, voltage, chuck size and warranty for one product.
- `azr_compare`: Compare selected products in your order, including prices and attributes.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ABZARREZA_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
