---
name: honarticket
description: "Read-only Honarticket concerts, stage events, public showtimes, venues and ticket price previews. Use when the user asks about Honarticket event listings (honarticket.com) or wants cinema showtimes or theatre, concert and event tickets in Iran."
---

# Honarticket event listings

Read-only Honarticket concerts, stage events, public showtimes, venues and ticket price previews.

The tools below come from the `honarticket-mcp` MCP server. If they are not available, install it with `claude mcp add honarticket -- uvx honarticket-mcp`, or add `"honarticket": {"command": "uvx", "args": ["honarticket-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ht_cities`: List cities, venues and event counts in the current Honarticket index.
- `ht_search`: Search the current event index.
- `ht_event`: Get the event heading, date, venue address and displayed performance duration.
- `ht_sessions`: Read performance dates, times and reported stock labels without selecting seats.
- `ht_prices`: Read complete Toman price rows in the site's preview and flag clipped tables.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `HONARTICKET_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Quoted prices can exclude taxes or fees. Verify the selected performance and venue.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
