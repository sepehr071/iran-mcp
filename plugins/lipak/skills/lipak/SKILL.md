---
name: lipak
description: "Unofficial read-only Lipak catalog with electronics prices, variants, specs and alternatives. Use when the user asks about Lipak (lipak.com) or wants electronics, appliances or other goods in Iran."
---

# Lipak

Unofficial read-only Lipak catalog with electronics prices, variants, specs and alternatives.

The tools below come from the `lipak-mcp` MCP server. If they are not available, install it with `claude mcp add lipak -- uvx lipak-mcp`, or add `"lipak": {"command": "uvx", "args": ["lipak-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `lp_search`: Search the full Lipak catalog with optional budget, category and availability filters.
- `lp_product`: Check one product’s brand, highlights, colors, guarantees and cash offers.
- `lp_specs`: Read up to 40 technical specifications at a time, optionally filtered by keyword.
- `lp_similar`: Find products recommended by Lipak for one slug, with prices and links.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `LIPAK_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
