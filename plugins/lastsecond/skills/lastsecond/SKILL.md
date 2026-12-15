---
name: lastsecond
description: "Read-only Lastsecond tours, destinations, departure dates, hotel packages and guest ratings. Use when the user asks about Lastsecond tours (lastsecond.ir) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Lastsecond tours

Read-only Lastsecond tours, destinations, departure dates, hotel packages and guest ratings.

The tools below come from the `lastsecond-mcp` MCP server. If they are not available, install it with `claude mcp add lastsecond -- uvx lastsecond-mcp`, or add `"lastsecond": {"command": "uvx", "args": ["lastsecond-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ls_places`: Find location IDs for a destination or departure city.
- `ls_search`: Search tours with minimum price components and the first three departures.
- `ls_tour`: Read the displayed tour itinerary and up to 30 Jalali departure and return labels.
- `ls_packages`: Read hotel bundles and room-type rates for the default departure shown on a tour page.
- `ls_hotel`: Read a hotel's address, stars, guest rating and advertised amenities.

## Rules

- Keep the currency shown on each quote. Compare amounts in the same currency.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `LASTSECOND_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Keep the price components in their listed currencies. Check the exact room and departure date.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
