---
name: iranhotelonline
description: "Read-only Iran Hotel Online search, stay prices, facilities, transit distances and reviews. Use when the user asks about Iran Hotel Online (iranhotelonline.com) or wants flights, trains, buses, hotels, villas, tours or destination guides in Iran."
---

# Iran Hotel Online

Read-only Iran Hotel Online search, stay prices, facilities, transit distances and reviews.

The tools below come from the `iranhotelonline-mcp` MCP server. If they are not available, install it with `claude mcp add iranhotelonline -- uvx iranhotelonline-mcp`, or add `"iranhotelonline": {"command": "uvx", "args": ["iranhotelonline-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `iho_cities`: Find city slugs and directory counts by city or province.
- `iho_suggest`: Look up a hotel ID and city to pass to iho_search.
- `iho_search`: Compare total stay prices in Toman for a city or look up a named hotel.
- `iho_hotel`: Read hotel facilities, check-in hours, public address, stars and guest rating.
- `iho_distances`: Check distances to airports, stations, metro stops and nearby streets.
- `iho_reviews`: Read up to five posted guest ratings and excerpts without guest names.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `IRANHOTELONLINE_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Dates are Jalali. Search prices cover the stay. Check the chosen dates before comparing.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
