---
name: golsetan
description: "Unofficial read-only Golsetan catalog for flowers, gifts, prices and delivery windows. Use when the user asks about Golsetan (golsetan.com) or wants electronics, appliances or other goods in Iran."
---

# Golsetan

Unofficial read-only Golsetan catalog for flowers, gifts, prices and delivery windows.

The tools below come from the `golsetan-mcp` MCP server. If they are not available, install it with `claude mcp add golsetan -- uvx golsetan-mcp`, or add `"golsetan": {"command": "uvx", "args": ["golsetan-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `gsn_categories`: List matching categories and catalog counts for use in gsn_search.
- `gsn_search`: Search arrangements and check the current price and shop status for each result.
- `gsn_product`: Inspect seller status and options.
- `gsn_delivery`: List potential delivery days and active local hours for the public storefront location.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `GOLSETAN_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Confirm the selected arrangement and delivery window on Golsetan before relying on availability.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
