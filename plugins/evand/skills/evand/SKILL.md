---
name: evand
description: "Read-only Evand event search, city filters, schedules, ticket prices and organizer listings. Use when the user asks about Evand events (evand.com) or wants cinema showtimes or theatre, concert and event tickets in Iran."
---

# Evand events

Read-only Evand event search, city filters, schedules, ticket prices and organizer listings.

The tools below come from the `evand-mcp` MCP server. If they are not available, install it with `claude mcp add evand -- uvx evand-mcp`, or add `"evand": {"command": "uvx", "args": ["evand-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ev_cities`: Find city IDs for event searches, ranked by the site's event counts.
- `ev_search`: Find events by topic, city, attendance format and ticket budget.
- `ev_event`: Read the public schedule, organizer, venue, ticket prices and tier availability.
- `ev_organizer`: Read an organizer profile and up to ten events, including past events.
- `ev_similar`: See events recommended on the selected Evand event page.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `EVAND_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- A free ticket can appear alongside paid options. Check the specific ticket and event date.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
