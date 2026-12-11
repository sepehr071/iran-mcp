<div align="center">

<img src="assets/banner.svg" alt="iran-mcp: 97 MCP servers and 1168 tools for Iranian shopping, classifieds, car, food, travel, map, health, book, course, job, freelance, app, price, stock, insurance, company registry, economy, news, video, radio, cinema, weather, dictionary, sports, law, tax and crypto sites, for Claude, Cursor and Copilot" width="100%">

**English** · [فارسی](README.fa.md)

# Iran MCP servers: iran-mcp

**Give your AI agent the Iranian web.**<br>
94 unofficial, open-source Persian-web MCP servers for Digikala, Torob, Divar, Snappfood, Jabama, MrBilit, Alibaba, Neshan, Balad, Paziresh24, Taaghche, Jobinja, Bama, Aparat, Raja, SnappTrip, Kilid, Persian Wikipedia, the Tehran stock exchange, Codal, the Central Bank, Iranian crypto exchanges, the tax administration, qavanin.ir laws and more, plus official ones from ExirYab, Pasavard and SwapWallet.<br>
Search, compare prices in Toman, find free slots and today's deals from Claude, Cursor, GitHub Copilot in VS Code or any MCP client.<br>
Install them as Claude Code plugins with skills, or as Agent Skills for Codex, Cursor, Antigravity and Grok Build.

