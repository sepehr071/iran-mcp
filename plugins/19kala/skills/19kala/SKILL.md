---
name: 19kala
description: "Unofficial read-only 19Kala device catalog with prices, availability and specifications. Use when the user asks about 19Kala (19kala.com) or wants electronics, appliances or other goods in Iran."
---

# 19Kala

Unofficial read-only 19Kala device catalog with prices, availability and specifications.

The tools below come from the `19kala-mcp` MCP server. If they are not available, install it with `claude mcp add 19kala -- uvx 19kala-mcp`, or add `"19kala": {"command": "uvx", "args": ["19kala-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `k19_search`: Search with the storefront’s paging and sorting.
- `k19_suggest`: Autocomplete a short name using the store’s search box and current offer labels.
- `k19_categories`: Look up category names in the search page’s selector.
- `k19_product`: Check the default product price against a separate stock request.
- `k19_specs`: Read the product’s grouped specification table.
- `k19_related`: List related cards from the product page, if provided by the store.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KALA19_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Check the product for current stock. Catalog totals precede the local availability filter.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
