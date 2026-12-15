---
name: ketab
description: "Search Iran’s book bibliography, editions, contributors and publishers on Ketab.ir. Use when the user asks about Ketab.ir National Book Catalogue (ketab.ir) or wants ebooks, audiobooks or printed books in Iran."
---

# Ketab.ir National Book Catalogue

Search Iran’s book bibliography, editions, contributors and publishers on Ketab.ir.

The tools below come from the `ketab-mcp` MCP server. If they are not available, install it with `claude mcp add ketab -- uvx ketab-mcp`, or add `"ketab": {"command": "uvx", "args": ["ketab-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `kib_search`: Search Ketab.ir for editions, publisher names and printing years.
- `kib_book`: Read an edition's credits, publisher UUID, subject headings and Dewey code.
- `kib_author`: Find Ketab.ir editions credited to a contributor, including translations.
- `kib_publisher`: Read a publishing house's catalogue name, ISBN prefixes and licence information.
- `kib_publisher_books`: Find books attributed to the publisher using its exact catalogue name.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KETAB_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
