---
name: daneshjooyar
description: "Find Daneshjooyar courses and compare prices, teachers, chapters and lesson outlines. Use when the user asks about Daneshjooyar Courses (daneshjooyar.com) or wants online courses, lessons or certificates in Iran."
---

# Daneshjooyar Courses

Find Daneshjooyar courses and compare prices, teachers, chapters and lesson outlines.

The tools below come from the `daneshjooyar-mcp` MCP server. If they are not available, install it with `claude mcp add daneshjooyar -- uvx daneshjooyar-mcp`, or add `"daneshjooyar": {"command": "uvx", "args": ["daneshjooyar-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `dj_search`: Search Daneshjooyar suggestions for teachers, duration and catalogue price in Toman.
- `dj_course`: Read the displayed course price in Toman, rating, duration, instructor and certificate availability.
- `dj_chapters`: List course chapters in order with time, lesson count and ID for dj_lessons.
- `dj_lessons`: Read the public titles and durations of lessons in one chapter.
- `dj_teacher`: Find courses shown on an instructor’s public Daneshjooyar profile.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `DANESHJOOYAR_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
