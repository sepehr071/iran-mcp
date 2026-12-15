---
name: rtltheme
description: "Read-only RTL-Theme Persian WordPress product search, prices, ratings, FAQs and release notes. Use when the user asks about RTL-Theme (rtl-theme.com) or wants Android apps, WordPress themes and plugins, or software and game listings in Iran."
---

# RTL-Theme

Read-only RTL-Theme Persian WordPress product search, prices, ratings, FAQs and release notes.

The tools below come from the `rtltheme-mcp` MCP server. If they are not available, install it with `claude mcp add rtltheme -- uvx rtltheme-mcp`, or add `"rtltheme": {"command": "uvx", "args": ["rtltheme-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `rtl_search`: Find RTL-Theme products with Toman prices and slugs, sorted using the site's controls.
- `rtl_product`: Read the current WordPress product description, Toman price, version and customer rating.
- `rtl_faq`: Read the seller's published product FAQ where available.
- `rtl_changes`: Read up to eight listed changes per recent theme or plugin version.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `RTLTHEME_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
