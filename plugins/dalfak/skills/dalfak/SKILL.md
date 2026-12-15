---
name: dalfak
description: "Read-only Dalfak Persian video search, channels, topic lists and publication metadata. Use when the user asks about Dalfak (dalfak.com) or wants online videos, TV schedules, podcasts, audiobooks or radio archives in Iran."
---

# Dalfak

Read-only Dalfak Persian video search, channels, topic lists and publication metadata.

The tools below come from the `dalfak-mcp` MCP server. If they are not available, install it with `claude mcp add dalfak -- uvx dalfak-mcp`, or add `"dalfak": {"command": "uvx", "args": ["dalfak-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `df_search`: Find public Dalfak videos by keyword, with IDs for df_video and channel names for df_channel.
- `df_topic`: Browse public Dalfak topics including training, sport, comedy and science.
- `df_channel`: List videos on a public Dalfak channel by handle.
- `df_video`: Get title, publisher, upload time, duration, views and description without media links.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `DALFAK_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