[![Servers](https://img.shields.io/badge/servers-97-3fd6c9)](#the-servers)
[![Tools](https://img.shields.io/badge/tools-1168-f4b54a)](TOOLS.md)
[![Claude Code plugins](https://img.shields.io/badge/Claude_Code-plugin_marketplace-d97757)](#quick-start)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-io.github.sepehr071-7c3aed)](https://registry.modelcontextprotocol.io/?q=sepehr071)
[![License: PolyForm Noncommercial](https://img.shields.io/badge/license-PolyForm%20Noncommercial-c2410c)](LICENSE)
[![Stars](https://img.shields.io/github/stars/sepehr071/iran-mcp?style=social)](https://github.com/sepehr071/iran-mcp)

Web catalog (in Persian): [mcpfarsi.ir](https://mcpfarsi.ir/), the Persian MCP marketplace.

[What's new](#whats-new-in-v26) · [Quick start](#quick-start) · [The servers](#the-servers) · [For AI agents](#for-ai-agents) · [All tools](TOOLS.md) · [FAQ](#faq)

</div>

---

## What's new in v2.6

<img src="assets/release-v2.6.svg" alt="iran-mcp v2.6: Ganjoor poetry and 38 audited server source updates" width="100%">

- **Persian poetry:** [ganjoor-mcp](https://github.com/sepehr071/ganjoor-mcp) adds 18 tools for finding poems and quoted verses, reading couplet meanings, and exploring poets, meters, and recitations.
- **Shopping:** Digikala category, seller, deals, and Fresh product reads were restored. Snapp Food menus, Okala offers, and Shopino listings were repaired.
- **Travel and healthcare:** Flytoday hotel-place search is back and train stops stay available when wagon details are missing. Doctoreto center and magazine reads were restored.
- **Public data:** Amar and CBI handle current report layouts. TGJU symbol search can use public listings during index or quote-feed errors.

This release updates 38 audited server source pins. See the [full changelog](CHANGELOG.md#v26-2026-12-11) for the fixes and live verification limits.

### Run the v2.6 source snapshot

The tag pins the audited source commits. Marketplace plugins and `.mcp.json` use the individual package versions published to PyPI. To run a fix from this source snapshot, clone the tag with its submodules and launch the selected server from its local package directory:

```bash
git clone --branch v2.6 --recurse-submodules https://github.com/sepehr071/iran-mcp.git
cd iran-mcp
uvx --from ./servers/digikala-mcp digikala-mcp
```

<details>
<summary><b>What's new in v2.5</b></summary>

<img src="assets/release-v2.5.svg" alt="iran-mcp v2.5: 19 new servers, 5 new categories, 156 new tools, same tool names" width="100%">

- **19 new servers**, all read-only and without sign-in: 96 servers and 1150 tools in total.
- **Video, radio and TV (new category):** [aparat-mcp](https://github.com/sepehr071/aparat-mcp) and [namasha-mcp](https://github.com/sepehr071/namasha-mcp) (video platforms),
  [telewebion-mcp](https://github.com/sepehr071/telewebion-mcp) (TV channels and schedules) and [iranseda-mcp](https://github.com/sepehr071/iranseda-mcp) (radio, audiobooks, Quran).
- **Cinema and events (new category):** [cinematicket-mcp](https://github.com/sepehr071/cinematicket-mcp) (showtimes and ticket prices, box office) and
  [tiwall-mcp](https://github.com/sepehr071/tiwall-mcp) (theatre and concert tickets).
- **Travel, roads and weather (new category):** [snapptrip-mcp](https://github.com/sepehr071/snapptrip-mcp) (hotels and flights), [raja-mcp](https://github.com/sepehr071/raja-mcp) (trains),
  [iran-bus-mcp](https://github.com/sepehr071/iran-bus-mcp) (bus tickets), [iran-roads-mcp](https://github.com/sepehr071/iran-roads-mcp) (road closures and status) and [iran-weather-mcp](https://github.com/sepehr071/iran-weather-mcp) (forecasts and warnings).
- **Homes, cars and fashion:** [kilid-mcp](https://github.com/sepehr071/kilid-mcp) (real estate and price per square metre), [khodro45-mcp](https://github.com/sepehr071/khodro45-mcp)
  (used cars with inspection reports) and [digistyle-mcp](https://github.com/sepehr071/digistyle-mcp) (fashion store).
- **Dictionary, encyclopedia and community (new categories):** [iran-dictionary-mcp](https://github.com/sepehr071/iran-dictionary-mcp) (Abadis and Vajehyab),
  [persian-wikipedia-mcp](https://github.com/sepehr071/persian-wikipedia-mcp), [virgool-mcp](https://github.com/sepehr071/virgool-mcp) (Persian blogs) and [ninisite-mcp](https://github.com/sepehr071/ninisite-mcp) (parenting forum),
  plus [digiato-mcp](https://github.com/sepehr071/digiato-mcp) tech news.
- **5 new bundles:** `iran-media`, `iran-events`, `iran-reference`, `iran-community` and `iran-news-bundle`.
- **Every server updated** to its latest release. Tool names of the existing servers are unchanged.

Full list: [CHANGELOG.md](CHANGELOG.md).

</details>

<details>
<summary><b>What's new in v2.4</b></summary>

<img src="assets/release-v2.4.svg" alt="iran-mcp v2.4: 6 new servers, 3 new categories, 111 new tools, same tool names" width="100%">

- **6 new servers**, all read-only and without sign-in: 77 servers and 994 tools in total.
- **Insurance and companies (new categories):** [iran-insurance-mcp](https://github.com/sepehr071/iran-insurance-mcp) (BimeBazar and Azki quotes and insurer
  ratings side by side) and [rasmio-mcp](https://github.com/sepehr071/rasmio-mcp) (the Rasmio company registry: board members, gazette ads, brands).
- **Markets:** [iran-brokers-mcp](https://github.com/sepehr071/iran-brokers-mcp) (stocks, funds, options, bonds and screeners through brokers Mofid and Agah).
- **Film and series (new category):** [iran-vod-mcp](https://github.com/sepehr071/iran-vod-mcp) (Filimo and Namava: where to watch, episodes, new releases).
- **Shops and jobs:** [snappshop-mcp](https://github.com/sepehr071/snappshop-mcp) (Snapp! Shop seller offers and flash sales) and [iran-jobs-mcp](https://github.com/sepehr071/iran-jobs-mcp)
  (IranTalent, Jobinja and Jobvision side by side).
- **Every server updated** to its latest release. Each skill now names its maintainer.
- **Bundle renamed:** `iran-jobs` is now the iran-jobs-mcp server; the jobs bundle is `iran-jobs-bundle`.
- Tool names of the existing servers are unchanged.

Full list: [CHANGELOG.md](CHANGELOG.md).
</details>

<details>
<summary><b>What's new in v2.3</b></summary>

<img src="assets/release-v2.3.svg" alt="iran-mcp v2.3: 31 new servers, 9 new categories, 383 new tools, same tools and parameters" width="100%">

- **31 new servers**, all read-only and without sign-in: 71 servers and 883 tools in total.
- **Cars:** [bama-ir-mcp](https://github.com/sepehr071/bama-ir-mcp), [karnameh-mcp](https://github.com/sepehr071/karnameh-mcp)
  and [hamrah-mechanic-mcp](https://github.com/sepehr071/hamrah-mechanic-mcp) (car ads, daily and new-car prices),
  plus [sheypoor-mcp](https://github.com/sepehr071/sheypoor-mcp) classifieds.
- **Maps and travel:** [neshan-mcp](https://github.com/sepehr071/neshan-mcp) and [balad-mcp](https://github.com/sepehr071/balad-mcp)
  (places, nearby search, directions with live traffic),
  [alibaba-ir-mcp](https://github.com/sepehr071/alibaba-ir-mcp) (flights, trains, buses, hotels, villas, tours) and
  [eghamat24-mcp](https://github.com/sepehr071/eghamat24-mcp) (hotels).
- **Jobs and freelance:** [jobinja-mcp](https://github.com/sepehr071/jobinja-mcp),
  [jobvision-mcp](https://github.com/sepehr071/jobvision-mcp), [irantalent-mcp](https://github.com/sepehr071/irantalent-mcp),
  [quera-mcp](https://github.com/sepehr071/quera-mcp), [ponisha-mcp](https://github.com/sepehr071/ponisha-mcp) and
  [karlancer-mcp](https://github.com/sepehr071/karlancer-mcp).
- **Markets and economy:** [codal-mcp](https://github.com/sepehr071/codal-mcp) (company filings),
  [ifb-mcp](https://github.com/sepehr071/ifb-mcp) (bonds and sukuk), [fipiran-mcp](https://github.com/sepehr071/fipiran-mcp)
  (funds), [ime-mcp](https://github.com/sepehr071/ime-mcp) (commodity exchange),
  [cbi-mcp](https://github.com/sepehr071/cbi-mcp) (Central Bank rates) and [amar-mcp](https://github.com/sepehr071/amar-mcp)
  (official statistics). Most of these quote Rial, and several answer only Iranian connections.
- **Shops, books, courses and health:** [emalls-ir-mcp](https://github.com/sepehr071/emalls-ir-mcp),
  [mobile-ir-mcp](https://github.com/sepehr071/mobile-ir-mcp), [zoomit-mcp](https://github.com/sepehr071/zoomit-mcp),
  [iranketab-mcp](https://github.com/sepehr071/iranketab-mcp), [faradars-mcp](https://github.com/sepehr071/faradars-mcp)
  and [darukade-mcp](https://github.com/sepehr071/darukade-mcp) (online pharmacy).
- **Sports, games, calendar and records:** [varzesh3-mcp](https://github.com/sepehr071/varzesh3-mcp),
  [gamefa-mcp](https://github.com/sepehr071/gamefa-mcp), [time-ir-mcp](https://github.com/sepehr071/time-ir-mcp),
  [rrk-mcp](https://github.com/sepehr071/rrk-mcp) (Official Gazette) and
  [iran-cloud-status-mcp](https://github.com/sepehr071/iran-cloud-status-mcp) (ArvanCloud, Hamravesh, Chabokan, Liara).
- **New bundles** `iran-cars`, `iran-maps`, `iran-jobs`, `iran-freelance`, `iran-economy`, `iran-stocks`,
  `iran-classifieds`, `iran-learning` and `iran-law`.
- Tool names and parameters of the existing servers are unchanged.

Full list: [CHANGELOG.md](CHANGELOG.md).
</details>

<details>
<summary><b>What's new in v2.0</b></summary>

<img src="assets/release-v2.0.svg" alt="iran-mcp v2.0: 12 new servers, 7 new categories, 10 news sources, same tools and parameters" width="100%">

- **12 new servers**, all read-only and without sign-in: 36 servers and 469 tools in total.
- **Shops and food:** [basalam-mcp](https://github.com/sepehr071/basalam-mcp) (thousands of small shops),
  [banimode-mcp](https://github.com/sepehr071/banimode-mcp) (fashion),
  [baneh-mcp](https://github.com/sepehr071/baneh-mcp) (appliances, TVs, tools) and
  [tapsifood-mcp](https://github.com/sepehr071/tapsifood-mcp) (dishes and deals near an address).
- **Prices, news and public records:** [tgju-mcp](https://github.com/sepehr071/tgju-mcp) (gold, coin, currency and
  crypto), [iran-news-mcp](https://github.com/sepehr071/iran-news-mcp) (10 news sources, plus a tech-news tool),
  [iran-quake-mcp](https://github.com/sepehr071/iran-quake-mcp) (earthquakes),
  [qavanin-mcp](https://github.com/sepehr071/qavanin-mcp) (national laws) and
  [iran-tax-mcp](https://github.com/sepehr071/iran-tax-mcp) (e-invoice IDs, VAT rates, tax rulings).
- **Courses, apps and software:** [maktabkhooneh-mcp](https://github.com/sepehr071/maktabkhooneh-mcp) (its tools start
  with `mkh_`), [iran-apps-mcp](https://github.com/sepehr071/iran-apps-mcp) (Cafe Bazaar and Myket) and
  [iran-downloads-mcp](https://github.com/sepehr071/iran-downloads-mcp) (download-site search, item page only, never a
  download link).
- **New bundles** `iran-fashion` and `iran-software`.
- Tool names and parameters of the existing servers are unchanged.

Full list: [CHANGELOG.md](CHANGELOG.md).
</details>

<details>
<summary><b>What's new in v1.7</b></summary>

<img src="assets/release-v1.7.svg" alt="iran-mcp v1.7: fewer blocks, 100 Torob calls without a block, 18 steadier shop servers, 3 new servers, same tools and parameters" width="100%">

- **Fewer blocks and failed calls.** The 18 unofficial shop servers now talk to each site like a normal browser,
  pace their requests and wait when a site asks them to slow down. On Torob the old client was blocked after 4-6
  calls; the new one made 100 without a block.
- **Proxy lists.** `<NAME>_MCP_PROXY` takes several proxies, separated by commas. When one is blocked, the next takes
  over.
- **Optional browser fallback** for sites that show a bot-check page: install `<package>[browser]`.
- **New: [torob-mcp](https://github.com/sepehr071/torob-mcp)** (every Iranian shop's price for one product),
  **[pasavard-mcp](https://github.com/ashkancapella/pasavard-mcp)** (hosted, best buys per budget) and
  **[exiryab-mcp](https://github.com/sshnevis/exiryab-mcp)** (ExirYab's own doctor finder).
- Tool names and parameters are unchanged.

Full list: [CHANGELOG.md](CHANGELOG.md).
</details>

<details>
<summary><b>What's new in v1.5</b></summary>

<img src="assets/release-v1.5.svg" alt="iran-mcp v1.5: about 62% fewer tokens per tool call, a 19% smaller tool list, security hardening, and the new Divar server" width="100%">

- **About 62% fewer tokens per tool call** and a 19% smaller tool list across the 19 package servers, with the same
  rankings and cheapest prices as before.
- **Security hardening** in 30book, Bale and Okala, and site text is treated as untrusted in every server.
- **Caches, parallel requests and retries** where the servers were slow or fragile.
- **New: [divar-mcp](https://github.com/sepehr071/divar-mcp)**, 31 tools for Divar classifieds: homes, cars, phones,
  fair-price checks and new-ad alerts.

Full list, including changes for callers: [CHANGELOG.md](CHANGELOG.md).
</details>

## Why

Iranian websites are not built for AI agents. Most have no public API, prices come in Rial on one page and Toman
on the next, and every site hides its best deals behind a different menu. Each package server here maps one site's
real (undocumented) API, tests it, and exposes it as clean MCP tools with prices in **Toman**. `exiryab-mcp`,
`pasavard-mcp` and `swapwallet-mcp` are the sites' own servers, built on their documented APIs.

Put a few of them together and one sentence does a day of tab-hopping (illustrative example):

> **You:** I'm flying Tehran to Kish next Thursday for 3 nights. Cheapest flight, a villa under 4 million Toman a
> night, and a dermatologist on the island with a free slot.
>
> **Agent:** *calls* `mrbilit` for flights → `jabama` and `otaghak` for stays → `paziresh24` for doctors
>
> | | Pick | Price (Toman) |
> |---|---|---:|
> | Flight | Thursday 07:40, economy, 2 seats left | 2,180,000 |
> | Stay | 2-bedroom villa near the beach, 4.8 stars | 3,650,000 / night |
> | Doctor | Dermatologist, Saturday 10:30, in-person | 450,000 |

## Quick start

Every server is a small Python package on PyPI, run with [`uvx`](https://docs.astral.sh/uv/), except
`pasavard-mcp` and `swapwallet-mcp`, which their sites host: you add them by URL, and sign in to SwapWallet once
with OAuth. The site servers need no
account and no API key. `payping-mcp` and `bale-mcp` work on your own account with your token, and `swapwallet-mcp`
with your SwapWallet sign-in.

**Claude Code plugins** (server + skill, pick what you want): add the marketplace once, then choose
servers in the `/plugin` Discover tab, or install by name.

```bash
claude plugin marketplace add sepehr071/iran-mcp
claude plugin install digikala@iran-mcp            # one server
claude plugin install iran-travel@iran-mcp         # a bundle: food, shopping, cars, travel, maps, jobs, ...
claude plugin install iran-all@iran-mcp            # every read-only site server
```

`claude plugin install <name> --marketplace sepehr071/iran-mcp` does both steps in one command.
`payping`, `bale` and `swapwallet` act on your own account, so no bundle includes them; install them by name.
SwapWallet also publishes this server as its own plugin (`swapwallet@swapwallet`, from
[SwapWallet/swapwallet-mcp](https://github.com/SwapWallet/swapwallet-mcp)), with the same rules. Install one of the
two: with both you get the server twice.

**Skills for other agents** (Codex, Cursor, Gemini CLI, ...): pick the skills you want, then add each server
with the config below.

```bash
npx skills add sepehr071/iran-mcp
```

**Grok Build** reads the same marketplace: `grok plugin marketplace add sepehr071/iran-mcp`, then install
servers one by one (Grok doesn't install a bundle's members). Which agent supports what:
[PLUGINS.md](PLUGINS.md#compatibility).

**One server** (Claude Code, without the plugin):

```bash
claude mcp add digikala -- uvx digikala-mcp
claude mcp add --transport http swapwallet https://swapwallet.app/mcp   # hosted; then sign in from /mcp
claude mcp add --transport http pasavard https://pasavard.ir/api/mcp      # hosted, no sign-in
```

**Any MCP client** (Claude Desktop, Cursor, Windsurf, VS Code, ...):

```json
{
  "mcpServers": {
    "digikala": { "command": "uvx", "args": ["digikala-mcp"] },
    "jabama":   { "command": "uvx", "args": ["jabama-mcp"] }
  }
}
```

`swapwallet-mcp` is added by URL, and each client takes a URL in its own shape (Windsurf uses `serverUrl`, Claude
Desktop takes it under Settings → Connectors): see [its setup for each client](https://github.com/SwapWallet/swapwallet-mcp#connect).

**All 97 at once:** clone this repo and open it in Claude Code. The [`.mcp.json`](.mcp.json) at the root
registers every server; approve the ones you want.

```bash
git clone https://github.com/sepehr071/iran-mcp
cd iran-mcp && claude
```

> [!TIP]
> 1168 tools is a lot of context. Enable the servers for the task at hand rather than all of them.

## Use them from the web: mcpfarsi.ir

<p align="center"><a href="https://mcpfarsi.ir/"><b>mcpfarsi.ir</b></a>: the Persian marketplace of MCP servers and Agent Skills for Iranian services</p>

Don't want to install anything? [**mcpfarsi.ir**](https://mcpfarsi.ir/) lists these servers and many more in Persian,
with search and filters. Each entry says whether it uses an unofficial API, needs an Iranian IP or has side effects.
Its hosted MCP router connects them to Claude, ChatGPT or Cursor: add one URL to your AI app once, sign in with OAuth,
then pick servers in the dashboard. The router gives your agent two tools, `search_tools` and `call_tool`, so its
context stays small however many servers you turn on.

> [!TIP]
> Running servers locally with `uvx` (above) and using mcpfarsi.ir work side by side. Use the site to find a
> server, or to give an agent many Iranian services without adding each one by hand.

## The servers

### 🛒 Shopping

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [digikala-mcp](https://github.com/sepehr071/digikala-mcp) | [Digikala](https://www.digikala.com) (incl. Fresh) | 23 | [![PyPI](https://img.shields.io/pypi/v/digikala-mcp?label=&color=2fe0cf)](https://pypi.org/project/digikala-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/digikala-mcp?label=&color=ffc23d)](https://github.com/sepehr071/digikala-mcp/commits/main) | Search with feature filters, best picks for a budget, every seller, price history, reviews, deals |
| [technolife-mcp](https://github.com/sepehr071/technolife-mcp) | [Technolife](https://www.technolife.com) | 19 | [![PyPI](https://img.shields.io/pypi/v/technolife-mcp?label=&color=2fe0cf)](https://pypi.org/project/technolife-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/technolife-mcp?label=&color=ffc23d)](https://github.com/sepehr071/technolife-mcp/commits/main) | Electronics: each seller's cash and installment price, specs, reviews, deals |
| [masterkala-mcp](https://github.com/sepehr071/masterkala-mcp) | [MasterKala](https://masterkala.com) | 14 | [![PyPI](https://img.shields.io/pypi/v/masterkala-mcp?label=&color=2fe0cf)](https://pypi.org/project/masterkala-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/masterkala-mcp?label=&color=ffc23d)](https://github.com/sepehr071/masterkala-mcp/commits/main) | Gadgets and accessories: prices, specs, deals |
| [baneh-mcp](https://github.com/sepehr071/baneh-mcp) | [Baneh](https://baaneeh.com) | 7 | [![PyPI](https://img.shields.io/pypi/v/baneh-mcp?label=&color=2fe0cf)](https://pypi.org/project/baneh-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/baneh-mcp?label=&color=ffc23d)](https://github.com/sepehr071/baneh-mcp/commits/main) | Appliances, TVs and electronics: cheapest in-stock price, brands, reviews |
| [torob-mcp](https://github.com/sepehr071/torob-mcp) | [Torob](https://torob.com) (price comparison) | 26 | [![PyPI](https://img.shields.io/pypi/v/torob-mcp?label=&color=2fe0cf)](https://pypi.org/project/torob-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/torob-mcp?label=&color=ffc23d)](https://github.com/sepehr071/torob-mcp/commits/main) | Every shop's price for a product, price history, deal checks, installments, cheapest shop for a basket |
| [basalam-mcp](https://github.com/sepehr071/basalam-mcp) | [Basalam](https://basalam.com) (marketplace) | 7 | [![PyPI](https://img.shields.io/pypi/v/basalam-mcp?label=&color=2fe0cf)](https://pypi.org/project/basalam-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/basalam-mcp?label=&color=ffc23d)](https://github.com/sepehr071/basalam-mcp/commits/main) | Goods from thousands of small shops: price, shipping and discount filters, cheapest offers, shop ratings, reviews |
| [shopino-mcp](https://github.com/sepehr071/shopino-mcp) | [Shopino](https://shopino.app) | 14 | [![PyPI](https://img.shields.io/pypi/v/shopino-mcp?label=&color=2fe0cf)](https://pypi.org/project/shopino-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/shopino-mcp?label=&color=ffc23d)](https://github.com/sepehr071/shopino-mcp/commits/main) | Fashion from thousands of shops: prices, sizes, stock, shop ratings |
| [banimode-mcp](https://github.com/sepehr071/banimode-mcp) | [Banimode](https://www.banimode.com) | 7 | [![PyPI](https://img.shields.io/pypi/v/banimode-mcp?label=&color=2fe0cf)](https://pypi.org/project/banimode-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/banimode-mcp?label=&color=ffc23d)](https://github.com/sepehr071/banimode-mcp/commits/main) | Fashion: prices, sizes, stock, brands, deals, reviews |
| [digistyle-mcp](https://github.com/sepehr071/digistyle-mcp) | [Digistyle](https://www.digistyle.com) | 6 | [![PyPI](https://img.shields.io/pypi/v/digistyle-mcp?label=&color=2fe0cf)](https://pypi.org/project/digistyle-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/digistyle-mcp?label=&color=ffc23d)](https://github.com/sepehr071/digistyle-mcp/commits/main) | Fashion: search with filters, product details, brands, deals |
| [pasavard-mcp](https://github.com/ashkancapella/pasavard-mcp) | [Pasavard](https://pasavard.ir) (official, hosted) | 4 | [![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fashkancapella%2Fpasavard-mcp%2Fmain%2Fserver.json&query=%24.version&label=&color=2fe0cf)](https://github.com/ashkancapella/pasavard-mcp/blob/main/server.json) | [![Last commit](https://img.shields.io/github/last-commit/ashkancapella/pasavard-mcp?label=&color=ffc23d)](https://github.com/ashkancapella/pasavard-mcp/commits/main) | Digikala and Snappshop prices tracked hourly: best picks per budget against each product's 30-day low, with affiliate and cashback links |
| [emalls-ir-mcp](https://github.com/sepehr071/emalls-ir-mcp) | [Emalls](https://emalls.ir) (price comparison) | 10 | [![PyPI](https://img.shields.io/pypi/v/emalls-ir-mcp?label=&color=2fe0cf)](https://pypi.org/project/emalls-ir-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/emalls-ir-mcp?label=&color=ffc23d)](https://github.com/sepehr071/emalls-ir-mcp/commits/main) | Products across Iranian shops, every shop's offer, price history, shops |
| [mobile-ir-mcp](https://github.com/sepehr071/mobile-ir-mcp) | [Mobile.ir](https://www.mobile.ir) | 17 | [![PyPI](https://img.shields.io/pypi/v/mobile-ir-mcp?label=&color=2fe0cf)](https://pypi.org/project/mobile-ir-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/mobile-ir-mcp?label=&color=ffc23d)](https://github.com/sepehr071/mobile-ir-mcp/commits/main) | Phone specs, shop prices, price history, used phones, SIM numbers |
| [zoomit-mcp](https://github.com/sepehr071/zoomit-mcp) | [Zoomit](https://www.zoomit.ir/product) (Zoobin) | 12 | [![PyPI](https://img.shields.io/pypi/v/zoomit-mcp?label=&color=2fe0cf)](https://pypi.org/project/zoomit-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/zoomit-mcp?label=&color=ffc23d)](https://github.com/sepehr071/zoomit-mcp/commits/main) | Phone, laptop and GPU specs, shop prices, price history, comparisons, reviews |
| [snappshop-mcp](https://github.com/sepehr071/snappshop-mcp) | [Snapp! Shop](https://snappshop.ir) | 13 | [![PyPI](https://img.shields.io/pypi/v/snappshop-mcp?label=&color=2fe0cf)](https://pypi.org/project/snappshop-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/snappshop-mcp?label=&color=ffc23d)](https://github.com/sepehr071/snappshop-mcp/commits/main) | Marketplace search, categories, every seller's offer in Toman, reviews, flash sales |

### 🏠 Classifieds

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [divar-mcp](https://github.com/sepehr071/divar-mcp) | [Divar](https://divar.ir) | 31 | [![PyPI](https://img.shields.io/pypi/v/divar-mcp?label=&color=2fe0cf)](https://pypi.org/project/divar-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/divar-mcp?label=&color=ffc23d)](https://github.com/sepehr071/divar-mcp/commits/main) | Homes, cars, phones and more in any city: cheapest and best-value ads, fair-price check, market stats, new-ad alerts |
| [sheypoor-mcp](https://github.com/sepehr071/sheypoor-mcp) | [Sheypoor](https://www.sheypoor.com) | 11 | [![PyPI](https://img.shields.io/pypi/v/sheypoor-mcp?label=&color=2fe0cf)](https://pypi.org/project/sheypoor-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/sheypoor-mcp?label=&color=ffc23d)](https://github.com/sepehr071/sheypoor-mcp/commits/main) | Ads in any city, ad details, price summaries for cars and homes, shops |
| [kilid-mcp](https://github.com/sepehr071/kilid-mcp) | [Kilid](https://kilid.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/kilid-mcp?label=&color=2fe0cf)](https://pypi.org/project/kilid-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/kilid-mcp?label=&color=ffc23d)](https://github.com/sepehr071/kilid-mcp/commits/main) | Homes for sale and rent, districts, price per square metre, agencies |

### 🚗 Cars

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [bama-ir-mcp](https://github.com/sepehr071/bama-ir-mcp) | [Bama](https://bama.ir) | 12 | [![PyPI](https://img.shields.io/pypi/v/bama-ir-mcp?label=&color=2fe0cf)](https://pypi.org/project/bama-ir-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/bama-ir-mcp?label=&color=ffc23d)](https://github.com/sepehr071/bama-ir-mcp/commits/main) | Car ads, market prices, new-car price lists, dealers, specs |
| [karnameh-mcp](https://github.com/sepehr071/karnameh-mcp) | [Karnameh](https://karnameh.com) | 15 | [![PyPI](https://img.shields.io/pypi/v/karnameh-mcp?label=&color=2fe0cf)](https://pypi.org/project/karnameh-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/karnameh-mcp?label=&color=ffc23d)](https://github.com/sepehr071/karnameh-mcp/commits/main) | Used-car ads, specs and comparisons, new-car market prices and price history |
| [hamrah-mechanic-mcp](https://github.com/sepehr071/hamrah-mechanic-mcp) | [Hamrah Mechanic](https://www.hamrah-mechanic.com) | 12 | [![PyPI](https://img.shields.io/pypi/v/hamrah-mechanic-mcp?label=&color=2fe0cf)](https://pypi.org/project/hamrah-mechanic-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/hamrah-mechanic-mcp?label=&color=ffc23d)](https://github.com/sepehr071/hamrah-mechanic-mcp/commits/main) | Daily car prices, price estimates, used cars for sale, inspection fees |
| [khodro45-mcp](https://github.com/sepehr071/khodro45-mcp) | [Khodro45](https://khodro45.com) | 10 | [![PyPI](https://img.shields.io/pypi/v/khodro45-mcp?label=&color=2fe0cf)](https://pypi.org/project/khodro45-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/khodro45-mcp?label=&color=ffc23d)](https://github.com/sepehr071/khodro45-mcp/commits/main) | Used cars with inspection reports, price estimate, deals, new-car prices |

### 💄 Beauty

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [khanoumi-mcp](https://github.com/sepehr071/khanoumi-mcp) | [Khanoumi](https://www.khanoumi.com) | 12 | [![PyPI](https://img.shields.io/pypi/v/khanoumi-mcp?label=&color=2fe0cf)](https://pypi.org/project/khanoumi-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/khanoumi-mcp?label=&color=ffc23d)](https://github.com/sepehr071/khanoumi-mcp/commits/main) | Cosmetics, skin and hair care, perfume: prices, shades, reviews, deals |
| [asalbanoo-mcp](https://github.com/sepehr071/asalbanoo-mcp) | [Asal Banoo](https://asalbanooshop.com) | 12 | [![PyPI](https://img.shields.io/pypi/v/asalbanoo-mcp?label=&color=2fe0cf)](https://pypi.org/project/asalbanoo-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/asalbanoo-mcp?label=&color=ffc23d)](https://github.com/sepehr071/asalbanoo-mcp/commits/main) | Cosmetics and hair care: prices, variants, deals |

### 🍕 Food and groceries

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [snapp-mcp](https://github.com/sepehr071/snapp-mcp) | [Snappfood](https://snappfood.ir) + [SnappMarket](https://snapp.market) | 21 | [![PyPI](https://img.shields.io/pypi/v/snapp-mcp?label=&color=2fe0cf)](https://pypi.org/project/snapp-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/snapp-mcp?label=&color=ffc23d)](https://github.com/sepehr071/snapp-mcp/commits/main) | Cheapest dish near you, menus, FoodParty flash deals, groceries |
| [okala-mcp](https://github.com/sepehr071/okala-mcp) | [Okala](https://okala.com) | 16 | [![PyPI](https://img.shields.io/pypi/v/okala-mcp?label=&color=2fe0cf)](https://pypi.org/project/okala-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/okala-mcp?label=&color=ffc23d)](https://github.com/sepehr071/okala-mcp/commits/main) | Grocery stores that deliver to you, prices across stores, deals |
| [tapsifood-mcp](https://github.com/sepehr071/tapsifood-mcp) | [Tapsi Food](https://tapsi.food) | 11 | [![PyPI](https://img.shields.io/pypi/v/tapsifood-mcp?label=&color=2fe0cf)](https://pypi.org/project/tapsifood-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/tapsifood-mcp?label=&color=ffc23d)](https://github.com/sepehr071/tapsifood-mcp/commits/main) | Dishes and restaurants near you, menus, flash deals, discounted restaurants, reviews |

### ✈️ Travel and stays

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [mrbilit-mcp](https://github.com/sepehr071/mrbilit-mcp) | [MrBilit](https://mrbilit.com) | 22 | [![PyPI](https://img.shields.io/pypi/v/mrbilit-mcp?label=&color=2fe0cf)](https://pypi.org/project/mrbilit-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/mrbilit-mcp?label=&color=ffc23d)](https://github.com/sepehr071/mrbilit-mcp/commits/main) | Cheapest flights, trains, buses, taxis and hotels; seats and refund rules |
| [flytoday-mcp](https://github.com/sepehr071/flytoday-mcp) | [Flytoday](https://www.flytoday.ir) | 22 | [![PyPI](https://img.shields.io/pypi/v/flytoday-mcp?label=&color=2fe0cf)](https://pypi.org/project/flytoday-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/flytoday-mcp?label=&color=ffc23d)](https://github.com/sepehr071/flytoday-mcp/commits/main) | Flights, trains, buses, hotels, villas; CIP, eSIM, visas, activities |
| [jabama-mcp](https://github.com/sepehr071/jabama-mcp) | [Jabama](https://www.jabama.com), [Jabama Tours](https://jabama.tours), [Jabama Events](https://jabama.events) | 21 | [![PyPI](https://img.shields.io/pypi/v/jabama-mcp?label=&color=2fe0cf)](https://pypi.org/project/jabama-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/jabama-mcp?label=&color=ffc23d)](https://github.com/sepehr071/jabama-mcp/commits/main) | Stays with exact prices, group tours, events and theater tickets |
| [otaghak-mcp](https://github.com/sepehr071/otaghak-mcp) | [Otaghak](https://www.otaghak.com) | 15 | [![PyPI](https://img.shields.io/pypi/v/otaghak-mcp?label=&color=2fe0cf)](https://pypi.org/project/otaghak-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/otaghak-mcp?label=&color=ffc23d)](https://github.com/sepehr071/otaghak-mcp/commits/main) | Villas and cottages: availability, exact stay price, reviews, hosts |
| [alibaba-ir-mcp](https://github.com/sepehr071/alibaba-ir-mcp) | [Alibaba](https://www.alibaba.ir) | 14 | [![PyPI](https://img.shields.io/pypi/v/alibaba-ir-mcp?label=&color=2fe0cf)](https://pypi.org/project/alibaba-ir-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/alibaba-ir-mcp?label=&color=ffc23d)](https://github.com/sepehr071/alibaba-ir-mcp/commits/main) | Cheapest domestic and international flights, trains, buses, hotels, villas and tours |
| [eghamat24-mcp](https://github.com/sepehr071/eghamat24-mcp) | [Eghamat24](https://www.eghamat24.com) | 14 | [![PyPI](https://img.shields.io/pypi/v/eghamat24-mcp?label=&color=2fe0cf)](https://pypi.org/project/eghamat24-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/eghamat24-mcp?label=&color=ffc23d)](https://github.com/sepehr071/eghamat24-mcp/commits/main) | Hotels: room prices for your dates, price calendar, deals, reviews, tours |
| [snapptrip-mcp](https://github.com/sepehr071/snapptrip-mcp) | [SnappTrip](https://www.snapptrip.com) | 10 | [![PyPI](https://img.shields.io/pypi/v/snapptrip-mcp?label=&color=2fe0cf)](https://pypi.org/project/snapptrip-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/snapptrip-mcp?label=&color=ffc23d)](https://github.com/sepehr071/snapptrip-mcp/commits/main) | Hotels: search, rooms, price calendar, reviews; domestic flights and fares |
| [raja-mcp](https://github.com/sepehr071/raja-mcp) | [Raja](https://www.raja.ir) | 5 | [![PyPI](https://img.shields.io/pypi/v/raja-mcp?label=&color=2fe0cf)](https://pypi.org/project/raja-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/raja-mcp?label=&color=ffc23d)](https://github.com/sepehr071/raja-mcp/commits/main) | Trains: stations, search with prices and free seats, stops and timetables, announcements |
| [iran-bus-mcp](https://github.com/sepehr071/iran-bus-mcp) | [Safar724](https://safar724.com) | 5 | [![PyPI](https://img.shields.io/pypi/v/iran-bus-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-bus-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-bus-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-bus-mcp/commits/main) | Bus trips with Toman prices and free seats, the cheapest ticket, terminals |

### 🗺️ Maps, roads and weather

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [neshan-mcp](https://github.com/sepehr071/neshan-mcp) | [Neshan](https://neshan.org) | 11 | [![PyPI](https://img.shields.io/pypi/v/neshan-mcp?label=&color=2fe0cf)](https://pypi.org/project/neshan-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/neshan-mcp?label=&color=ffc23d)](https://github.com/sepehr071/neshan-mcp/commits/main) | Place search, reviews, nearby places, reverse geocoding, air quality, car, bike, walking and transit directions, traffic-zone checks |
| [balad-mcp](https://github.com/sepehr071/balad-mcp) | [Balad](https://balad.ir) | 9 | [![PyPI](https://img.shields.io/pypi/v/balad-mcp?label=&color=2fe0cf)](https://pypi.org/project/balad-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/balad-mcp?label=&color=ffc23d)](https://github.com/sepehr071/balad-mcp/commits/main) | Places and addresses, nearby and nearest by driving time, places along a route, hours, reviews, driving directions with live traffic |
| [iran-roads-mcp](https://github.com/sepehr071/iran-roads-mcp) | [141.ir](https://141.ir) | 8 | [![PyPI](https://img.shields.io/pypi/v/iran-roads-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-roads-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-roads-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-roads-mcp/commits/main) | Road bulletins, closures, traffic restrictions, road works, road weather, main routes |
| [iran-weather-mcp](https://github.com/sepehr071/iran-weather-mcp) | [IRIMO](https://www.irimo.ir) | 9 | [![PyPI](https://img.shields.io/pypi/v/iran-weather-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-weather-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-weather-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-weather-mcp/commits/main) | City forecasts, live observations, weather warnings, road and airport weather, bulletins |

### 🩺 Health

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [paziresh24-mcp](https://github.com/sepehr071/paziresh24-mcp) | [Paziresh24](https://www.paziresh24.com) | 12 | [![PyPI](https://img.shields.io/pypi/v/paziresh24-mcp?label=&color=2fe0cf)](https://pypi.org/project/paziresh24-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/paziresh24-mcp?label=&color=ffc23d)](https://github.com/sepehr071/paziresh24-mcp/commits/main) | Doctors, visit prices, reviews, free appointment slots |
| [doctoreto-mcp](https://github.com/sepehr071/doctoreto-mcp) | [Doctoreto](https://doctoreto.com) | 14 | [![PyPI](https://img.shields.io/pypi/v/doctoreto-mcp?label=&color=2fe0cf)](https://pypi.org/project/doctoreto-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/doctoreto-mcp?label=&color=ffc23d)](https://github.com/sepehr071/doctoreto-mcp/commits/main) | Doctors, visit fees, free slots, reviews, clinics, labs, offers |
| [exiryab-mcp](https://github.com/sshnevis/exiryab-mcp) | [ExirYab](https://exiryab.com) (official) | 3 | [![PyPI](https://img.shields.io/pypi/v/exiryab-mcp?label=&color=2fe0cf)](https://pypi.org/project/exiryab-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sshnevis/exiryab-mcp?label=&color=ffc23d)](https://github.com/sshnevis/exiryab-mcp/commits/main) | Find a doctor by name, city and specialty: profile, clinics, phones, hours, map location |
| [darukade-mcp](https://github.com/sepehr071/darukade-mcp) | [Darukade](https://darukade.com) (online pharmacy) | 12 | [![PyPI](https://img.shields.io/pypi/v/darukade-mcp?label=&color=2fe0cf)](https://pypi.org/project/darukade-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/darukade-mcp?label=&color=ffc23d)](https://github.com/sepehr071/darukade-mcp/commits/main) | Pharmacy and care products: prices, cheapest, ingredients, usage, reviews |

### 📚 Books

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [taaghche-mcp](https://github.com/sepehr071/taaghche-mcp) | [Taaghche](https://taaghche.com) | 12 | [![PyPI](https://img.shields.io/pypi/v/taaghche-mcp?label=&color=2fe0cf)](https://pypi.org/project/taaghche-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/taaghche-mcp?label=&color=ffc23d)](https://github.com/sepehr071/taaghche-mcp/commits/main) | Ebooks and audiobooks: prices, discounts, reviews, bestsellers, free books |
| [fidibo-mcp](https://github.com/sepehr071/fidibo-mcp) | [Fidibo](https://fidibo.com) | 11 | [![PyPI](https://img.shields.io/pypi/v/fidibo-mcp?label=&color=2fe0cf)](https://pypi.org/project/fidibo-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/fidibo-mcp?label=&color=ffc23d)](https://github.com/sepehr071/fidibo-mcp/commits/main) | Ebooks and audiobooks: prices, Fidibo Plus, reviews, bestsellers, free books |
| [30book-mcp](https://github.com/sepehr071/30book-mcp) | [30book](https://www.30book.com) | 14 | [![PyPI](https://img.shields.io/pypi/v/30book-mcp?label=&color=2fe0cf)](https://pypi.org/project/30book-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/30book-mcp?label=&color=ffc23d)](https://github.com/sepehr071/30book-mcp/commits/main) | Printed books: list and discounted price, stock, editions, ISBN, deals |
| [iranketab-mcp](https://github.com/sepehr071/iranketab-mcp) | [Iranketab](https://www.iranketab.ir) | 13 | [![PyPI](https://img.shields.io/pypi/v/iranketab-mcp?label=&color=2fe0cf)](https://pypi.org/project/iranketab-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iranketab-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iranketab-mcp/commits/main) | Printed books: translations and editions compared, ratings, reviews, prices |

### 🎓 Learning, apps and downloads

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [maktabkhooneh-mcp](https://github.com/sepehr071/maktabkhooneh-mcp) | [Maktabkhooneh](https://maktabkhooneh.org) | 12 | [![PyPI](https://img.shields.io/pypi/v/maktabkhooneh-mcp?label=&color=2fe0cf)](https://pypi.org/project/maktabkhooneh-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/maktabkhooneh-mcp?label=&color=ffc23d)](https://github.com/sepehr071/maktabkhooneh-mcp/commits/main) | Persian online courses: cheapest and free courses, deals, curriculum, teachers, reviews |
| [iran-apps-mcp](https://github.com/sepehr071/iran-apps-mcp) | [Cafe Bazaar](https://cafebazaar.ir) and [Myket](https://myket.ir) | 6 | [![PyPI](https://img.shields.io/pypi/v/iran-apps-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-apps-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-apps-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-apps-mcp/commits/main) | Android apps: search, compare across both stores, top lists, similar apps |
| [iran-downloads-mcp](https://github.com/sepehr071/iran-downloads-mcp) | [Soft98](https://soft98.ir), [P30Download](https://p30download.ir), [Downloadly](https://downloadly.ir), [VGDL](https://vgdl.ir) | 4 | [![PyPI](https://img.shields.io/pypi/v/iran-downloads-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-downloads-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-downloads-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-downloads-mcp/commits/main) | Metadata-only search of software and game download sites: returns the item page, never a download link |
| [faradars-mcp](https://github.com/sepehr071/faradars-mcp) | [Faradars](https://faradars.org) | 16 | [![PyPI](https://img.shields.io/pypi/v/faradars-mcp?label=&color=2fe0cf)](https://pypi.org/project/faradars-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/faradars-mcp?label=&color=ffc23d)](https://github.com/sepehr071/faradars-mcp/commits/main) | Persian online courses: prices, syllabus, instructors, learning paths, offers |

### 💼 Jobs and freelance

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [jobinja-mcp](https://github.com/sepehr071/jobinja-mcp) | [Jobinja](https://jobinja.ir) | 10 | [![PyPI](https://img.shields.io/pypi/v/jobinja-mcp?label=&color=2fe0cf)](https://pypi.org/project/jobinja-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/jobinja-mcp?label=&color=ffc23d)](https://github.com/sepehr071/jobinja-mcp/commits/main) | Job search, ad details, companies, salary stats, skills in demand |
| [jobvision-mcp](https://github.com/sepehr071/jobvision-mcp) | [Jobvision](https://jobvision.ir) | 14 | [![PyPI](https://img.shields.io/pypi/v/jobvision-mcp?label=&color=2fe0cf)](https://pypi.org/project/jobvision-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/jobvision-mcp?label=&color=ffc23d)](https://github.com/sepehr071/jobvision-mcp/commits/main) | Job search, advertised pay, companies, interview reports, job market |
| [irantalent-mcp](https://github.com/sepehr071/irantalent-mcp) | [IranTalent](https://www.irantalent.com) | 11 | [![PyPI](https://img.shields.io/pypi/v/irantalent-mcp?label=&color=2fe0cf)](https://pypi.org/project/irantalent-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/irantalent-mcp?label=&color=ffc23d)](https://github.com/sepehr071/irantalent-mcp/commits/main) | Job search, companies, employee reviews, salary reports |
| [quera-mcp](https://github.com/sepehr071/quera-mcp) | [Quera](https://quera.org) | 14 | [![PyPI](https://img.shields.io/pypi/v/quera-mcp?label=&color=2fe0cf)](https://pypi.org/project/quera-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/quera-mcp?label=&color=ffc23d)](https://github.com/sepehr071/quera-mcp/commits/main) | Tech jobs, companies, salaries, contests, programming problems, courses and bootcamps |
| [iran-jobs-mcp](https://github.com/sepehr071/iran-jobs-mcp) | [IranTalent](https://www.irantalent.com), [Jobinja](https://jobinja.ir), [Jobvision](https://jobvision.ir) | 37 | [![PyPI](https://img.shields.io/pypi/v/iran-jobs-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-jobs-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-jobs-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-jobs-mcp/commits/main) | Job ads, companies, reviews, interview reports and pay on three job sites side by side |
| [ponisha-mcp](https://github.com/sepehr071/ponisha-mcp) | [Ponisha](https://ponisha.ir) | 14 | [![PyPI](https://img.shields.io/pypi/v/ponisha-mcp?label=&color=2fe0cf)](https://pypi.org/project/ponisha-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/ponisha-mcp?label=&color=ffc23d)](https://github.com/sepehr071/ponisha-mcp/commits/main) | Freelance projects and bids, freelancers, services, skill demand |
| [karlancer-mcp](https://github.com/sepehr071/karlancer-mcp) | [Karlancer](https://www.karlancer.com) | 14 | [![PyPI](https://img.shields.io/pypi/v/karlancer-mcp?label=&color=2fe0cf)](https://pypi.org/project/karlancer-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/karlancer-mcp?label=&color=ffc23d)](https://github.com/sepehr071/karlancer-mcp/commits/main) | Freelance projects, freelancers, services, market rates, trending skills |

### 📈 Markets and economy

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [tsetmc-mcp](https://github.com/sepehr071/tsetmc-mcp) | [TSETMC](https://tsetmc.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/tsetmc-mcp?label=&color=2fe0cf)](https://pypi.org/project/tsetmc-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/tsetmc-mcp?label=&color=ffc23d)](https://github.com/sepehr071/tsetmc-mcp/commits/main) | Tehran Stock Exchange quotes, movers, order book, history, indices, real versus legal trading (Rial) |
| [codal-mcp](https://github.com/sepehr071/codal-mcp) | [Codal](https://codal.ir) | 5 | [![PyPI](https://img.shields.io/pypi/v/codal-mcp?label=&color=2fe0cf)](https://pypi.org/project/codal-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/codal-mcp?label=&color=ffc23d)](https://github.com/sepehr071/codal-mcp/commits/main) | Listed companies' filings: financial statements, EPS, monthly activity reports as tables, meeting decisions (million Rial) |
| [ifb-mcp](https://github.com/sepehr071/ifb-mcp) | [Iran Fara Bourse](https://www.ifb.ir) | 16 | [![PyPI](https://img.shields.io/pypi/v/ifb-mcp?label=&color=2fe0cf)](https://pypi.org/project/ifb-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/ifb-mcp?label=&color=ffc23d)](https://github.com/sepehr071/ifb-mcp/commits/main) | Bond and sukuk yields, treasury bills, yield curve, IPOs, announcements, market stats (Rial) |
| [fipiran-mcp](https://github.com/sepehr071/fipiran-mcp) | [Fipiran](https://fipiran.ir) | 11 | [![PyPI](https://img.shields.io/pypi/v/fipiran-mcp?label=&color=2fe0cf)](https://pypi.org/project/fipiran-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/fipiran-mcp?label=&color=ffc23d)](https://github.com/sepehr071/fipiran-mcp/commits/main) | Mutual funds and ETFs: NAV, returns, size, managers, fund comparison |
| [ime-mcp](https://github.com/sepehr071/ime-mcp) | [Iran Mercantile Exchange](https://www.ime.co.ir) | 14 | [![PyPI](https://img.shields.io/pypi/v/ime-mcp?label=&color=2fe0cf)](https://pypi.org/project/ime-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/ime-mcp?label=&color=ffc23d)](https://github.com/sepehr071/ime-mcp/commits/main) | Commodity trades, supply offers, price history, market totals, options, deposit certificates (Rial) |
| [iran-brokers-mcp](https://github.com/sepehr071/iran-brokers-mcp) | [Mofid](https://www.emofid.com), [Agah](https://agah.com) | 22 | [![PyPI](https://img.shields.io/pypi/v/iran-brokers-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-brokers-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-brokers-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-brokers-mcp/commits/main) | Stocks, ETFs and funds, options, bonds and sukuk, gold and coin, screeners, Codal news, through two brokers (Rial) |
| [cbi-mcp](https://github.com/sepehr071/cbi-mcp) | [Central Bank of Iran](https://www.cbi.ir) | 11 | [![PyPI](https://img.shields.io/pypi/v/cbi-mcp?label=&color=2fe0cf)](https://pypi.org/project/cbi-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/cbi-mcp?label=&color=ffc23d)](https://github.com/sepehr071/cbi-mcp/commits/main) | Official exchange rates and their history, inflation, policy rates, liquidity, bond auctions, news (Rial) |
| [amar-mcp](https://github.com/sepehr071/amar-mcp) | [Statistical Centre of Iran](https://amar.org.ir) | 12 | [![PyPI](https://img.shields.io/pypi/v/amar-mcp?label=&color=2fe0cf)](https://pypi.org/project/amar-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/amar-mcp?label=&color=ffc23d)](https://github.com/sepehr071/amar-mcp/commits/main) | CPI inflation, unemployment, population, GDP, producer prices, release tables and calendar |

### 📊 Prices, news and public records

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [tgju-mcp](https://github.com/sepehr071/tgju-mcp) | [TGJU](https://www.tgju.org) | 6 | [![PyPI](https://img.shields.io/pypi/v/tgju-mcp?label=&color=2fe0cf)](https://pypi.org/project/tgju-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/tgju-mcp?label=&color=ffc23d)](https://github.com/sepehr071/tgju-mcp/commits/main) | Live gold, coin, dollar, euro and crypto prices, market tables, daily history |
| [iran-crypto-mcp](https://github.com/sepehr071/iran-crypto-mcp) | [Nobitex](https://nobitex.ir), [Wallex](https://wallex.ir), [Bitpin](https://bitpin.ir), [Ramzinex](https://ramzinex.com), [Tabdeal](https://tabdeal.org), [OMPFinex](https://ompfinex.com), [Exir](https://exir.io) | 12 | [![PyPI](https://img.shields.io/pypi/v/iran-crypto-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-crypto-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-crypto-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-crypto-mcp/commits/main) | Compare a coin's price across 7 exchanges in Toman, order books, trades, candles, top movers |
| [milligold-mcp](https://github.com/sepehr071/milligold-mcp) | [Milli.gold](https://milli.gold) | 8 | [![PyPI](https://img.shields.io/pypi/v/milligold-mcp?label=&color=2fe0cf)](https://pypi.org/project/milligold-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/milligold-mcp?label=&color=ffc23d)](https://github.com/sepehr071/milligold-mcp/commits/main) | Live 18k gold price per gram, history, fees and trade cost quotes, latest news and help articles, platform statistics |
| [iran-gold-mcp](https://github.com/sepehr071/iran-gold-mcp) | [Milli.gold](https://milli.gold), [Wallgold](https://wallgold.ir), [Melligold](https://melligold.com), [Daric](https://daric.gold), [Taline](https://taline.ir) | 3 | [![PyPI](https://img.shields.io/pypi/v/iran-gold-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-gold-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-gold-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-gold-mcp/commits/main) | Compare the live 18k gold buy and sell price per gram on 5 platforms in Toman, cheapest to buy and best to sell, Milli.gold history |
| [iran-news-mcp](https://github.com/sepehr071/iran-news-mcp) | [Mehr](https://www.mehrnews.com), [Khabaronline](https://www.khabaronline.ir), [Hamshahri](https://www.hamshahrionline.ir), [Tabnak](https://www.tabnak.ir), [Entekhab](https://www.entekhab.ir), [Asriran](https://www.asriran.com), [Zoomit](https://www.zoomit.ir), [Digiato](https://digiato.com), [Varzesh3](https://www.varzesh3.com), [Khabarvarzeshi](https://www.khabarvarzeshi.com) | 6 | [![PyPI](https://img.shields.io/pypi/v/iran-news-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-news-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-news-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-news-mcp/commits/main) | Latest headlines by source and category, keyword search, full article text |
| [digiato-mcp](https://github.com/sepehr071/digiato-mcp) | [Digiato](https://digiato.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/digiato-mcp?label=&color=2fe0cf)](https://pypi.org/project/digiato-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/digiato-mcp?label=&color=ffc23d)](https://github.com/sepehr071/digiato-mcp/commits/main) | Tech news: latest, by category or tag, search, reviews, full articles |
| [iran-quake-mcp](https://github.com/sepehr071/iran-quake-mcp) | [IRSC](https://irsc.ut.ac.ir), [USGS](https://earthquake.usgs.gov), [EMSC](https://www.emsc-csem.org) | 5 | [![PyPI](https://img.shields.io/pypi/v/iran-quake-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-quake-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-quake-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-quake-mcp/commits/main) | Latest and strongest earthquakes in Iran, history search, event detail, activity stats |
| [qavanin-mcp](https://github.com/sepehr071/qavanin-mcp) | [qavanin.ir](https://qavanin.ir) | 7 | [![PyPI](https://img.shields.io/pypi/v/qavanin-mcp?label=&color=2fe0cf)](https://pypi.org/project/qavanin-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/qavanin-mcp?label=&color=ffc23d)](https://github.com/sepehr071/qavanin-mcp/commits/main) | 168,000 laws, regulations and court votes: search, full text, one article, amendments, related documents |
| [iran-tax-mcp](https://github.com/sepehr071/iran-tax-mcp) | [tax.gov.ir](https://tax.gov.ir), [stuffid.tax.gov.ir](https://stuffid.tax.gov.ir), [regulation.tax.gov.ir](https://regulation.tax.gov.ir) | 6 | [![PyPI](https://img.shields.io/pypi/v/iran-tax-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-tax-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-tax-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-tax-mcp/commits/main) | E-invoice goods/service IDs with VAT rate, activity codes, property transaction values, tax laws and circulars, official FAQ |
| [iran-insurance-mcp](https://github.com/sepehr071/iran-insurance-mcp) | [BimeBazar](https://bimebazar.com), [Azki](https://www.azki.com) | 18 | [![PyPI](https://img.shields.io/pypi/v/iran-insurance-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-insurance-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-insurance-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-insurance-mcp/commits/main) | Insurers and ratings, travel, third-party, car body, motorcycle, fire and health quotes side by side |
| [rasmio-mcp](https://github.com/sepehr071/rasmio-mcp) | [Rasmio](https://rasmio.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/rasmio-mcp?label=&color=2fe0cf)](https://pypi.org/project/rasmio-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/rasmio-mcp?label=&color=ffc23d)](https://github.com/sepehr071/rasmio-mcp/commits/main) | Iranian companies, board members, Official Gazette ads, products, brands, trademarks and patents (Rial) |
| [varzesh3-mcp](https://github.com/sepehr071/varzesh3-mcp) | [Varzesh3](https://www.varzesh3.com) | 18 | [![PyPI](https://img.shields.io/pypi/v/varzesh3-mcp?label=&color=2fe0cf)](https://pypi.org/project/varzesh3-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/varzesh3-mcp?label=&color=ffc23d)](https://github.com/sepehr071/varzesh3-mcp/commits/main) | Live scores, league tables, fixtures, teams, players, top scorers, transfers, TV schedule, news |
| [gamefa-mcp](https://github.com/sepehr071/gamefa-mcp) | [Gamefa](https://gamefa.com) | 13 | [![PyPI](https://img.shields.io/pypi/v/gamefa-mcp?label=&color=2fe0cf)](https://pypi.org/project/gamefa-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/gamefa-mcp?label=&color=ffc23d)](https://github.com/sepehr071/gamefa-mcp/commits/main) | Game and film news, reviews with scores, game and film profiles, upcoming releases |
| [iran-vod-mcp](https://github.com/sepehr071/iran-vod-mcp) | [Filimo](https://www.filimo.com), [Namava](https://www.namava.ir) | 13 | [![PyPI](https://img.shields.io/pypi/v/iran-vod-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-vod-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-vod-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-vod-mcp/commits/main) | Films and series on Filimo and Namava: search, where to watch, title details, episodes, new releases, collections, plans |
| [time-ir-mcp](https://github.com/sepehr071/time-ir-mcp) | [Time.ir](https://www.time.ir) | 13 | [![PyPI](https://img.shields.io/pypi/v/time-ir-mcp?label=&color=2fe0cf)](https://pypi.org/project/time-ir-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/time-ir-mcp?label=&color=ffc23d)](https://github.com/sepehr071/time-ir-mcp/commits/main) | Jalali, Gregorian and Hijri dates, holidays and long weekends, events, prayer times, qibla |
| [rrk-mcp](https://github.com/sepehr071/rrk-mcp) | [Official Gazette](https://rrk.ir) (rrk.ir) | 5 | [![PyPI](https://img.shields.io/pypi/v/rrk-mcp?label=&color=2fe0cf)](https://pypi.org/project/rrk-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/rrk-mcp?label=&color=ffc23d)](https://github.com/sepehr071/rrk-mcp/commits/main) | Laws, regulations and rulings published in the Official Gazette: search, latest, full text |
| [iran-cloud-status-mcp](https://github.com/sepehr071/iran-cloud-status-mcp) | [ArvanCloud](https://www.arvancloud.ir), [Hamravesh](https://hamravesh.com), [Chabokan](https://chabokan.net), [Liara](https://liara.ir) | 10 | [![PyPI](https://img.shields.io/pypi/v/iran-cloud-status-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-cloud-status-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-cloud-status-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-cloud-status-mcp/commits/main) | Live status, incidents, planned maintenance, reliability, public prices compared |

### 🎬 Video, radio and events

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [aparat-mcp](https://github.com/sepehr071/aparat-mcp) | [Aparat](https://www.aparat.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/aparat-mcp?label=&color=2fe0cf)](https://pypi.org/project/aparat-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/aparat-mcp?label=&color=ffc23d)](https://github.com/sepehr071/aparat-mcp/commits/main) | Video search, video details and comments, related videos, channels, categories, trending |
| [namasha-mcp](https://github.com/sepehr071/namasha-mcp) | [Namasha](https://www.namasha.com) | 9 | [![PyPI](https://img.shields.io/pypi/v/namasha-mcp?label=&color=2fe0cf)](https://pypi.org/project/namasha-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/namasha-mcp?label=&color=ffc23d)](https://github.com/sepehr071/namasha-mcp/commits/main) | Video search, video details and comments, channels, featured videos, categories |
| [telewebion-mcp](https://github.com/sepehr071/telewebion-mcp) | [Telewebion](https://telewebion.ir) | 7 | [![PyPI](https://img.shields.io/pypi/v/telewebion-mcp?label=&color=2fe0cf)](https://pypi.org/project/telewebion-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/telewebion-mcp?label=&color=ffc23d)](https://github.com/sepehr071/telewebion-mcp/commits/main) | IRIB TV channels, schedules, what's on now, programs, episodes, live sports |
| [iranseda-mcp](https://github.com/sepehr071/iranseda-mcp) | [Iranseda](https://www.iranseda.ir) | 9 | [![PyPI](https://img.shields.io/pypi/v/iranseda-mcp?label=&color=2fe0cf)](https://pypi.org/project/iranseda-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iranseda-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iranseda-mcp/commits/main) | IRIB radio channels, live streams and schedules, programs, audiobooks, music, Quran |
| [cinematicket-mcp](https://github.com/sepehr071/cinematicket-mcp) | [Cinematicket](https://cinematicket.org) | 10 | [![PyPI](https://img.shields.io/pypi/v/cinematicket-mcp?label=&color=2fe0cf)](https://pypi.org/project/cinematicket-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/cinematicket-mcp?label=&color=ffc23d)](https://github.com/sepehr071/cinematicket-mcp/commits/main) | Films now showing, cinemas, showtimes and ticket prices, upcoming films, theatre, box office |
| [tiwall-mcp](https://github.com/sepehr071/tiwall-mcp) | [Tiwall](https://www.tiwall.com) | 9 | [![PyPI](https://img.shields.io/pypi/v/tiwall-mcp?label=&color=2fe0cf)](https://pypi.org/project/tiwall-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/tiwall-mcp?label=&color=ffc23d)](https://github.com/sepehr071/tiwall-mcp/commits/main) | Theatre, concerts and events: search, sessions and prices, venues, reviews |

### 📖 Dictionary, encyclopedia, poetry and community

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [iran-dictionary-mcp](https://github.com/sepehr071/iran-dictionary-mcp) | [Abadis](https://abadis.ir), [Vajehyab](https://vajehyab.com) | 7 | [![PyPI](https://img.shields.io/pypi/v/iran-dictionary-mcp?label=&color=2fe0cf)](https://pypi.org/project/iran-dictionary-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/iran-dictionary-mcp?label=&color=ffc23d)](https://github.com/sepehr071/iran-dictionary-mcp/commits/main) | Word meanings, synonyms, English and Persian translation, Persian names |
| [persian-wikipedia-mcp](https://github.com/sepehr071/persian-wikipedia-mcp) | [Persian Wikipedia](https://fa.wikipedia.org) | 9 | [![PyPI](https://img.shields.io/pypi/v/persian-wikipedia-mcp?label=&color=2fe0cf)](https://pypi.org/project/persian-wikipedia-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/persian-wikipedia-mcp?label=&color=ffc23d)](https://github.com/sepehr071/persian-wikipedia-mcp/commits/main) | Article search, summaries, full text and sections, infoboxes, trending, nearby places |
| [ganjoor-mcp](https://github.com/sepehr071/ganjoor-mcp) | [Ganjoor](https://ganjoor.net) | 18 | [![PyPI](https://img.shields.io/pypi/v/ganjoor-mcp?label=&color=2fe0cf)](https://pypi.org/project/ganjoor-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/ganjoor-mcp?label=&color=ffc23d)](https://github.com/sepehr071/ganjoor-mcp/commits/main) | Classical Persian poetry: poem search by words or meaning, the poem a quoted line comes from, couplet meanings, poets, meters, recitations, Hafez faal |
| [virgool-mcp](https://github.com/sepehr071/virgool-mcp) | [Virgool](https://virgool.io) | 11 | [![PyPI](https://img.shields.io/pypi/v/virgool-mcp?label=&color=2fe0cf)](https://pypi.org/project/virgool-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/virgool-mcp?label=&color=ffc23d)](https://github.com/sepehr071/virgool-mcp/commits/main) | Persian blog posts, comments, authors, topics, tags, publications |
| [ninisite-mcp](https://github.com/sepehr071/ninisite-mcp) | [Ninisite](https://www.ninisite.com) | 8 | [![PyPI](https://img.shields.io/pypi/v/ninisite-mcp?label=&color=2fe0cf)](https://pypi.org/project/ninisite-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/ninisite-mcp?label=&color=ffc23d)](https://github.com/sepehr071/ninisite-mcp/commits/main) | Parenting forum topics, hot threads, articles, pregnancy week by week |

### 💳 Your own accounts (need a token or sign-in)

| Server | Site | Tools | Version | Updated | What your agent can do |
|---|---|---:|:---:|:---:|---|
| [payping-mcp](https://github.com/sepehr071/payping-mcp) | [PayPing](https://www.payping.ir) | 21 | [![PyPI](https://img.shields.io/pypi/v/payping-mcp?label=&color=2fe0cf)](https://pypi.org/project/payping-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/payping-mcp?label=&color=ffc23d)](https://github.com/sepehr071/payping-mcp/commits/main) | Read balance, sales, customers; create products, payment links, coupons, invoices |
| [bale-mcp](https://github.com/sepehr071/bale-mcp) | [Bale](https://bale.ai) messenger | 13 | [![PyPI](https://img.shields.io/pypi/v/bale-mcp?label=&color=2fe0cf)](https://pypi.org/project/bale-mcp/) | [![Last commit](https://img.shields.io/github/last-commit/sepehr071/bale-mcp?label=&color=ffc23d)](https://github.com/sepehr071/bale-mcp/commits/main) | Read and answer your bot's messages, ask and wait for replies, send files |
| [swapwallet-mcp](https://github.com/SwapWallet/swapwallet-mcp) | [SwapWallet](https://swapwallet.app) (official, hosted) | 13 | [![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fapp.swapwallet%252Fmcp%2Fversions%2Flatest&query=%24.server.version&label=&color=2fe0cf)](https://registry.modelcontextprotocol.io/v0.1/servers/app.swapwallet%2Fmcp/versions/latest) | [![Last commit](https://img.shields.io/github/last-commit/SwapWallet/swapwallet-mcp?label=&color=ffc23d)](https://github.com/SwapWallet/swapwallet-mcp/commits/main) | Read balances, P&L and history; request swaps, transfers and withdrawals that run only after you approve them in Telegram |

Every tool, with a one-line summary: [TOOLS.md](TOOLS.md).

## For AI agents

This repo is built to be read by agents as much as by people:

| File | What it is |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Which server to pick for which task, conventions, safety rules, how to work in this repo |
| [`servers.json`](servers.json) | Machine-readable catalog: package or URL, version, category, env vars and every tool of each server |
| [`TOOLS.md`](TOOLS.md) | All 1168 tools grouped by server, one line each |
| [`llms.txt`](llms.txt) | Short index for LLMs ([llmstxt.org](https://llmstxt.org)) |
| [`.mcp.json`](.mcp.json) | Ready-to-use config for every server |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The `iran-mcp` plugin marketplace: one plugin per server plus bundles |
| [`plugins/`](plugins) | Each plugin: its MCP server (a package pinned to a release, or a hosted server's URL) and a `SKILL.md` with when to use it and its rules |
| [`PLUGINS.md`](PLUGINS.md) | Agent compatibility, and how a server release reaches plugin users |

Paste this into your agent to set it up:

```text
Read https://raw.githubusercontent.com/sepehr071/iran-mcp/main/AGENTS.md, then add the MCP servers I need for <task> to my MCP config.
```

## Shared conventions

- **Prices are Toman**, even where the site's API returns Rial. The exceptions are market data that is quoted in Rial:
  `tsetmc-mcp`, `codal-mcp`, `ifb-mcp`, `ime-mcp`, `cbi-mcp` and the NAV in `fipiran-mcp`. Their skills name the unit.
- **Site servers are read-only.** Shop, travel, health and book servers never log in, fill a basket, book or pay.
  `payping-mcp` and `bale-mcp` can write, but only to your own account, with your token, on your machine.
  `swapwallet-mcp` works on your own SwapWallet account after you sign in, and a swap, transfer or withdrawal it asks
  for runs only after you approve it in Telegram.
- **Images:** product, stay, hotel and doctor results carry an `image` URL where the site has one.
- **Proxy:** every package server reads an optional `<NAME>_MCP_PROXY` env var (e.g. `DIGIKALA_MCP_PROXY`) for sites
  that block your IP. System proxy settings are ignored. See [`servers.json`](servers.json) for exact names.
- Same layout for every package server: `src/<pkg>/http.py`, `registry.py`, `server.py`, offline tests on recorded fixtures,
  `-m live` tests against the real site, published to PyPI and the [MCP Registry](https://registry.modelcontextprotocol.io).

## Working from source

Each server lives in its own repo and is pinned here as a git submodule under `servers/`. A hosted server's repo
holds its `server.json` and client configs, not its code; `catalog.py` reads its tools from the server card it
publishes.

```bash
git clone --recurse-submodules https://github.com/sepehr071/iran-mcp
cd iran-mcp/servers/digikala-mcp
uv sync && uv run pytest -q          # offline tests
uv run pytest -m live -q             # against the real site
```

Pull every server to its latest `main` and rebuild the catalog:

```bash
git submodule update --init --remote
python scripts/catalog.py            # rewrites servers.json, TOOLS.md, .mcp.json, plugins/, .claude-plugin/
python scripts/banner.py             # redraws the banners with the new counts
claude plugin validate .             # checks the marketplace and every plugin
```

A nightly GitHub Action does all of this and commits the result. The full release flow is in [PLUGINS.md](PLUGINS.md).

Bugs and feature requests for a server go to that server's own repo.

## FAQ

<details>
<summary><b>Are these official?</b></summary>

All but three are unofficial and not affiliated with the sites. They call the same endpoints the sites' own web
apps use. Those APIs are undocumented and can change; open an issue on the server's repo when one breaks.
`swapwallet-mcp` is SwapWallet's own server, documented at [swapwallet.app/docs/mcp](https://swapwallet.app/docs/mcp).
`exiryab-mcp` is ExirYab's own server, on the public API listed in [exiryab.com/llms.txt](https://exiryab.com/llms.txt).
`pasavard-mcp` is Pasavard's own hosted server; its store links are affiliate links, and every result says so.
</details>

<details>
<summary><b>A site times out or returns 403 from outside Iran.</b></summary>

Some sites block foreign IPs. Set that server's proxy variable, e.g. `DIGIKALA_MCP_PROXY=http://127.0.0.1:8080`,
to a proxy with an Iranian exit.
</details>

<details>
<summary><b>Can my agent order or pay for me?</b></summary>

Not on the sites: the site servers are read-only on purpose. Your agent finds and compares; you buy. The exception
is your own SwapWallet account: with `swapwallet-mcp` your agent can ask for a swap, transfer or withdrawal, and nothing
moves until you approve it in Telegram.
</details>

<details>
<summary><b>Do I need Python?</b></summary>

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). `uvx` downloads the right Python and the
package on first run. `pasavard-mcp` and `swapwallet-mcp` run on their sites' servers and need nothing installed.
</details>

<details>
<summary><b>How do I get updates?</b></summary>

Plugins pin each package server to a release, so a plugin update is a server update. `pasavard-mcp` and `swapwallet-mcp` are hosted:
they change whenever their sites deploy them, and a plugin update only brings a new skill. Turn on auto-update once in
`/plugin` → **Marketplaces** → `iran-mcp`, or run `claude plugin update <name>@iran-mcp`. A plain
`uvx digikala-mcp` config keeps running its cached copy; run `uvx digikala-mcp@latest --help` once and restart
your client to upgrade it.
</details>

If this saves you some tab-hopping, a star on the repo helps other people find it.

## Author

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="assets/author-banner.png" alt="Sepehr Radmard: open-source MCP servers for the Iranian web. LinkedIn: linkedin.com/in/sepehr-radmard" width="100%"></a>

Built and maintained by **Sepehr Radmard** (سپهر رادمرد). Connect on [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) or follow [@sepehr071 on GitHub](https://github.com/sepehr071) for more MCP servers for Iranian websites. If this repo saves you some tab-hopping, a star helps other people find it.

## Support

<a href="https://ppng.ir/mcpfarsi"><img src="assets/donate.svg" alt="Support iran-mcp: donate on PayPing" width="100%"></a>

These servers are free and maintained in spare time. If they help you, you can support the work with a donation on [PayPing](https://ppng.ir/mcpfarsi). Starring the repo, reporting broken servers and sharing it also help.

## License

<a href="https://www.linkedin.com/in/sepehr-radmard"><img src="https://raw.githubusercontent.com/sepehr071/iran-mcp/main/assets/license-banner.png" alt="استفادهٔ شخصی و غیرتجاری رایگان است؛ برای استفادهٔ تجاری با سپهر رادمرد تماس بگیرید. Free for personal and non-commercial use; commercial use needs a license." width="100%"></a>

**استفادهٔ شخصی و غیرتجاری رایگان است.** این فهرست و همهٔ سرورهایش مجوز [PolyForm Noncommercial 1.0.0](LICENSE) دارند. استفاده در شرکت، محصول پولی یا پروژهٔ مشتری به مجوز تجاری نیاز دارد؛ از راه [لینکدین](https://www.linkedin.com/in/sepehr-radmard) یا [گیت&zwnj;هاب](https://github.com/sepehr071) با سپهر رادمرد تماس بگیرید. نسخه&zwnj;هایی که پیش از ۲۶ آبان ۱۴۰۵ منتشر شده&zwnj;اند با مجوز MIT می&zwnj;مانند.

Free for personal and non-commercial use: this catalog and every server in it are under the [PolyForm Noncommercial License 1.0.0](LICENSE). Using them in a company, a paid product or a client project needs a commercial license: contact Sepehr Radmard on [LinkedIn](https://www.linkedin.com/in/sepehr-radmard) or [GitHub](https://github.com/sepehr071). Versions released before 2026-11-17 stay MIT.

Site names, logos and trademarks belong to their owners and are shown only to identify each site.
