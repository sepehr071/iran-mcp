---
name: barjil
description: "Unofficial read-only Barjil catalog for nuts, dried fruit, sweets and gift packs. Use when the user asks about Barjil (barjil.com) or wants recipes, food, coffee or groceries in Iran."
---

# Barjil

Unofficial read-only Barjil catalog for nuts, dried fruit, sweets and gift packs.

The tools below come from the `barjil-mcp` MCP server. If they are not available, install it with `claude mcp add barjil -- uvx barjil-mcp`, or add `"barjil": {"command": "uvx", "args": ["barjil-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `bj_search`: Search Barjil by keyword or category with optional stock, discount and price filters.
- `bj_categories`: List matching categories and catalog counts for use in bj_search.
- `bj_product`: Check gift options, packaging, individual prices and price per 100 g where the weight is clear.
- `bj_compare`: Compare selected products in your order, including prices and attributes.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `BARJIL_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
