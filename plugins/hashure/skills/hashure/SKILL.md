---
name: hashure
description: "Read-only Hashure Persian documentary and short film search, credits, genres and collections. Use when the user asks about Hashure (hashure.com) or wants films, series, documentaries, episode details or streaming availability in Iran."
---

# Hashure

Read-only Hashure Persian documentary and short film search, credits, genres and collections.

The tools below come from the `hashure-mcp` MCP server. If they are not available, install it with `claude mcp add hashure -- uvx hashure-mcp`, or add `"hashure": {"command": "uvx", "args": ["hashure-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `hsh_search`: Search Hashure for films grouped by title, synopsis or credits, with a limit per group.
- `hsh_collection`: Browse documentaries or short films.
- `hsh_genre`: Find films in one Hashure genre with paged results.
- `hsh_movie`: Get the synopsis, year, duration in minutes, genres, language and credits for a movie.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `HASHURE_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Use public credits and catalog details only. Do not provide streaming or download links.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
