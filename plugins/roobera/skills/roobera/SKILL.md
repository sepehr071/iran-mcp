---
name: roobera
description: "Read-only Roobera search for doctors, specialties, clinics and practice locations in Iran. Use when the user asks about Roobera directory (roobera.com) or wants doctors, clinics, labs, appointments or pharmacy products in Iran."
---

# Roobera directory

Read-only Roobera search for doctors, specialties, clinics and practice locations in Iran.

The tools below come from the `roobera-mcp` MCP server. If they are not available, install it with `claude mcp add roobera -- uvx roobera-mcp`, or add `"roobera": {"command": "uvx", "args": ["roobera-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `rb_cities`: Search Roobera's city picker for slugs and province names.
- `rb_specialties`: Find a Roobera specialty by its Persian name or Latin slug.
- `rb_browse`: List doctors by specialty and optional city, preserving directory order.
- `rb_doctors`: Search doctors by keyword.
- `rb_clinics`: Find clinics and hospitals by keyword, with their listed addresses.
- `rb_clinic`: Read a clinic's public address, specialties and attached doctors.
- `rb_doctor`: Read a physician's public profile, practice address and aggregate ratings.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `ROOBERA_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Verify city and specialty on the profile. A listing does not establish appointment availability.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
