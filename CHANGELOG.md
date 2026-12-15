# Changelog

## v2.7 (2026-12-15)

### Added

- 50 Persian website servers with 258 read-only tools across 19 categories. The catalog now covers 147 servers and 1,426 tools. All 50 work without a site login. The catalog pins Karnaval v0.1.1 for its updated guide, attraction and itinerary pages and v0.1.0 for the other 49 servers.
- Five new Claude Code bundles bring the total to 29. Use `iran-research` for Elmnet, Ensani and Noormags, `iran-sports` for football coverage, `iran-entertainment` for gaming news, `iran-video` for streaming catalogs and `iran-calendar` for dates and conversions.
- The [50 new servers](https://github.com/sepehr071/iran-mcp/pull/27) appear in [llms.txt](llms.txt) and both READMEs. The English and Persian tables include per-server tool counts.

### Changed

- Refreshed all 147 Agent Skills with English and Persian descriptions, suggested read-only tools, exact connection instructions and guidance for handling website data. The plugin version now changes when the skill changes, even when the pinned server package stays the same.
- Corrected 18 tool flags for Bale, Divar and PayPing. The catalog now distinguishes 142 read-only servers from the 144 that work without required credentials.
- Updated the GitHub description, marketplace, install and update guides, and English and Persian release banners.


## v2.6 (2026-12-11)

Ganjoor adds 18 Persian poetry tools. The catalog also updates 38 audited server source pins with changes from 45 merged public PRs.

### Added

- **[ganjoor-mcp](https://github.com/sepehr071/ganjoor-mcp)**, 18 tools: Ganjoor classical Persian poetry: poem search by words or meaning, quoted-line lookup, poems with couplet meanings, poets, books, meters, recitations, Hafez faal. New `literature` category.

### Fixed in the source snapshot

- **Digikala** restores category and seller listings, Incredible Offers, and Fresh product detail with matching shop and product IDs. Current category lookup returns main categories, matches, and featured children when the legacy tree fails. Results from that fallback carry `complete: false`. [Categories and sellers](https://github.com/sepehr071/digikala-mcp/pull/12) · [Offers](https://github.com/sepehr071/digikala-mcp/pull/13) · [Fresh](https://github.com/sepehr071/digikala-mcp/pull/14) · [Category lookup](https://github.com/sepehr071/digikala-mcp/pull/15)
- **Snapp, Okala, and Shopino** restore public Food menus, storefront offers and deal details, and curated listings and courier cities, respectively. Snapp Market treats HTTP 204 as an empty search. [Snapp](https://github.com/sepehr071/snapp-mcp/pull/13) · [Okala](https://github.com/sepehr071/okala-mcp/pull/11) · [Shopino](https://github.com/sepehr071/shopino-mcp/pull/11)
- **30book and Fidibo** recover rendered book details and sort each Fidibo result page by payable price. [30book](https://github.com/sepehr071/30book-mcp/pull/1) · [Fidibo](https://github.com/sepehr071/fidibo-mcp/pull/1)
- **Darukade, Emalls, and Masterkala** handle canonical product redirects, current category and seller link casing, and single-image product records. [Darukade](https://github.com/sepehr071/darukade-mcp/pull/6) · [Emalls](https://github.com/sepehr071/emalls-ir-mcp/pull/7) · [Masterkala](https://github.com/sepehr071/masterkala-mcp/pull/11)
- **Divar** restores displayed deposits and rent from rental listings and handles the current post-category field. [Divar](https://github.com/sepehr071/divar-mcp/pull/1)
- **Doctoreto** restores center search and public magazine search, summaries, and article text. [Centers](https://github.com/sepehr071/doctoreto-mcp/pull/11) · [Magazine](https://github.com/sepehr071/doctoreto-mcp/pull/12)
- **Flytoday, Jabama, and mrBilit** restore hotel-place search, retain train stops when optional wagon details fail, recover FAQ search, and match the quoted mrBilit fare when the provider changes fare order. [Flytoday hotels](https://github.com/sepehr071/flytoday-mcp/pull/11) · [Flytoday train stops](https://github.com/sepehr071/flytoday-mcp/pull/12) · [Jabama](https://github.com/sepehr071/jabama-mcp/pull/11) · [mrBilit](https://github.com/sepehr071/mrbilit-mcp/pull/11)
- **Neshan and Khanoumi** expose current provider state, including inactive traffic plans and explicitly disabled similar-product recommendations. [Neshan](https://github.com/sepehr071/neshan-mcp/pull/6) · [Khanoumi](https://github.com/sepehr071/khanoumi-mcp/pull/12)
- **Amar, CBI, IME, and Iran Tax** handle current labour, household, CPI, auction, repo, and tax reports. IME explains an empty live board and points to daily history. [Amar labour](https://github.com/sepehr071/amar-mcp/pull/7) · [Amar household and CPI](https://github.com/sepehr071/amar-mcp/pull/8) · [CBI](https://github.com/sepehr071/cbi-mcp/pull/1) · [IME](https://github.com/sepehr071/ime-mcp/pull/1) · [Iran Tax](https://github.com/sepehr071/iran-tax-mcp/pull/1)
- **Iran Crypto** uses Tetherland's current market-data host and Bit24's positive USDT quotes. **TGJU** searches public market directories during search-index errors and keeps symbol lookup available during quote-feed errors. [Iran Crypto](https://github.com/sepehr071/iran-crypto-mcp/pull/14) · [TGJU directory](https://github.com/sepehr071/tgju-mcp/pull/10) · [TGJU quote fallback](https://github.com/sepehr071/tgju-mcp/pull/11)
- **Iran Insurance** restores BimeBazar public place lookups and travel quotes on the current wizard host. [Iran Insurance](https://github.com/sepehr071/iran-insurance-mcp/pull/6)
- **Iran Apps and Iran Downloads** handle current Cafe Bazaar app lists and cursor pagination, and use the current P30Download search form and result cards. P30Download item details and the latest feed passed live. [Iran Apps](https://github.com/sepehr071/iran-apps-mcp/pull/10) · [Iran Downloads](https://github.com/sepehr071/iran-downloads-mcp/pull/10)
- **Gamefa, Iran News, Varzesh3, and Time.ir** restore related articles, migrate Varzesh3 RSS and search to its current domain, and recover calendar and occasions reads. [Gamefa](https://github.com/sepehr071/gamefa-mcp/pull/1) · [Iran News](https://github.com/sepehr071/iran-news-mcp/pull/2) · [Varzesh3](https://github.com/sepehr071/varzesh3-mcp/pull/2) · [Time.ir](https://github.com/sepehr071/time-ir-mcp/pull/1)

### Verification

- Updated live checks for Banimode inventory, Digistyle variant pricing, IFB holidays, Safar724 seat details, IRSC event responses, Iranketab award filters, Maktabkhooneh course publishers, Quera registration status, and Torob seller catalogs and pagination.
  [Banimode](https://github.com/sepehr071/banimode-mcp/pull/10) · [Digistyle](https://github.com/sepehr071/digistyle-mcp/pull/6) · [IFB](https://github.com/sepehr071/ifb-mcp/pull/1) · [Safar724](https://github.com/sepehr071/iran-bus-mcp/pull/6) · [IRSC](https://github.com/sepehr071/iran-quake-mcp/pull/10) · [Iranketab](https://github.com/sepehr071/iranketab-mcp/pull/1) · [Maktabkhooneh](https://github.com/sepehr071/maktabkhooneh-mcp/pull/10) · [Quera](https://github.com/sepehr071/quera-mcp/pull/6) · [Torob](https://github.com/sepehr071/torob-mcp/pull/1)

### Live limits

- The full legacy Digikala category tree remains unavailable. Current Fresh shop search was verified in a browser guest session. Standalone requests to that search route returned HTTP 500.
- P30Download and Soft98 can still reject MCP search requests. The IFB market-watch check awaits a trading session.

The tag pins these source commits. Marketplace plugins and `.mcp.json` resolve individual published PyPI package versions. To run the tagged source, see [Run the v2.6 source snapshot](README.md#run-the-v26-source-snapshot).

## v2.5 (2026-11-18)

19 new servers: video, radio and TV, cinema and event tickets, trains and buses, roads and weather, real estate, used cars,
fashion, tech news, dictionaries, Persian Wikipedia, blogs and a parenting forum.
Every existing server keeps its tool names.

### Added

- **[aparat-mcp](https://github.com/sepehr071/aparat-mcp)**, 8 tools: Aparat video platform: search, videos, comments, related videos, channels, categories, trending.
- **[namasha-mcp](https://github.com/sepehr071/namasha-mcp)**, 9 tools: Namasha video platform: search, videos, comments, channels, featured videos, categories.
- **[telewebion-mcp](https://github.com/sepehr071/telewebion-mcp)**, 7 tools: Telewebion IRIB TV: channels, schedules, what is on now, programs, episodes, live sports.
- **[iranseda-mcp](https://github.com/sepehr071/iranseda-mcp)**, 9 tools: Iranseda IRIB radio: channels, live streams, schedules, programs, audiobooks, music, Quran.
- **[cinematicket-mcp](https://github.com/sepehr071/cinematicket-mcp)**, 10 tools: Cinematicket: cinemas, films now showing, showtimes and ticket prices, upcoming films, theatre, box office.
- **[tiwall-mcp](https://github.com/sepehr071/tiwall-mcp)**, 9 tools: Tiwall event tickets: theatre, concerts, venues, sessions and prices, reviews.
- **[snapptrip-mcp](https://github.com/sepehr071/snapptrip-mcp)**, 10 tools: SnappTrip hotels (rooms, price calendar, reviews) and domestic flights.
- **[raja-mcp](https://github.com/sepehr071/raja-mcp)**, 5 tools: Raja trains: stations, search with prices and free seats, stops, announcements, news.
- **[iran-bus-mcp](https://github.com/sepehr071/iran-bus-mcp)**, 5 tools: Bus tickets on Safar724: trips, Toman prices, free seats, the cheapest ticket, terminals.
- **[iran-roads-mcp](https://github.com/sepehr071/iran-roads-mcp)**, 8 tools: Road status from 141.ir: bulletins, closures, restrictions, road works, road weather, main routes.
- **[iran-weather-mcp](https://github.com/sepehr071/iran-weather-mcp)**, 9 tools: Iran Meteorological Organization: city forecasts, observations, warnings, road and airport weather.
- **[kilid-mcp](https://github.com/sepehr071/kilid-mcp)**, 8 tools: Kilid real estate: listings, districts, price per square metre, neighbourhood prices, agencies.
- **[khodro45-mcp](https://github.com/sepehr071/khodro45-mcp)**, 10 tools: Khodro45 used cars: listings, inspection reports, price estimate, deals, new-car prices.
- **[digistyle-mcp](https://github.com/sepehr071/digistyle-mcp)**, 6 tools: Digistyle fashion store: search, filters, product details, brands, deals.
- **[digiato-mcp](https://github.com/sepehr071/digiato-mcp)**, 8 tools: Digiato tech news: latest, categories, tags, search, reviews, full articles.
- **[iran-dictionary-mcp](https://github.com/sepehr071/iran-dictionary-mcp)**, 7 tools: Abadis and Vajehyab Persian dictionaries: meanings, synonyms, translation, suggestions, names.
- **[persian-wikipedia-mcp](https://github.com/sepehr071/persian-wikipedia-mcp)**, 9 tools: Persian Wikipedia: search, summaries, article text and sections, infoboxes, languages, trending, nearby places.
- **[virgool-mcp](https://github.com/sepehr071/virgool-mcp)**, 11 tools: Virgool Persian blogs: search, posts, comments, authors, feed, topics, tags, publications.
- **[ninisite-mcp](https://github.com/sepehr071/ninisite-mcp)**, 8 tools: Ninisite parenting forum: forums, hot topics, threads, articles, pregnancy week by week.

### Changed

- Every server is updated to its latest release.
- New categories: media, events, weather, reference, community. New bundles: `iran-media`, `iran-events`,
  `iran-reference`, `iran-community`, and `iran-news-bundle` (iran-news-mcp and digiato-mcp).
- The README has a section on [mcpfarsi.ir](https://mcpfarsi.ir/), the Persian MCP marketplace.

## v2.4 (2026-11-07)

6 new servers: insurance, company records, broker market data, film and series, Snapp! Shop and three job sites in one.
Every existing server keeps its tool names.

### Added

- **[snappshop-mcp](https://github.com/sepehr071/snappshop-mcp)**, 13 tools: Snapp! Shop marketplace: search, categories, every seller's offer in Toman, reviews, flash sales. Iranian connections only.
- **[iran-jobs-mcp](https://github.com/sepehr071/iran-jobs-mcp)**, 37 tools: IranTalent, Jobinja and Jobvision side by side: job ads, companies, reviews, interview reports, pay.
- **[iran-brokers-mcp](https://github.com/sepehr071/iran-brokers-mcp)**, 22 tools: Mofid and Agah broker data: stocks, ETFs and funds, options, bonds and sukuk, gold and coin, screeners, Codal news. Rial.
- **[iran-insurance-mcp](https://github.com/sepehr071/iran-insurance-mcp)**, 18 tools: BimeBazar and Azki: insurers and ratings, travel, third-party, car body, motorcycle, fire and health quotes.
- **[rasmio-mcp](https://github.com/sepehr071/rasmio-mcp)**, 8 tools: Rasmio company registry: companies, board members, gazette ads, products, brands, trademarks and patents. Rial.
- **[iran-vod-mcp](https://github.com/sepehr071/iran-vod-mcp)**, 13 tools: Filimo and Namava films and series: search, where to watch, title details, episodes, new releases, collections, plans.

### Changed

- Every server is updated to its latest release.
- Each skill ends with a Maintainer section crediting its maintainer, with the author banner.
- The plugin `iran-jobs` is now the iran-jobs-mcp server. The jobs bundle is renamed `iran-jobs-bundle`.

## v2.3 (2026-11-01)

31 new servers: cars, maps, jobs and freelance work, markets and economic data, sports, games, the calendar and more.
Every existing server keeps its tool names and parameters.

### Added

- **[emalls-ir-mcp](https://github.com/sepehr071/emalls-ir-mcp)**, 10 tools: Emalls price comparison: products, every shop's offer, price history and shops.
- **[mobile-ir-mcp](https://github.com/sepehr071/mobile-ir-mcp)**, 17 tools: Mobile.ir: phone specs, shop prices, price history, used phones and SIM numbers.
- **[zoomit-mcp](https://github.com/sepehr071/zoomit-mcp)**, 12 tools: Zoomit products (Zoobin): phone, laptop and GPU specs, shop prices, price history, comparisons.
- **[sheypoor-mcp](https://github.com/sepehr071/sheypoor-mcp)**, 11 tools: Sheypoor classifieds: ads in any city, ad details, price summaries for cars and homes.
- **[bama-ir-mcp](https://github.com/sepehr071/bama-ir-mcp)**, 12 tools: Bama: car ads, market prices, new-car price lists, dealers and specs.
- **[karnameh-mcp](https://github.com/sepehr071/karnameh-mcp)**, 15 tools: Karnameh: used-car ads, specs and comparisons, new-car market prices and history.
- **[hamrah-mechanic-mcp](https://github.com/sepehr071/hamrah-mechanic-mcp)**, 12 tools: Hamrah Mechanic: daily car prices, price estimates, used cars for sale, inspection fees.
- **[alibaba-ir-mcp](https://github.com/sepehr071/alibaba-ir-mcp)**, 14 tools: Alibaba: domestic and international flights, trains, buses, hotels, villas and tours.
- **[eghamat24-mcp](https://github.com/sepehr071/eghamat24-mcp)**, 14 tools: Eghamat24: hotels, room prices for given dates, price calendar, deals and reviews.
- **[neshan-mcp](https://github.com/sepehr071/neshan-mcp)**, 11 tools: Neshan map: place search, reviews, nearby places, reverse geocoding, air quality, car, bike, walking and transit directions, traffic-zone checks.
- **[balad-mcp](https://github.com/sepehr071/balad-mcp)**, 9 tools: Balad map: places and addresses, nearby and nearest by driving time, places along a route, driving directions with live Tehran traffic.
- **[darukade-mcp](https://github.com/sepehr071/darukade-mcp)**, 12 tools: Darukade online pharmacy: products, prices, ingredients, usage and reviews.
- **[iranketab-mcp](https://github.com/sepehr071/iranketab-mcp)**, 13 tools: Iranketab printed books: translations and editions compared, ratings, reviews, prices.
- **[faradars-mcp](https://github.com/sepehr071/faradars-mcp)**, 16 tools: Faradars Persian online courses: prices, syllabus, instructors, learning paths.
- **[jobinja-mcp](https://github.com/sepehr071/jobinja-mcp)**, 10 tools: Jobinja: job ads, companies, salary stats, skills in demand. Iranian connections only.
- **[jobvision-mcp](https://github.com/sepehr071/jobvision-mcp)**, 14 tools: Jobvision: job ads, advertised pay, companies, interview reports, job market.
- **[irantalent-mcp](https://github.com/sepehr071/irantalent-mcp)**, 11 tools: IranTalent: job ads, companies, employee reviews, salary reports.
- **[quera-mcp](https://github.com/sepehr071/quera-mcp)**, 14 tools: Quera: tech jobs, companies, salaries, contests, problems, courses and bootcamps.
- **[ponisha-mcp](https://github.com/sepehr071/ponisha-mcp)**, 14 tools: Ponisha: freelance projects and bids, freelancers, services, skill demand.
- **[karlancer-mcp](https://github.com/sepehr071/karlancer-mcp)**, 14 tools: Karlancer: freelance projects, freelancers, services, market rates.
- **[iran-cloud-status-mcp](https://github.com/sepehr071/iran-cloud-status-mcp)**, 10 tools: Live status, incidents, maintenance and public prices of ArvanCloud, Hamravesh, Chabokan and Liara.
- **[codal-mcp](https://github.com/sepehr071/codal-mcp)**, 5 tools: Codal filings of listed companies: financial statements, EPS and monthly activity reports as tables, meeting decisions. Amounts as published, usually million Rial.
- **[ifb-mcp](https://github.com/sepehr071/ifb-mcp)**, 16 tools: Iran Fara Bourse: bond and sukuk yields, treasury bills, yield curve, IPOs, announcements. Rial; Iranian connections only.
- **[fipiran-mcp](https://github.com/sepehr071/fipiran-mcp)**, 11 tools: Fipiran: mutual funds and ETFs, NAV, returns, size, managers. Iranian connections only.
- **[ime-mcp](https://github.com/sepehr071/ime-mcp)**, 14 tools: Iran Mercantile Exchange: physical market trades, supply offers, price history, market totals, options, certificates. Rial; Iranian connections only.
- **[cbi-mcp](https://github.com/sepehr071/cbi-mcp)**, 11 tools: Central Bank of Iran: official exchange rates and history, inflation, policy rates, liquidity, news. Rial.
- **[amar-mcp](https://github.com/sepehr071/amar-mcp)**, 12 tools: Statistical Centre of Iran: CPI inflation, unemployment, population, GDP, release tables. Iranian connections only.
- **[varzesh3-mcp](https://github.com/sepehr071/varzesh3-mcp)**, 18 tools: Varzesh3: live scores, league tables, fixtures, teams, players, transfers, TV schedule, news.
- **[gamefa-mcp](https://github.com/sepehr071/gamefa-mcp)**, 13 tools: Gamefa: game and film news, reviews with scores, game and film profiles, upcoming releases.
- **[time-ir-mcp](https://github.com/sepehr071/time-ir-mcp)**, 13 tools: Time.ir: Jalali, Gregorian and Hijri dates, holidays, events, prayer times, qibla.
- **[rrk-mcp](https://github.com/sepehr071/rrk-mcp)**, 5 tools: Official Gazette of Iran (rrk.ir): laws, regulations and rulings, latest and full text.
- New skill categories `cars`, `maps`, `jobs`, `freelance`, `economy`, `sports`, `entertainment`, `calendar` and
  `cloud`. `tsetmc-mcp` and the four new market servers share `stocks`. The banner's travel tile now also counts maps,
  and its last tile is now "Jobs, news & data".
- New bundles `iran-cars`, `iran-maps`, `iran-jobs`, `iran-freelance`, `iran-economy`, `iran-stocks`,
  `iran-classifieds`, `iran-learning` and `iran-law`.

## v2.0 (2026-10-20)

12 new servers: shops, food, prices, news, earthquakes, laws, tax, courses, apps and software downloads. Every
existing server keeps its tool names and parameters.

### Added

- **[basalam-mcp](https://github.com/sepehr071/basalam-mcp)**, 7 tools: products from Basalam's small shops with price,
  shipping and discount filters, the cheapest offers, shops and reviews.
- **[tapsifood-mcp](https://github.com/sepehr071/tapsifood-mcp)**, 11 tools: Tapsi Food dishes and restaurants near an
  address, menus, flash deals and reviews.
- **[tgju-mcp](https://github.com/sepehr071/tgju-mcp)**, 6 tools: live gold, coin, currency and crypto prices from TGJU,
  market tables and daily history.
- **[iran-news-mcp](https://github.com/sepehr071/iran-news-mcp)**, 6 tools, 10 sources: headlines from Mehr,
  Khabaronline, Hamshahri, Tabnak, Entekhab, Asriran, Zoomit, Digiato, Varzesh3 and Khabarvarzeshi, keyword search,
  full article text and `nw_tech_news`, the newest technology news read several Digiato pages deep.
- **[iran-quake-mcp](https://github.com/sepehr071/iran-quake-mcp)**, 5 tools: earthquakes in Iran from USGS, EMSC and
  IRSC: latest, strongest, history, event detail and statistics.
- **[qavanin-mcp](https://github.com/sepehr071/qavanin-mcp)**, 7 tools: the qavanin.ir national laws database (about
  168,000 documents): search, full text, single articles, amendments and related documents.
- **[iran-tax-mcp](https://github.com/sepehr071/iran-tax-mcp)**, 6 tools: the tax administration's public services:
  e-invoice goods/service IDs with VAT rates, activity codes, property transaction values, tax laws, circulars and
  rulings, and the official FAQ.
- **[maktabkhooneh-mcp](https://github.com/sepehr071/maktabkhooneh-mcp)**, 12 tools: Maktabkhooneh's Persian online
  courses, free courses, the cheapest courses for a topic, discounts, curricula, teachers and reviews. Its tools use the `mkh_`
  prefix because `mk_` belongs to `masterkala-mcp`.
- **[banimode-mcp](https://github.com/sepehr071/banimode-mcp)**, 7 tools: Banimode fashion: clothes, shoes and bags,
  categories and brands, flash deals, and sizes in stock.
- **[baneh-mcp](https://github.com/sepehr071/baneh-mcp)**, 7 tools: Baneh home appliances, TVs and tools: search,
  the cheapest in-stock offers, categories, brands and product details.
- **[iran-apps-mcp](https://github.com/sepehr071/iran-apps-mcp)**, 6 tools: Android apps on Cafe Bazaar and Myket:
  search, compare version and rating across the
  two stores, top and new charts, and similar apps.
- **[iran-downloads-mcp](https://github.com/sepehr071/iran-downloads-mcp)**, 4 tools: metadata-only search of Soft98,
  P30Download, Downloadly and VGDL. It returns the item page, never a download link.
- New skill categories `prices`, `news`, `quakes`, `law`, `tax`, `learning` and `software`; the banner's books tile
  now also counts them.
- New bundles `iran-fashion` (Shopino, Banimode) and `iran-software` (Iran Apps, Iran Downloads).

## v1.7

### Added

- **[exiryab-mcp](https://github.com/sshnevis/exiryab-mcp)**, ExirYab's official server, 3 tools: find a doctor by
  name, city and specialty, with clinics, phones, weekly hours and map links. Contributed by @sshnevis (#3).
- **[pasavard-mcp](https://github.com/ashkancapella/pasavard-mcp)**, Pasavard's official hosted server, 4 tools:
  Digikala and Snappshop prices tracked hourly, best picks per budget against each product's 30-day low. No sign-in.
  Its store links are affiliate links, and every result says so (#5).
- **[torob-mcp](https://github.com/sepehr071/torob-mcp)**, 26 tools: every Iranian shop's price for a product on
  Torob, price history, deal checks, installments and the cheapest shop for a whole basket.

### Changed

- The 18 unofficial shop servers present themselves as Chrome (TLS, HTTP/2 and headers), pace their calls, honour
  `Retry-After`, take a comma-separated proxy list and can clear a challenge page with an optional headless browser
  (`<package>[browser]`). On Torob the old client was blocked after 4-6 calls; the new one made 100 without a block.

### Fixed

- Bundle descriptions read as plain phrases: `iran-shopping` said "Everything for to buy electronics...".

## v1.5

The 19 package servers get leaner, safer and steadier, and Divar joins the catalog. Every server keeps its tool names
and parameters, and each one ships the changes as its next minor release.

### Added

- **[divar-mcp](https://github.com/sepehr071/divar-mcp)**, 31 tools for [Divar](https://divar.ir), Iran's largest
  classifieds site. It searches ads in any city (homes, cars, phones and more) with every filter of the category, and
  finds the cheapest and best-value ads. It compares ads, checks whether a price is fair against similar ads, shows
  market statistics by district and by day, and watches a search for new ads. It is read-only and needs no account.
- New banner: category tiles built from `servers.json`, so a new server no longer needs a logo in the banner.

### Fewer tokens

- About **62% fewer tokens per tool call** on average (median 57%, range 21% to 90%) across 181 live and fixture calls.
- The tool list (`list_tools`), paid once at the start of every session, is about **19% smaller** (11% to 30% by
  server).
- Each tool result is sent once, as compact JSON. It used to be sent twice: as indented JSON text and again as
  `structuredContent`. This alone saves roughly half of every response.
- Null, empty and duplicate fields are dropped, and so is `price` when it equals `final_price`. Zero or false defaults
  such as `discount_pct`, `free` and `available` are omitted too.
- Lower default result counts in many tools (for example `fd_search` 20 to 10, `food_menu` 100 to 30). The maximums
  are unchanged, so a higher `limit` returns the old amount.
- Long site text (reviews, descriptions, bios) is clipped at about 400 characters with a visible marker.
  `full_text=true` returns all of it.
- Shorter tool and parameter descriptions. Constraints, enums, one example and next-tool hints are kept.

| Server | `list_tools` tokens | Tool-call tokens |
|---|---|---|
| 30book-mcp | 4342 to 3195 (-26%) | -62% |
| asalbanoo-mcp | 4926 to 3931 (-20%) | -56% |
| bale-mcp | 3268 to 2537 (-22%) | -68% (mock) |
| digikala-mcp | 10256 to 8275 (-19%) | -61% |
| doctoreto-mcp | 7168 to 5926 (-17%) | -56% |
| fidibo-mcp | 4628 to 3566 (-23%) | -63% |
| flytoday-mcp | 10664 to 9039 (-15%) | -55% |
| jabama-mcp | 9743 to 8676 (-11%) | -58% |
| khanoumi-mcp | 5375 to 4261 (-21%) | -55% |
| masterkala-mcp | 4715 to 3618 (-23%) | -56% |
| mrbilit-mcp | 11792 to 10388 (-12%) | -56% |
| okala-mcp | 5970 to 4962 (-17%) | -64% |
| otaghak-mcp | 7484 to 6201 (-17%) | -61% |
| payping-mcp | 5773 to 4500 (-22%) | -70% (mock) |
| paziresh24-mcp | 5189 to 3982 (-23%) | -59% |
| shopino-mcp | 6567 to 5052 (-23%) | -57% (fixtures) |
| snapp-mcp | 7363 to 5523 (-25%) | -66% |
| taaghche-mcp | 5108 to 3593 (-30%) | -65% |
| technolife-mcp | 7389 to 5933 (-20%) | -57% |
| **All** | **127.7k to 103.2k (-19%)** | **832k to 320k (-62%)** |

Tokens were counted with `tiktoken` cl100k, an approximation of Claude's tokenizer, so read the ratios rather than the
absolute numbers. A typical flow (30book search, book, reviews, similar books) went from 20,074 to 7,194 tokens.

### Same answers

- Ranking and cheapest-price results match the previous release. In 106 of 111 ranking checks the top result was the
  same; the other 5 are site noise that the old code also shows against itself.
- Across 331 accuracy checks, every confirmed regression was fixed before release. Results that differ only because of
  a new default can be restored with a parameter.
- All `image` and `url` fields are kept.

### Security

- **30book:** search text and tag keys are escaped per path segment, so input such as `../login` can no longer reach
  other site paths. Response bodies are capped at 3 MB.
- **bale:** `bot_send_file` only sends files from allowed directories, set by `BALE_MCP_SEND_DIRS` (default: the
  download directory and the current directory). Downloads are capped at 20 MB. Tools that write files, mark messages
  read or wait for replies are no longer annotated read-only.
- **okala:** `ok_login` sends at most 3 SMS per hour across all numbers, and a race that let parallel calls pass the
  cap is fixed.
- Every server that returns site text tells the agent that reviews, descriptions and similar text are untrusted data,
  and clips long untrusted text.
- `pip-audit` found no known vulnerabilities where it was run. `mcp` is 2.3.0 and `httpx` 0.28.1 in every lock file.

### Performance and reliability

- Caches for repeat calls: cached calls are 6x to 11x faster in `30book`, and `tg_book` in `taaghche` went from 282 ms
  to 3 ms. First calls take about as long as before, because the site's own response time dominates.
- Independent requests run in parallel (for example `ok_deals`, `dt_free_slots`, `fd_author`, `mb_help`).
- Retries for transient failures on idempotent requests.
- Fixed: a `None` price crash and review paging in `masterkala`, a malformed `content-length` crash in `paziresh24`, a
  shared cache body in `snapp`, and a local fallback when sync fails in `bale`.

### Changes for callers

- No `structuredContent` and no `outputSchema`. Read `content[0].text`, which is compact JSON.
- Keys that used to be always present can be missing: nulls, `price` when it equals `final_price`, and zero or false
  defaults.
- Lower default result counts and clipped long text. In `30book`, `sb_book` returns `review_text` and `stats` only with
  `include_blurb=true`.
- `ok_store` lists only open slots unless `all_slots=true`, and `ok_stores` rows no longer carry `slot_from` and
  `slot_to`.
- `bot_send_file` refuses files outside the allowed directories.
- No tool was removed or renamed.

### Known limits

- Live checks were light or mocked where a site blocks or needs a token: Shopino, Bale and PayPing were checked with
  fixtures and mocks, and Flytoday and MrBilit with few live calls.
- Some failures seen on live sites also happen on the previous release: `fidibo` price-sort order, the `digikala` Fresh
  product redirect, two `flytoday` hotel tests, `mrbilit` train tests, the `okala` store-products sort and the
  `paziresh24` first-available check.
