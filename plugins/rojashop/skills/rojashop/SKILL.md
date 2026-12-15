---
name: rojashop
description: "Unofficial read-only RojaShop beauty catalog with tax-inclusive prices, sizes and brands. Use when the user asks about RojaShop (rojashop.com) or wants cosmetics, skin and hair care or perfume in Iran."
---

# RojaShop

Unofficial read-only RojaShop beauty catalog with tax-inclusive prices, sizes and brands.

The tools below come from the `rojashop-mcp` MCP server. If they are not available, install it with `claude mcp add rojashop -- uvx rojashop-mcp`, or add `"rojashop": {"command": "uvx", "args": ["rojashop-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `rjs_search`: Search the public catalog with stock and sale filters.
- `rjs_categories`: Find category and subcategory slugs in the public navigation menu.
- `rjs_category`: Browse a public department or subcategory with availability, sale and order filters.
- `rjs_brands`: Search the bilingual brand directory locally.
- `rjs_brand`: Browse a brand’s product cards, including sold-out items.
- `rjs_product`: Check the selected product’s cash offer, size, packaging and barcode.
- `rjs_compare`: Compare the default offers and package details in input order.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ROJASHOP_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
