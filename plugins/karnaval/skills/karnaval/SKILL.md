---
name: karnaval
description: "Read-only Karnaval destination guides, attractions, itineraries, hotels and vacation rentals. Use when the user asks about Karnaval travel guides (karnaval.ir) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Karnaval travel guides

Read-only Karnaval destination guides, attractions, itineraries, hotels and vacation rentals.

The tools below come from the `karnaval-mcp` MCP server. If they are not available, install it with `claude mcp add karnaval -- uvx karnaval-mcp`, or add `"karnaval": {"command": "uvx", "args": ["karnaval-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `kv_search`: Search Karnaval's public index or list domestic and international suggestions.
- `kv_guide`: Get destination counts, selected attractions and available trip plans.
- `kv_attraction`: Read an attraction's published weekday hours, suggested visit duration and location.
- `kv_plan`: Read the ordered stops and suggested durations in a Karnaval itinerary.
- `kv_hotels`: Find domestic hotel suggestions by name or city, with slugs for kv_hotel.
- `kv_hotel`: Read a hotel's address, amenities, star class, guest rating and arrival times.
- `kv_house`: Read a rental's room and bed counts, amenities, arrival times and minimum stay.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KARNAVAL_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Opening hours and visit durations are editorial estimates. Confirm them before travel.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
