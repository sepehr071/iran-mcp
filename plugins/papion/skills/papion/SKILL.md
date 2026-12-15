---
name: papion
description: "Read-only Papion Persian recipe search, ingredients, instructions, times and categories. Use when the user asks about Sarashpaz Papion (sarashpazpapion.com) or wants recipes, food, coffee or groceries in Iran."
---

# Sarashpaz Papion

Read-only Papion Persian recipe search, ingredients, instructions, times and categories.

The tools below come from the `papion-mcp` MCP server. If they are not available, install it with `claude mcp add papion -- uvx papion-mcp`, or add `"papion": {"command": "uvx", "args": ["papion-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `pp_search`: Search the Papion website for up to twelve recipes and return keys for pp_recipe.
- `pp_categories`: List Papion recipe sections with category keys for pp_browse.
- `pp_browse`: Browse one category page and discover subcategories and recipe keys.
- `pp_recipe`: Get ingredients, original servings, cooking times, rating and ordered instructions.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `PAPION_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Keep ingredient quantities and serving counts as published. Give the recipe source.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
