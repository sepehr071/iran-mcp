---
name: jajiga
description: "Read-only Jajiga tools for Iranian rental listings, calendars, rates and guest reviews. Use when the user asks about Jajiga rentals (jajiga.com) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Jajiga rentals

Read-only Jajiga tools for Iranian rental listings, calendars, rates and guest reviews.

The tools below come from the `jajiga-mcp` MCP server. If they are not available, install it with `claude mcp add jajiga -- uvx jajiga-mcp`, or add `"jajiga": {"command": "uvx", "args": ["jajiga-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `jjg_places`: Find Jajiga location IDs, names and approximate rental counts.
- `jjg_search`: List rentals in and near one location with prices, maximum guests and ratings.
- `jjg_room`: Read capacity, amenities, policies, rates and rating details for a rental.
- `jjg_calendar`: Read posted dates, nightly prices, minimum stays and blocks without reserving.
- `jjg_reviews`: Read a page of guest ratings and short excerpts without author information.
- `jjg_similar`: Find alternative rentals recommended by Jajiga for one listing.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `JAJIGA_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Calendar dates are Gregorian. A search can include nearby towns. Confirm the location and rate.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
