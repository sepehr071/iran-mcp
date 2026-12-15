---
name: entekhabcenter
description: "Unofficial read-only Entekhab Center appliance catalog with prices and product specifications. Use when the user asks about Entekhab Center (entekhabcenter.com) or wants electronics, appliances or other goods in Iran."
---

# Entekhab Center

Unofficial read-only Entekhab Center appliance catalog with prices and product specifications.

The tools below come from the `entekhabcenter-mcp` MCP server. If they are not available, install it with `claude mcp add entekhabcenter -- uvx entekhabcenter-mcp`, or add `"entekhabcenter": {"command": "uvx", "args": ["entekhabcenter-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `enc_search`: Search a page of appliances and check current cash prices.
- `enc_suggest`: Find matching brands, categories and quick product suggestions, including unavailable models.
- `enc_product`: Read the default product offer, model, warranty and colors.
- `enc_specs`: Read the grouped specifications.
- `enc_related`: Choose same-brand or same-category recommendations for a product.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ENTEKHABCENTER_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
