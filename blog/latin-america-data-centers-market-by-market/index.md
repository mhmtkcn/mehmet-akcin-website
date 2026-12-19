---
title: "Latin America's Internet Lands on a Few Beaches. Is That Enough for What Comes Next?"
author: Mehmet Akcin
language: en
published: 2026-12-11
updated: 2026-12-12
canonical: https://mehmet.akcin.net/blog/latin-america-data-centers-market-by-market/
---

# Latin America's Internet Lands on a Few Beaches. Is That Enough for What Comes Next?

I mapped the subsea cables that land in Latin America and all 665 interconnection data centers. São Paulo is the front door, the Pacific is thin, and capacity could more than double by 2031.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

## The short version

- **Most of the region's internet comes in by sea.** I mapped 31 subsea cables that land in Latin America, and they come ashore on a surprisingly short list of beaches.

- **São Paulo is the front door.** Seven cables in service land on its coast, a short haul from the most connected data center in Latin America. Fortaleza has even more landings. The Pacific coast has far fewer.

- **Data centers follow the cables.** Of the 665 interconnection data centers listed in PeeringDB, 370 are in Brazil, and one building near São Paulo hosts 604 networks.

- **The next five years could more than double the region's capacity.** My rough estimate is about 1.4 GW today and 3.5 to 4 GW by 2031. Power, not demand, decides whether it happens.

When people picture the internet, they picture something weightless. In Latin America it is very physical. It arrives on a handful of beaches, in cables about as thick as a garden hose, and it lives in a few dozen buildings near those beaches. Where those cables land and where those buildings sit decides how fast a page loads in Lima, what a gigabit costs in Bogotá, and what happens when a ship drags its anchor off the coast of Chile.

So I put both on one map: the subsea cables, and every interconnection data center in the region.

Subsea cables landing in Latin America and 665 interconnection data centers, sized by the networks present in each. Cable routes are approximate. Sources: TeleGeography Submarine Cable Map and PeeringDB, December 2026.

A note on the map. The cable list and landing points come from TeleGeography's Submarine Cable Map. I routed each cable through open sea between its real landing points, so the paths are close to, but not exactly, the surveyed routes. "Networks present" is PeeringDB's own count for each data center, reported by the operators, so treat it as a floor.

## São Paulo is the front door

Seven cables in service land on the São Paulo coast, at Santos and Praia Grande: Seabras-1 and Monet to the United States, Malbec, Tannat and Firmina down to Uruguay and Argentina, and the older SAm-1 and SAC rings. From the beach to the data centers west of the city is a short haul. That is where the traffic actually goes in. Equinix SP4 in Barueri hosts 604 networks, more than any other building in Latin America, and greater São Paulo alone lists nearly as many data centers as all of Argentina.

## Fortaleza is the crossroads

Fortaleza, on Brazil's northeast tip, has the most landings on my list: nine cables in service. It is the shortest jump to Europe (EllaLink), to Africa (SACS to Angola, SAIL to Cameroon) and up to the US East Coast. A city that many people outside Brazil could not place on a map has become one of the most important interconnection points in the hemisphere, with Tecto, AngoNAP and Ascenty all operating there. Next door at Pecém, a 200 MW data center is going up for a single tenant.

## The Pacific is thin

The west coast tells a different story. Peru's international capacity comes ashore at Lurín, south of Lima, and Chile's at Valparaíso and Arica, on a handful of systems: SAm-1, SAC, Mistral and Google's Curie. Chile has its own domestic cable, Prat, running down the coast. That is a short list for two countries with more than 50 million people and growing cloud markets. A single fault on the Pacific side matters more than one on the Atlantic, which is why new routes like Alisios, planned for 2028, and the trans-Pacific Halaihai matter so much.

## The Caribbean is a switchboard

North of the equator the map turns into a web. Cartagena, Barranquilla, Panama and Puerto Rico each sit on several systems, and almost everything eventually reaches Florida, at Boca Raton or Hollywood. Panama is the hinge: cables that land on its Caribbean side cross the isthmus by land to reach the Pacific. Mexico is the odd one out. Its biggest data center market, Querétaro, is inland, and much of its international traffic reaches the United States over land, not sea.

## Where the data centers sit

Each market has one or two buildings that lead it:

