---
name: ketabrah
description: "Search Persian e-books and audiobooks on Ketabrah, compare editions and explore authors. Use when the user asks about Ketabrah Books and Audiobooks (ketabrah.com) or wants ebooks, audiobooks or printed books in Iran."
---

# Ketabrah Books and Audiobooks

Search Persian e-books and audiobooks on Ketabrah, compare editions and explore authors.

The tools below come from the `ketabrah-mcp` MCP server. If they are not available, install it with `claude mcp add ketabrah -- uvx ketabrah-mcp`, or add `"ketabrah": {"command": "uvx", "args": ["ketabrah-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `kr_search`: Find Ketabrah e-books and audiobooks, with prices in Toman and ratings out of five.
- `kr_book`: Get edition credits, publication year, pages or duration, rating and price in Toman.
- `kr_author`: List books linked to a writer, translator or narrator on Ketabrah.
- `kr_related`: Show Ketabrah’s similar editions with contributor links and prices in Toman.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KETABRAH_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
