---
name: bahesab
description: "Read-only Bahesab Iranian calendar, month events, holidays, date lookup and Tehran prayer times. Use when the user asks about Bahesab (bahesab.ir) or wants Jalali, Gregorian or Hijri dates, holidays or prayer times in Iran."
---

# Bahesab

Read-only Bahesab Iranian calendar, month events, holidays, date lookup and Tehran prayer times.

The tools below come from the `bahesab-mcp` MCP server. If they are not available, install it with `claude mcp add bahesab -- uvx bahesab-mcp`, or add `"bahesab": {"command": "uvx", "args": ["bahesab-mcp"]}` to the client's MCP servers config. It needs [uv](https://docs.astral.sh/uv/). Restart the session after installing.

## Tools

- `bh_today`: Read today's Jalali, Gregorian and Hijri dates as YYYY-MM-DD from Bahesab.
- `bh_month`: Read a Jalali month, separating official holidays from regular Fridays.
- `bh_day`: Get the Gregorian equivalent, weekday, events and holiday flag of one Jalali date.
- `bh_tehran`: Get the currently published prayer times, sunrise and sunset for Tehran in local time.

## Rules

- Prices are Toman. Convert before comparing with a Rial figure from anywhere else.
- Read-only: no login, basket, booking, order or payment. Give the user the link to finish on the site.
- Keep request rates low. These are undocumented site APIs that can change or rate-limit.
- On timeouts or HTTP 403 outside Iran, set `BAHESAB_MCP_PROXY` to an HTTP proxy with an Iranian IP.

## Maintainer

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد): [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) · [GitHub](https://github.com/sepehr071). More servers for Iranian websites: [iran-mcp](https://github.com/sepehr071/iran-mcp).
