---
title: "piri: Infrapedia Is Back, Built the Other Way Round"
author: Mehmet Akcin
language: en
published: 2026-12-12
updated: 2026-12-13
canonical: https://mehmet.akcin.net/blog/piri-internet-infrastructure-map/
---

# piri: Infrapedia Is Back, Built the Other Way Round

Years ago I started Infrapedia to map the internet’s physical layer. piri brings the idea back with no database and no account needed, built entirely from open data that refreshes itself every week.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## The short version

- **What it is.** piri is a free, open map of the internet’s physical layer: 715 subsea cables, 1,930 landing stations, 144 terrestrial fibre networks across Africa, 5,305 data centers and 1,167 internet exchanges, all on one map you can search.

- **Why it exists.** Years ago I started Infrapedia to map the world’s internet infrastructure. piri brings that idea back with a very different approach.

- **What’s different.** No database, no account needed, no editors to keep happy. piri builds itself from open sources the industry already maintains, then publishes the result as plain files.

- **How it stays current.** Infrastructure data refreshes every week and the map picks up new earthquakes and storms twice a day, all checked before they go live. The whole site is a handful of static files you can copy, fork or host yourself.

- **Post-quantum ready.** Every connection your browser makes to load the map uses post-quantum key exchange.

[Open piri](https://piri.akcin.net) Free · no sign-up · [source on GitHub](https://github.com/mhmtkcn/piri)

Ask most people where the internet is and they’ll point up, at “the cloud”. It’s really down: in cables lying on the ocean floor, in buildings full of servers next to motorway junctions, and in rooms where hundreds of networks plug into the same switch so they can swap traffic. Where those things sit decides how fast a page loads, what bandwidth costs and what breaks when a ship drags its anchor.

I’ve spent most of my career in those buildings and on those cables, and I’ve always wanted one map that shows all of it together.

## Where Infrapedia comes in

That wish is why I started Infrapedia. The goal was an atlas of the world’s networks and data centers, the kind of reference the industry kept asking for. I talked about it at IX Fórum in São Paulo in 2019 and again in 2022, and the reaction told me the need was real.

Building it taught me something else too. An infrastructure atlas that you curate yourself is a heavy thing to carry. Someone has to collect the data, check it, store it, keep logins and permissions working, and chase every operator whose network changed last month. The map is the easy part. The upkeep is the work.

## A much different approach

piri is my return to the same idea, built the other way round. Instead of collecting and curating data myself, piri leans on sources the industry already keeps up to date:

- **PeeringDB** for data centers and internet exchanges. Networks maintain their own records there because their peering depends on it, so the data stays fresher than any outside team could keep it.

- **TeleGeography’s Submarine Cable Map** for subsea cables and the stations where they land.

- **AfTerFibre** for terrestrial fibre across Africa. Steve Song has kept this community map going since 2011, and it’s shared under an open licence.

A short Python script downloads all three, cleans them up and writes a handful of map files. A scheduled job on GitHub runs it every week. The site itself is a single page with no server code behind it. There’s nothing to log in to and no database to fall over, and if I disappeared tomorrow anyone could fork the repository and carry on.

That’s the trade I wanted: less control over the data, much less upkeep, and a map that stays current without me.

## What you can do with it

- **Search anything.** Type a cable, an exchange, a data center, an operator or a city and the map flies there.

- **Follow a cable.** Click one to light up its whole route and see its length, the year it entered service and, where it’s been disclosed, who owns it. Forty cables have owners so far.

- **Trace fibre over land.** Across Africa, click a fibre route to see who operates it and when it went live. Routes that are planned or still being built are dashed.

- **See what lands where.** Click a landing station and every cable that comes ashore there lights up.

- **Open up an exchange.** Click an internet exchange to see how many networks are on it, with lines drawn to every data center it reaches. DE-CIX Frankfurt, for example, shows 1,020 networks across 26 buildings.

- **Size at a glance.** Data centers and exchanges are drawn bigger the more networks they hold, so the places that really matter stand out.

- **Turn the world.** piri opens as a globe. Switch to a flat map, a tilted perspective, NASA’s Blue Marble imagery or terrain, each with a day or night base map. In 23 cities you can zoom right in and see the buildings in 3D.

- **See what nature is doing.** Switch on the Earth & space layers to show recent earthquakes, storms, wildfires, floods and volcanoes next to the cables and buildings they could hit. They’re off by default, so the map stays fast.

- **Look up.** Switch on satellites to see where the active catalogue is right now, then narrow it down to Starlink, OneWeb, Amazon Kuiper or Iridium, or filter by operator, hardware type and launch year.

- **Look up a network.** Type an AS number such as AS13335, or a name like Cloudflare, to see where that network shows up: the data centers and exchanges it reports, lit up on the map. Open an exchange to see who’s connected there, or choose a country for a quick profile.

## Post-quantum by default

Like everything else I’m putting out, piri is post-quantum ready. The site is served over TLS 1.3 with X25519 + ML-KEM-768, the hybrid key exchange that protects traffic recorded today from being decrypted by a quantum computer later. The map library is served from piri itself rather than a CDN, and the base map comes from OpenFreeMap, which uses the same key exchange. A strict security policy stops the page from connecting anywhere else, so a new dependency can’t quietly add a connection that isn’t post-quantum. You can check it yourself with [PQ Ready](https://pq.akcin.net/?d=piri.akcin.net). The Blue Marble imagery, the terrain and the earthquake and storm data are copied to piri ahead of time too, so turning them on adds no new connections.

What isn’t post-quantum yet is the certificate signature. That has to wait until public certificate authorities issue post-quantum certificates.

## Why “piri”

The name comes from Piri Reis, the Ottoman admiral and mapmaker. His world map of 1513 pulled together charts from many sources, some of them already old, into one picture of the coasts sailors relied on. piri does something similar for the coasts of the internet.

## What it doesn’t do yet

- **Terrestrial fibre outside Africa.** The cables under the sea are well mapped. The ones under the roads mostly aren’t, at least not in open data. Africa is the exception, thanks to AfTerFibre. I’ll add other regions as open datasets turn up, and land fibre will always be patchier than the subsea layer.

- **Exact exchange locations.** PeeringDB lists the buildings an exchange reaches, not one point on a map. piri places each exchange at its most central building. For exchanges that list no building at all, it uses the busiest data center in their city and labels the location as approximate.

- **Commercial use of the cable data.** TeleGeography shares its cable map under a non-commercial licence, so piri’s cable layer carries the same terms.

## What’s changed

- **1.1.5, December 21, 2026.** piri keeps working when something it depends on fails. If the base map can't load, cables, sites and search appear on a plain background with a note. Without WebGL, the menu says why the map can't start. Link values that can't be used are dropped from the address.

- **1.1.4, December 20, 2026.** piri now opens in the Day theme and the flat map, sized so the whole world fits in the window. A theme or view you picked before still wins.

- **1.1.3, December 20, 2026.** piri has a new logo, a "p" whose ring is a cable core. Selected buttons (Day and Night, the map views and the list tabs) now share one look. On phones the minimize button points down, and checkboxes and the text cursor use piri's teal.

- **1.1.2, December 19, 2026.** Nobody can lock you out of your account any more. Eight wrong passwords for a username, sent from anywhere, used to block it for 15 minutes. A browser you have signed in from before now has its own limit. When many sign-ins arrive at once, the extra ones get a quick "busy, try again" answer.

- **1.1.1, December 19, 2026.** A network's profile stays in view when you open it, even with the list of what is on the map open. Choosing Flat right after the page loads is no longer undone by the opening globe.

- **1.1.0, December 19, 2026.** Opening a network or country now replaces the site you had picked before, and Clear leaves a clean link. The map opens as a globe straight away and stays one when you switch between Day and Night. A network's panel now says how many of its reported sites are on the map, for example 274 of 287. Population shading fades as you zoom into a city, the scale bar is no longer cut off, and South American Crossing lists Cirion Technologies as its owner.

- **1.0.16, December 19, 2026.** The Back button works again: opening a network, country or cable adds a step to your browser history, so Back takes you to what you were looking at before. The network search also stays in sync, finds AS numbers typed with leading zeros, and matches accented letters the same way as the main search.

- **1.0.15, December 18, 2026.** Search, counts and filters are ready sooner. They used to wait for the background map to finish loading, even when their data had already arrived. On a slow connection that saves a few seconds.

- **1.0.14, December 18, 2026.** The map shows up much faster. Cables, data centers and exchanges used to be drawn only after the background map had finished loading. Now they are drawn first, as soon as the page is ready: in a test on a 10 Mbps connection they appeared after about 1.5 seconds instead of 6. The file behind search and filters is also about 40% smaller.

- **1.0.13, December 18, 2026.** Two additions. A new “Population density” option in “Map views” shades the land by people per km², using the European Commission’s GHSL estimate for 2025. It sits under the cables and data centers, so you can see where the infrastructure is against where people live. piri also has optional sign-in now, for features that will need an account later. Nothing on the map needs one today. Accounts are by invite or approval, and piri keeps only a username and a password hash, with no email address.

- **1.0.12, December 17, 2026.** A security update. The map library, MapLibre GL JS, went from 5.6.0 to 5.24.2 to close a published flaw in how it cleans map credits. The risk on piri was low, because the site’s content security policy already blocked the attack. A weekly check now audits the bundled libraries.

- **1.0.11, December 16, 2026.** The “On the map now” counts are now right as soon as the map opens. Sometimes they were made just before the flat map turned into a globe, and stayed wrong until you moved it.

- **1.0.10, December 16, 2026.** A round of bug fixes. The “On the map now” list missed many cables on the globe (in one view of Africa it showed 58 of 351) and now counts them properly. Anything you pick from search is drawn even if its layer is off, cable filters also apply to a country’s highlighted cables, open cards no longer close when you change an unrelated filter, and satellite and earthquake pop-ups close when you switch their dots off.

- **1.0.9, December 16, 2026.** Fresher earthquakes and natural events. piri’s own server now fetches them from USGS and NASA every 30 minutes, instead of waiting for a scheduled GitHub job that often ran only once or twice a day.

- **1.0.8, December 16, 2026.** Satellites are back. They were hidden whenever the position file was more than three hours old, and that turned out to be most of the day. Now the file carries each satellite’s orbit and your browser works out where it is, updating about once a minute. Galileo and GLONASS have their own entries in the filter, search ignores accents (“dusseldorf” finds Düsseldorf), switching off subsea cables also hides the ones a country view had highlighted, and choosing Globe after a 3D city zooms back out.

- **1.0.7, December 14, 2026.** The menu footer now links to the full changelog on GitHub.

- **1.0.6, December 14, 2026.** The Day map is clearer: cables get a thin dark outline so pale colours stand out over land and sea, and a selected cable is drawn in dark ink instead of white. The menu’s symbols are now small drawn icons that look the same on every device, a detail card shows the name first, and text grows with your browser’s font size.

- **1.0.5, December 14, 2026.** Tested on an emulated phone with touch: selecting something now opens its card at the top of the bottom sheet and frames it in the map above, the menu header no longer eats the sheet, and the map scale and attribution stay out of the way. In Night mode the skip link and the map attribution are now easy to read. The data credits and “page not found” pages finally look like piri, in light and dark, and the map, markers and legend all share one set of colours.

- **1.0.4, December 14, 2026.** The *On the map now* list counts only cables and fibre routes the map actually draws in your view, so a London view no longer lists cables that merely pass nearby, and types with nothing in view are hidden. Menu sections are now headings that screen readers can jump between, button symbols are no longer read aloud, and Tab reaches the menu before the map controls. A mistyped address now shows a proper “page not found” page.

- **1.0.3, December 14, 2026.** The map now has a text version: an *On the map now* section lists the cables, landing stations, data centers, exchanges and fibre routes in view, and follows your layers and filters. Shared network and country links draw their highlights straight away, and highlights keep their shapes so colour is never the only clue. Search, filter results and a new skip link work with screen readers, and on phones the page no longer zooms when you tap the search box.

- **1.0.2, December 14, 2026.** A polish release. Filters that could never match anything are hidden until the data can answer them. Zoomed out, overlapping data centers and exchanges step aside so the cables and place names show through. Small text is easier to read, the natural-hazard filters use colour swatches that match the map, layer rows are easier to tap on phones, and you can add piri to your home screen.

- **1.0.1, December 14, 2026.** Anything you find now has its own link to share: a cable, a data center, a network’s footprint or a whole country. Detail cards link the map together, so a cable lists its landing stations by country and a landing station shows the data centers and exchanges nearby. At world zoom the map is calmer, so the cables stand out.

- **1.0.0, December 13, 2026.** The first stable release. Subsea cables, landing stations, data centers, internet exchanges and African fibre on one map, searchable by network, company or country, with satellite positions and their details, and automatic checks that the live site works as it should.

- **0.15.0, December 13, 2026.** Countries are now matched carefully: every site carries a standard country code taken from its source, and a cable's countries come from the landing stations it actually connects. Cables that cross the Pacific date line now zoom to the Pacific instead of the whole world.

- **0.14.0, December 13, 2026.** Map views (globe, flat, perspective, Earth imagery, terrain and 3D cities) now open at the top of the menu. If a satellite refresh fails, the map keeps the last good positions instead of losing them.

- **0.13.0, December 13, 2026.** Fresher data without rebuilding the site. Earthquakes, natural events and satellite positions are checked for updates every two hours, the network catalogue twice a day and the infrastructure data daily. Every file is checked before it goes live, and older data can never replace newer data.

- **0.12.0, December 13, 2026.** Faster on phones and slow connections. Searching for a network now downloads a small name index instead of the whole catalogue, map search no longer stutters while you type, and phones use less memory.

- **0.11.0, December 13, 2026.** Every cable, landing station, data center and exchange now has a permanent ID that stays the same if its name or position changes, and each record notes where its information came from and when.

- **0.10.0, December 13, 2026.** Safer updates: each new version of the site is switched in all at once and checked, and the old one comes back automatically if something is wrong. If one layer fails to load, the rest still appear, and the list of sources under the menu became a single Data credits link.

- **0.9.0, December 13, 2026.** A cleaner menu that puts the infrastructure first, with a Refresh button at the top. Landing stations are now turquoise anchors. The aircraft and shipping layers are gone, so piri sticks to the internet itself.

- **0.8.1, December 13, 2026.** Pick a network or a company and the map zooms to its footprint, lights up every site it reports and dims everything else.

- **0.8.0, December 13, 2026.** Look up any network by its AS number or company name and see every data center and exchange where it reports a presence. Open an exchange to list who’s connected there, or pick a country for a profile of its data centers, exchanges, cables and networks.

- **0.7.1, December 13, 2026.** On phones the menu now starts folded away, so you see the map first. Behind the scenes, every deploy checks that the map tiles are really being served.

- **0.7.0, December 13, 2026.** The satellite layer now covers the whole active catalogue, not just Starlink, and most satellites show their operator and hardware. Under the hood, piri can now load the map in pieces as vector tiles, so your browser fetches only the area you’re looking at. It was switched on the same day.

- **0.6.7, December 13, 2026.** More room for the map: hide the menu and the map fills the screen, and on phones it becomes a drawer at the bottom. The controls are grouped into sections you can fold away, search sits at the top, / jumps to it, and the map draws faster.

- **0.6.6, December 13, 2026.** Markers you can tell apart at a glance: blue squares for data centers, violet diamonds for exchanges and a seismic-wave icon for earthquakes. One satellite layer with filters by constellation, operator, hardware type and launch year, plus historical aircraft and shipping density.

- **0.6.5, December 13, 2026.** Owners for 40 cables, up from 12: more operator disclosures, plus a weekly refresh from Wikidata where no disclosure exists. Starlink position estimates are now collected automatically, and still only appear when you switch the layer on. Returning visitors always get the latest data.

- **0.6.4, December 13, 2026.** Each Earth & space layer now says clearly whether its data is missing, stale or failed, with a Retry button. Behind the scenes, every build checks that the map stays within a download budget, and only an explicit list of files is ever published.

- **0.6.3, December 13, 2026.** Fly into 23 cities in 3D, with OpenStreetMap buildings at their real heights around the data centers. piri also became easier for search engines and AI assistants to read, with a share image drawn from its own data and an `llms.txt`.

- **0.6.2, December 13, 2026.** Who owns a cable: details now show reported owners, the kind of evidence and its date, with a note when a disclosure is partial or old. Twelve cables have curated ownership so far, from public disclosures by Google Cloud, Meta, Telxius, Seaborn Networks and Global Cloud Xchange.

- **0.6.1, December 13, 2026.** Weekly snapshots you can trust: a source that comes back empty, broken or with far fewer records than last week is rejected, and the last good copy stays. The footer shows how fresh each source is. The globe now appears on first load, and the Blue Marble and terrain views work. Every source is now credited on the map itself.

- **0.6, December 13, 2026.** Infrastructure first: Earth events, satellites and traffic layers are off until you switch them on, and load only then. NASA imagery and terrain are installed on piri’s own server.

- **0.5, December 13, 2026.** Globe, flat and perspective views. Earthquakes from USGS and natural events from NASA, refreshed every 30 minutes. Optional satellite position estimates.

- **0.4, December 13, 2026.** Day and night maps, cable filters by owner, supplier and status, a feedback button, and the version and build date in the footer.

- **December 13, 2026.** Terrestrial fibre across Africa from AfTerFibre, lines from each internet exchange to its data centers, and post-quantum hardening.

- **December 12, 2026.** First public version: subsea cables, landing stations, data centers and internet exchanges, with search.

## Data credits

piri only exists because other people share their data. Data centers, internet exchanges and the network lookups come from [PeeringDB](https://www.peeringdb.com/), under its [acceptable use policy](https://www.peeringdb.com/aup), kept current by the networks themselves. Subsea cables and landing stations are © [TeleGeography](https://www.submarinecablemap.com/), shared under [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), which is why piri is non-commercial. African terrestrial fibre is © [AfTerFibre](https://afterfibre.opentelecomdata.org/) contributors under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The base map is from [OpenFreeMap](https://openfreemap.org/), © OpenMapTiles and © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Earth imagery is NASA’s Blue Marble from NASA Earth Observatory and NASA GIBS, terrain is from [Mapterhorn and its data contributors](https://mapterhorn.com/attribution/), earthquakes come from the [USGS](https://earthquake.usgs.gov/) and natural events from [NASA EONET](https://eonet.gsfc.nasa.gov/). Cable ownership for 12 systems comes from public disclosures by Google Cloud, Meta Engineering, Telxius, Seaborn Networks and Global Cloud Xchange. Cable ownership also comes from [Wikidata](https://www.wikidata.org/) contributors (CC0). Satellite positions are estimated from [CelesTrak](https://celestrak.org/) data, satellite operators and hardware come from Jonathan McDowell’s [GCAT](https://planet4589.org/space/gcat/) (CC BY 4.0). The full list, including sources used only when switched on, is on piri’s [credits page](https://piri.akcin.net/web/credits.html). Thank you to all of them.

If something on the map is wrong, the best fix is usually at the source. Update the PeeringDB record and piri picks up the change the following week.

## Sources

1. [piri, the live map](https://piri.akcin.net)
2. [piri source code on GitHub](https://github.com/mhmtkcn/piri)
3. [PeeringDB, the interconnection database](https://www.peeringdb.com)
4. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com)
5. [AfTerFibre, African terrestrial fibre map](https://afterfibre.opentelecomdata.org)
6. [PQ Ready report for piri.akcin.net](https://pq.akcin.net/?d=piri.akcin.net)
7. [piri changelog](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md)
8. [piri data credits](https://piri.akcin.net/web/credits.html)
9. [NASA GIBS, Blue Marble imagery](https://www.earthdata.nasa.gov/gibs)
10. [Mapterhorn terrain attribution](https://mapterhorn.com/attribution/)
11. [USGS earthquake feeds](https://earthquake.usgs.gov/)
12. [NASA EONET natural events](https://eonet.gsfc.nasa.gov/)
13. [OpenFreeMap base map](https://openfreemap.org/)
14. [IX Fórum 13 (2019), Infrapedia talk](https://forum.ix.br/2019/)
15. [IX Fórum 16 (2022), Infrapedia talk slides](https://forum.ix.br/files/apresentacao/arquivo/1545/18.pdf)
