---
name: e-estekhdam
description: "Read-only E-Estekhdam job search, requirements, benefits and public hiring announcements. Use when the user asks about E-Estekhdam jobs (e-estekhdam.com) or wants job ads, employers or salaries in Iran."
---

# E-Estekhdam jobs

Read-only E-Estekhdam job search, requirements, benefits and public hiring announcements.

The tools below come from the `e-estekhdam-mcp` MCP server. If they are not available, install it with `claude mcp add e-estekhdam -- uvx e-estekhdam-mcp`, or add `"e-estekhdam": {"command": "uvx", "args": ["e-estekhdam-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ee_filters`: Get supported location and contract codes for ee_search.
- `ee_search`: Search vacancies by title, employer, region and contract type.
- `ee_job`: Read one vacancy's dates, requirements, benefits and published salary.
- `ee_similar`: Find up to five related job ads shown on a vacancy page.
- `ee_government`: List featured public hiring announcements with the site's status tags.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `E_ESTEKHDAM_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
