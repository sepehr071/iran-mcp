---
name: iranestekhdam
description: "Read-only Iran Estekhdam job search, role and city filters, vacancy details and employer profiles. Use when the user asks about Iran Estekhdam jobs (iranestekhdam.ir) or wants job ads, employers or salaries in Iran."
---

# Iran Estekhdam jobs

Read-only Iran Estekhdam job search, role and city filters, vacancy details and employer profiles.

The tools below come from the `iranestekhdam-mcp` MCP server. If they are not available, install it with `claude mcp add iranestekhdam -- uvx iranestekhdam-mcp`, or add `"iranestekhdam": {"command": "uvx", "args": ["iranestekhdam-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `ie_roles`: Find roles by Persian name or job family for use in ie_search.
- `ie_cities`: Find city IDs by city or province name.
- `ie_search`: Find vacancies by role, city and work arrangement in the site's result order.
- `ie_job`: Read listed employment terms and the employer link for a vacancy.
- `ie_companies`: Find employers by name with location, size and displayed vacancy count.
- `ie_company`: Get employer details, sector and vacancy links published on the company profile.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `IRANESTEKHDAM_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
