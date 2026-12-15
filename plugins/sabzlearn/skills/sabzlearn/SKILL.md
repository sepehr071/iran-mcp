---
name: sabzlearn
description: "Find Sabzlearn courses and explore current prices, prerequisites, chapters and lesson outlines. Use when the user asks about Sabzlearn Courses (sabzlearn.ir) or wants online courses, lessons or certificates in Iran."
---

# Sabzlearn Courses

Find Sabzlearn courses and explore current prices, prerequisites, chapters and lesson outlines.

The tools below come from the `sabzlearn-mcp` MCP server. If they are not available, install it with `claude mcp add sabzlearn -- uvx sabzlearn-mcp`, or add `"sabzlearn": {"command": "uvx", "args": ["sabzlearn-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `sl_categories`: List Sabzlearn subjects with category IDs, course counts and teaching hours.
- `sl_search`: Browse courses or filter by title, subject and price, with ratings and Toman prices.
- `sl_course`: Get prerequisites, teacher, current price, duration, delivery and completion status.
- `sl_chapters`: Read the chapter titles, IDs, durations and lesson counts for a Sabzlearn course.
- `sl_lessons`: List lesson titles and durations in one Sabzlearn chapter, without media links.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `SABZLEARN_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
