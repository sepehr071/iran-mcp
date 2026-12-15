---
name: bookroom
description: "Search Bookroom for Persian books, prices, related editions and literary news. Use when the user asks about Bookroom Books and Literary News (bookroom.ir) or wants ebooks, audiobooks or printed books in Iran."
---

# Bookroom Books and Literary News

Search Bookroom for Persian books, prices, related editions and literary news.

The tools below come from the `bookroom-mcp` MCP server. If they are not available, install it with `claude mcp add bookroom -- uvx bookroom-mcp`, or add `"bookroom": {"command": "uvx", "args": ["bookroom-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `brm_search`: Search the public Bookroom suggestion list and return book matches with prices in Toman.
- `brm_book`: Get title, publisher, author, translator, Iranian publication year, ISBN and prices in Toman.
- `brm_related`: Read Bookroom’s recommendations for this edition, excluding the current book.
- `brm_news`: Find articles Bookroom associates with a book or its publisher.
- `brm_article`: Read the headline, byline, publication date and brief description for a Bookroom news article.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `BOOKROOM_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
