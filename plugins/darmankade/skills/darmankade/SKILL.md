---
name: darmankade
description: "Read-only Darmankade city, specialty, physician and clinic directory for Iran. Use when the user asks about Darmankade directory (darmankade.com) or wants doctors, clinics, labs, appointments or pharmacy products in Iran."
---

# Darmankade directory

Read-only Darmankade city, specialty, physician and clinic directory for Iran.

The tools below come from the `darmankade-mcp` MCP server. If they are not available, install it with `claude mcp add darmankade -- uvx darmankade-mcp`, or add `"darmankade": {"command": "uvx", "args": ["darmankade-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `dm_cities`: Find a city name and its case-sensitive URL slug.
- `dm_specialties`: List a city's specialties or filter by Persian name or Latin slug.
- `dm_neighborhoods`: Find supported neighborhood filters for a specialty in a city.
- `dm_doctors`: Browse public doctor cards in the site's order, with advertised status and first reported time.
- `dm_doctor`: Read a physician profile and aggregate star histogram without patient comments.
- `dm_centers`: Find office locations and listed weekdays.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `DARMANKADE_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Report public directory information only. Do not infer appointment availability or give medical advice.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
