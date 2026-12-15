---
name: mosbatesabz
description: "Unofficial read-only Mosbat-e Sabz product catalog with brands, package sizes and prices. Use when the user asks about Mosbat-e Sabz (mosbatesabz.com) or wants doctors, clinics, labs, appointments or pharmacy products in Iran."
---

# Mosbat-e Sabz

Unofficial read-only Mosbat-e Sabz product catalog with brands, package sizes and prices.

The tools below come from the `mosbatesabz-mcp` MCP server. If they are not available, install it with `claude mcp add mosbatesabz -- uvx mosbatesabz-mcp`, or add `"mosbatesabz": {"command": "uvx", "args": ["mosbatesabz-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `msz_search`: Search Mosbat-e Sabz by keyword or category with optional stock, discount and price filters.
- `msz_categories`: List matching categories and catalog counts for use in msz_search.
- `msz_product`: Check stock, prices and brand, package size, container and manufacturer for one product.
- `msz_compare`: Compare selected products in your order, including prices and attributes.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `MOSBATESABZ_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Use product listings for price and package comparisons only. Do not recommend a treatment or dose.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
