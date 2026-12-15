---
name: shixon
description: "Unofficial read-only Shixon fashion catalog with prices, sizes, colors and similar styles. Use when the user asks about Shixon (shixon.com) or wants clothes, shoes or bags in Iran."
---

# Shixon

Unofficial read-only Shixon fashion catalog with prices, sizes, colors and similar styles.

The tools below come from the `shixon-mcp` MCP server. If they are not available, install it with `claude mcp add shixon -- uvx shixon-mcp`, or add `"shixon": {"command": "uvx", "args": ["shixon-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `shi_search`: Search by keyword or browse one category with optional price and fashion filters.
- `shi_categories`: Find category names and slugs for shi_search.
- `shi_filters`: Find option IDs for a keyword or category.
- `shi_product`: Inspect one product, current offer, size availability and alternate color codes.
- `shi_similar`: List related product codes and prices.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `SHIXON_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
