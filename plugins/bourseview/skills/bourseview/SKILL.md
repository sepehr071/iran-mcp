---
name: bourseview
description: "Read-only BourseView Iranian market map, sector breadth, ticker comparison and daily movers. Use when the user asks about BourseView (bourseview.com) or wants stock exchange quotes, company filings, funds, bonds or commodity exchange trades in Iran."
---

# BourseView

Read-only BourseView Iranian market map, sector breadth, ticker comparison and daily movers.

The tools below come from the `bourseview-mcp` MCP server. If they are not available, install it with `claude mcp add bourseview -- uvx bourseview-mcp`, or add `"bourseview": {"command": "uvx", "args": ["bourseview-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `bv_search`: Search the BourseView catalog, ranking exact ticker matches first.
- `bv_compare`: Compare exact tickers in input order with prices and traded values in Toman.
- `bv_sectors`: Count rising, falling, unchanged and missing daily changes in each market group.
- `bv_movers`: Rank symbols with a reported last price by daily return or traded value, optionally within one industry.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `BOURSEVIEW_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- The public feed has no market timestamp. State that quotes can be delayed.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
