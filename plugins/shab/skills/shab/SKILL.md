---
name: shab
description: "Read-only Shab tools for Iranian villa and apartment listings, rates, rules and reviews. Use when the user asks about Shab villa rentals (shab.ir) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Shab villa rentals

Read-only Shab tools for Iranian villa and apartment listings, rates, rules and reviews.

The tools below come from the `shab-mcp` MCP server. If they are not available, install it with `claude mcp add shab -- uvx shab-mcp`, or add `"shab": {"command": "uvx", "args": ["shab-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `shb_places`: Find Shab city and province names and counts, including nearby destinations.
- `shb_search`: List Shab houses for a destination with optional pool, coastal or forest filter.
- `shb_house`: Read rules, check-in hours, capacity, facilities, displayed price and guest rating.
- `shb_reviews`: Show up to six public reviews previewed on the property page.
- `shb_calendar`: Show the published nightly prices and availability for one Jalali month.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `SHAB_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
