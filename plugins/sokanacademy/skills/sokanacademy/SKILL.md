---
name: sokanacademy
description: "Search Sokan Academy and inspect public course details, chapters and lesson outlines. Use when the user asks about Sokan Academy (sokanacademy.com) or wants online courses, lessons or certificates in Iran."
---

# Sokan Academy

Search Sokan Academy and inspect public course details, chapters and lesson outlines.

The tools below come from the `sokanacademy-mcp` MCP server. If they are not available, install it with `claude mcp add sokanacademy -- uvx sokanacademy-mcp`, or add `"sokanacademy": {"command": "uvx", "args": ["sokanacademy-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `sok_search`: Get matching Sokan Academy suggestions, including courses and career paths.
- `sok_roadmap`: Read an ordered Sokan Academy study path with milestones, electives and course slugs.
- `sok_course`: Get a Sokan Academy course’s level, teachers, duration, archive state and successor.
- `sok_chapters`: List chapters in syllabus order with duration, lesson count and chapter ID.
- `sok_lessons`: List public lesson metadata in a chapter, including locks seen by signed-out visitors.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `SOKANACADEMY_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
