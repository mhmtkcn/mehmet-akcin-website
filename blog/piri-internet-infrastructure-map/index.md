---
title: "piri: Infrapedia Is Back, Built the Other Way Round"
author: Mehmet Akcin
language: en
published: 2026-12-12
updated: 2027-01-01
canonical: https://mehmet.akcin.net/blog/piri-internet-infrastructure-map/
---

# piri: Infrapedia Is Back, Built the Other Way Round

Years ago I started Infrapedia to map the internet’s physical layer. piri brings the idea back with no account needed, built entirely from open data that refreshes itself every week.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## The short version

- **What it is.** piri is a free, open map of the internet’s physical layer: 715 subsea cables, 1,930 landing stations, 144 terrestrial fibre networks across Africa, 5,305 data centers and 1,167 internet exchanges, all on one map you can search.

- **Why it exists.** Years ago I started Infrapedia to map the world’s internet infrastructure. piri brings that idea back with a very different approach.

- **What’s different.** No account needed, no editors to keep happy. piri builds itself from open sources the industry already maintains, then publishes the result as plain files.

- **How it stays current.** Infrastructure data refreshes every week and the map picks up new earthquakes and storms every 30 minutes, all checked before they go live. The map itself is a handful of static files you can copy, fork or host yourself.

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

A short Python script downloads all three, cleans them up and writes a handful of map files. A scheduled job on GitHub runs it every week. The map itself is a single page that reads those files, so it doesn’t need a database or an account. Two small things now run beside it: a job that fetches earthquakes and natural events every 30 minutes, and an optional sign-in for features that will need one later. If I disappeared tomorrow, anyone could fork the repository and carry on.

That’s the trade I wanted: less control over the data, much less upkeep, and a map that stays current without me.

## What you can do with it

- **Search anything.** Type a cable, an exchange, a data center, an operator or a city and the map flies there.

- **Follow a cable.** Click one to light up its whole route and see its length, the year it entered service and, where it’s been disclosed, who owns it. Forty cables have owners so far.

- **Trace fibre over land.** Across Africa, click a fibre route to see who operates it and when it went live. Routes that are planned or still being built are dashed.

- **See what lands where.** Click a landing station and every cable that comes ashore there lights up.

- **Open up an exchange.** Click an internet exchange to see how many networks are on it, with lines drawn to every data center it reaches. DE-CIX Frankfurt, for example, shows 1,020 networks across 26 buildings.

- **Size at a glance.** Data centers and exchanges are drawn bigger the more networks they hold, so the places that really matter stand out.

- **Turn the world.** piri opens as a globe. Switch to a flat map, a tilted perspective, NASA’s Blue Marble imagery or terrain, each with a day or night base map. In 23 cities you can zoom right in and see the buildings in 3D.

- **See which cables are broken.** Reported faults are marked on the cables themselves, with how long they have been open and when a repair is expected. [Show only the faults](https://piri.akcin.net/?outages=1) and the rest of the map fades back. Only publicly reported faults appear, so some will be missing.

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

The last three releases are below. Every earlier one is in the [full changelog on GitHub](https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md).

- **1.4.8, January 2, 2027.** The Back button returns to the earlier place on the map. Copied links include the view, natural hazards and satellites, and filtered links open on their matches. Search understands more ways to write a country, and “aws” finds Amazon. Terrain shows mountain ranges, and faults say how far out they were reported.

- **1.4.7, January 2, 2027.** Click the piri logo to go back to the whole map, with selections and filters cleared.

- **1.4.6, January 2, 2027.** Maintenance only: the tools that build and test piri are up to date. Nothing changes on the map.

- **1.4.5, January 2, 2027.** Searching for “Turkey” or “Brasil” now finds the country. Filters say what they are showing, and a filtered link opens on the right part of the map. Earthquakes and other hazards have their own symbols, so they no longer look like cable faults.

- **1.4.4, January 2, 2027.** Filters now stay on when you reload and travel with the link you share. On tablets, the faults-only view goes straight to the faults, and a selected cable is much easier to see in Day.

- **1.4.3, January 2, 2027.** A new Get updates section in the menu has a feed of piri releases, so you can follow along in your feed reader.

- **1.4.2, January 2, 2027.** Cable faults are easier to trust: each one names the right cable when you point at it, shows when its record was last updated, and has a dashed edge if its position is approximate. Cables without a fault now say so, and red on the map always means a fault. Keyboard and large-text use got better too.

- **1.4.1, January 2, 2027.** Cable faults now refresh every 30 minutes, along with earthquakes and storms.

- **1.4.0, January 2, 2027.** Subsea cable faults are now on the map. Affected cables turn red, or dashed amber once a repair is planned or under way, with a marker where the fault is. [One button](https://piri.akcin.net/?outages=1) shows only the faults, and each cable’s card gives the dates, the expected repair and the sources. The records come from [Submarine Cable Status](https://submarinecablestatus.com) (CC BY 4.0), where a person checks each one.

- **1.3.1, January 2, 2027.** Country profiles outside Africa read properly again after 1.3.0 squeezed their stats table. Esc in a dialog no longer closes the card behind it, and a selected exchange now stands out from its data centers. On phones the first button reads "Search & explore" and network links keep the profile in view. Satellites are visible in Day, with a colour key, and landslides have their own colour.

- **1.3.0, January 2, 2027.** Picking something outside a highlighted country or network now clears the highlight, instead of greying out what you picked. On phones, shared network links open on the profile, and the menu bar has the piri name and a search button. Searching a company such as "Equinix" lists it near the top. There are keyboard shortcuts (press ?), a "Reset map" link, calmer satellites and landing stations, fading of other cables when one is picked, map controls that follow Night, and a friendlier page-not-found page.

- **1.2.1, January 2, 2027.** Buttons and search boxes have clearly visible outlines in both Day and Night. Refresh and Sign in moved to the footer, as "Reload data" next to the data date and a sign-in link that says the map works without an account. Network and country profiles show which list is open, cable cards are shorter, and hazard options are listed in order.

- **1.2.0, January 2, 2027.** Search finds countries now: type "Brazil" or "BR" and press Enter to see its data centers, exchanges and cables. Results are grouped by type, and rows with the same name show the city or route that tells them apart. There is one search box instead of two. A shared link to something that is no longer in the data says so instead of just showing the world map. On phones, picking something lowers the menu so more of the map stays visible, with a handle to raise it again.

- **1.1.7, January 1, 2027.** New versions of piri now go live within minutes of passing their checks, instead of waiting for one of two daily updates. If a new version doesn't work on the live site, the previous one comes back by itself.

- **1.1.6, January 1, 2027.** The map views work again when Population density is on. Globe, Perspective, Earth imagery, Terrain and 3D city could do nothing when clicked, because the map was waiting for population data in places where nobody lives. The earthquake, natural event and satellite layers could get stuck the same way, and that is fixed too.

- **1.1.5, December 21, 2026.** piri keeps working when something it depends on fails. If the base map can't load, cables, sites and search appear on a plain background with a note. Without WebGL, the menu says why the map can't start. Link values that can't be used are dropped from the address.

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
