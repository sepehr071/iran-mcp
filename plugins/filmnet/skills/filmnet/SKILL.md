---
name: filmnet
description: "Read-only Filmnet movie and series search, genres, cast, episodes and related titles. Use when the user asks about Filmnet (filmnet.ir) or wants films, series, documentaries, episode details or streaming availability in Iran."
---

# Filmnet

Read-only Filmnet movie and series search, genres, cast, episodes and related titles.

The tools below come from the `filmnet-mcp` MCP server. If they are not available, install it with `claude mcp add filmnet -- uvx filmnet-mcp`, or add `"filmnet": {"command": "uvx", "args": ["filmnet-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `fn_genres`: Get Persian genre names and genre IDs to filter fn_search.
- `fn_search`: Search Filmnet by title or browse recent films and series by genre.
- `fn_title`: Get a Filmnet synopsis, age restriction, credits, ratings and season counts.
- `fn_episodes`: List episode numbers, names, durations and links for a season from fn_title.
- `fn_similar`: Find related titles recommended on a Filmnet title page.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `FILMNET_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Report catalog and episode metadata only. Do not offer playback or downloads.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
