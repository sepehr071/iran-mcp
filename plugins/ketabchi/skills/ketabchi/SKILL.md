---
name: ketabchi
description: "Search Ketabchi for Persian books and compare editions, contributors and current prices in Toman. Use when the user asks about Ketabchi Books (ketabchi.com) or wants ebooks, audiobooks or printed books in Iran."
---

# Ketabchi Books

Search Ketabchi for Persian books and compare editions, contributors and current prices in Toman.

The tools below come from the `ketabchi-mcp` MCP server. If they are not available, install it with `claude mcp add ketabchi -- uvx ketabchi-mcp`, or add `"ketabchi": {"command": "uvx", "args": ["ketabchi-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `kch_search`: Search by keyword, person or publisher.
- `kch_people`: Look up contributor names and person codes for kch_search.
- `kch_publishers`: Find publisher names and codes for kch_search.
- `kch_product`: Read one exact edition's publisher, ISBN, credits, availability and offer.
- `kch_editions`: Compare publishers, translators, ISBNs, prices and stock for editions sharing a product page.
- `kch_related`: Read related product suggestions for a Ketabchi product code.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `KETABCHI_MCP_PROXY` to an HTTP proxy with an Iranian IP.
- Keep the edition code distinct from the shared page code when comparing editions.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