- **Brazil:** 370 listed facilities, led by Equinix SP4 (604 networks), SP2 (232) and RJ2 in Rio (183).

- **Argentina:** 70, spread across the country by CABASE's exchanges in 27 cities. CABASE Buenos Aires has 159 networks.

- **Mexico:** 54, with Querétaro now the hub. KIO Querétaro 1 leads with 69 networks.

- **Chile:** 49, 32 of them in Santiago, led by Cirion SAN1 (71).

- **Colombia:** 24, mostly in Bogotá, led by Equinix BG1 (82), with Barranquilla as the coastal landing.

- **Peru:** 15, and the market runs through Cirion LIM1 (67).

## The next five years

How much capacity is there, and how much is coming? The honest answer depends on who is counting. JLL puts the region's data center inventory at 1,105 MW at the end of 2025, up from 384 MW in 2019. BNEF tracks about 1,183 MW of live capacity. Some surveys that include private enterprise sites reach 2.5 GW. My working number for today is about 1.4 GW.

For 2031, I put the most likely range at **3.5 to 4 GW**, roughly two and a half to three times today. That is my own rough estimate, built from these forecasts:

- **Brazil:** JLL expects the market to double by 2030, with 660 MW already under construction.

- **Mexico:** the Mexican Data Center Association projects 1,516 MW by 2030, up from 279 MW. I count only part of that, because Mexico's announced pipeline runs well ahead of what is actually operating.

- **Chile:** Colliers counts 367.8 MW of new capacity in the pipeline to 2031.

- **Colombia:** more than 400 MW of projects, mostly around Bogotá.

If only what is under construction gets finished, the region lands nearer 2.5 GW. If the AI campuses announced in Rio, Porto Alegre, Querétaro and Patagonia get built, 6 GW or more is possible. The tens of gigawatts that sometimes get quoted are lists of announcements, not forecasts.

## The questions I keep asking

- **Will the cables keep up with the buildings?** Eight new systems are planned on my list, but AI campuses are being designed in gigawatts. A 200 MW campus is only as useful as the routes that reach it.

- **Is the Pacific coast one bad week away from a crisis?** Chile and Peru depend on very few systems. Redundancy there is not a luxury.

- **Who gets the power?** In Querétaro and Santiago the limit is the grid, not land or demand. The countries that connect data centers to power fastest will take the next wave.

- **Will the region build or just rent?** Most of the new capacity is being built for a few global platforms. The interesting question is how much of it serves Latin American companies and users.

I work on this every day at EdgeUno, where we connect many of these buildings, but the map is bigger than any one company. I'll keep updating it as cables and campuses come online. If you see something I got wrong, tell me on [LinkedIn](https://www.linkedin.com/in/mehmet) or [X](https://x.com/mhmdatx).

## Sources

1. [TeleGeography, Submarine Cable Map](https://www.submarinecablemap.com/)
2. [PeeringDB, facility listings for Latin America and the Caribbean](https://www.peeringdb.com/)
3. [JLL via Bloomberg Línea, Latin America data center inventory 2019 to 2025](https://www.bloomberglinea.com/economia/centros-de-datos-se-expanden-a-ritmo-record-en-latinoamerica-y-estos-cuatro-paises-dominan/)
4. [JLL, Data Center Brasil 2026](https://www.jll.com/en-us/insights/brazil-data-center-report-shows-record-growth-in-2026)
5. [Mexico Business News, BNEF and MEXDC on Mexico's operating capacity](https://mexicobusiness.news/energy/news/ioa-data-center-race-depends-grid-not-generation)
6. [Mexico Business News, MEXDC capacity outlook to 2030](https://mexicobusiness.news/energy/news/powering-manufacturing-and-data-center-boom)
7. [Intelligent CIO, Colliers on Chile's 367.8 MW pipeline](https://www.intelligentcio.com/latam/?p=20083)
8. [Industrial Info Resources, Colombia's data center pipeline](https://www.industrialinfo.com/iirenergy/industry-news/article/colombias-us343-billion-data-center-pipeline-could-add-more-than-400-mw-in-new-capacity--364784)
9. [Industrial Info Resources, Latin American data center projects](https://www.industrialinfo.com/news/article/latin-american-data-center-projects-near-us200-billion--364354)
