---
name: toplearn
description: "Search Persian TopLearn courses, check prices and levels, and browse instructors and lessons. Use when the user asks about TopLearn Courses (toplearn.com) or wants online courses, lessons or certificates in Iran."
---

# TopLearn Courses

Search Persian TopLearn courses, check prices and levels, and browse instructors and lessons.

The tools below come from the `toplearn-mcp` MCP server. If they are not available, install it with `claude mcp add toplearn -- uvx toplearn-mcp`, or add `"toplearn": {"command": "uvx", "args": ["toplearn-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `top_suggest`: Get matching TopLearn course titles and categories for a short keyword.
- `top_search`: Find TopLearn courses with teacher, duration, current Toman price and discount.
- `top_course`: Inspect course price in Toman, teacher, publication status, duration, level and lesson count.
- `top_lessons`: List public episode numbers, names and durations for a TopLearn course.
- `top_teacher`: Browse courses shown on a public TopLearn instructor profile.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `TOPLEARN_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
