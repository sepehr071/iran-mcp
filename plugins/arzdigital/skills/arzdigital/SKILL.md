---
name: arzdigital
description: "Read-only ArzDigital coin rankings, Toman and USD prices, historical charts and market cap. Use when the user asks about ArzDigital (arzdigital.com) or wants live gold, coin, currency or crypto prices in Iran."
---

# ArzDigital

Read-only ArzDigital coin rankings, Toman and USD prices, historical charts and market cap.

The tools below come from the `arzdigital-mcp` MCP server. If they are not available, install it with `claude mcp add arzdigital -- uvx arzdigital-mcp`, or add `"arzdigital": {"command": "uvx", "args": ["arzdigital-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `azd_lookup`: Look up an exact ticker or slug across all ranks.
- `azd_market`: Browse one rank page or find a coin within it, including USD and Toman prices and signed returns.
- `azd_movers`: Rank gainers or losers within one page using only changes reported in the requested currency.
- `azd_history`: Sample a coin's USD price chart, with high and low over all returned observations.
- `azd_market_cap`: Read the reported total market cap in USD and a sampled one-month chart.

## Rules

- Keep the currency shown on each quote. Compare amounts in the same currency.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ARZDIGITAL_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Confirm the asset name and slug because symbols can be ambiguous. Quotes can be delayed.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
