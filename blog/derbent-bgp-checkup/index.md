---
title: "Derbent: A BGP Checkup That Shows Its Evidence"
author: Mehmet Akcin
language: en
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/blog/derbent-bgp-checkup/
---

# Derbent: A BGP Checkup That Shows Its Evidence

Type an ASN, an IP address or a prefix and see how the internet routes it: who announces it, who it connects to, which paths reach it, whether the registries agree and whether RPKI allows it. Every answer comes with its source.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## The short version

- **Derbent is a free BGP checkup** at [bgp.akcin.net](https://bgp.akcin.net/). Type an ASN, an IP address or a prefix and see how the internet routes it.

- **It shows evidence, not a score.** Every number comes from RIPE NCC’s Routing Information Service, with the source and the time it was fetched. When a source doesn’t answer, it says so instead of guessing.

- **It’s post-quantum ready.** Your browser talks to it over TLS 1.3 with hybrid X25519 + ML-KEM-768, over HTTP/2 and HTTP/3, and my own [PQ Ready](https://pq.akcin.net/) rates it Ready.

- **It treats every network the same,** including EdgeUno’s. The code is open source under the BSD license.

Anyone who runs a network asks the same few questions every week. Is my new prefix visible everywhere, or only in some places? Did the ROA I just created actually match the announcement? Who is this network next to? Do the routing registries say what BGP says? The data to answer all of them is public, but it’s spread across a handful of APIs, and reading the raw JSON at two in the morning is no fun.

Derbent puts those answers on one page.

## Why the name

In the Ottoman Empire, a *derbent* was a guarded pass on a main road. The villages around it kept the road safe and watched who came through, and in return they were spared some taxes. Every caravan had to cross one. BGP routes are the same kind of road: everything on the internet travels over them, and somebody has to keep an eye on who is using them.

## What it shows

- **For a network (ASN):** who holds it, how many IPv4 and IPv6 prefixes the world sees, how many of RIPE’s route collectors can see it, a sample of its neighbors drawn as a graph, and whether its announcements match what it has registered in the routing registries (IRR).

- **For an IP address or prefix:** whether it’s announced, which networks originate it, and an RPKI check for each origin: valid, invalid, or not covered by a ROA.

- **For a prefix, the paths it takes:** Derbent can load a sample of the AS paths RIPE’s collectors saw on the way to it, grouped and sorted by how often each one appeared. You see which networks sit between the collectors and the origin. The order is what BGP announced, not a contract between those networks.

- **A quick origin check:** give it an ASN and a prefix and it tells you whether RPKI allows that pair.

Version 0.3 splits each report into tabs: overview, related prefixes, paths, routing security and the raw evidence. Click any network or prefix in a report to look it up next. Your recent searches stay in your own browser, and you can clear them. The page works in English, Spanish, Portuguese and Turkish, and everything on it is also available as JSON, so you can use it from a script.

## What it doesn’t claim

Routing tools love a single health score. Derbent doesn’t have one, because there’s no honest way to make one. Instead it’s careful about what the data means. RIS data is a snapshot, not a live feed. Two networks being neighbors says nothing about who pays whom. RPKI checks who is allowed to originate a prefix, not the whole path, so Derbent never calls something a hijack or a leak. And a source that didn’t answer is shown as unavailable, never as zero.

## Is it ready for quantum computers?

Yes, where it counts. Everything between your browser and Derbent uses TLS 1.3 with the hybrid X25519 + ML-KEM-768 key exchange, on both HTTP/2 and HTTP/3. Older TLS versions are switched off. A client too old for ML-KEM can still connect with classical X25519, but every current browser gets the hybrid. PQ Ready gives it 96 out of 100.

Not yet: two things that aren’t up to me. The certificate is still signed with a classical algorithm, like every website’s, because public certificate authorities can’t issue post-quantum certificates for browsers yet. And the connection from Derbent to RIPE’s servers still uses classical key exchange, because they don’t offer ML-KEM yet. Derbent will switch to it on its own the day they do. Everything it fetches there is public routing data anyway.

## What’s changed

- **Fix, December 13, 2026.** Very large networks load more of their report. The first RIPEstat lookup for a network like Cloudflare can take over 15 seconds and return more than 5 MB, which Derbent used to give up on. It now waits longer and accepts bigger answers. If RIPEstat still doesn’t answer in time, the report says so plainly, and a retry a minute later is usually fast.

- **Site update, December 13, 2026.** The appearance menu is now a clear day/night button in the top bar: one click cycles Auto, Day and Night. The site also tells search engines and AI assistants what it is, with a share image made from a real report, structured data, a plain-text summary at [bgp.akcin.net/llms.txt](https://bgp.akcin.net/llms.txt) and a short description for browsers without JavaScript.

- **0.4, December 13, 2026.** Faster. Results now appear piece by piece as each source answers, through the new streaming endpoint `/api/v1/diagnose-stream`, instead of after the slowest one. Identical lookups share a single request to RIPEstat, recent answers are cached for five minutes, and the page itself is smaller and cached by your browser. Very large networks can still take a while, because the speed of the first lookup depends on RIPEstat.

- **0.3.1, December 13, 2026.** Day, night or system appearance, remembered in your browser. The page now shows its version, build time and code revision, also available at `/api/v1/version`. A feedback form opens a ready-made email in your own mail app; Derbent itself sends and stores nothing.

- **0.3, December 12, 2026.** Reports split into tabs, with click-through from any network or prefix. Observed AS paths for a prefix, through the new `/api/v1/paths`. Related prefixes, individual RPKI checks, and recent searches kept only in your browser.

- **0.2, December 12, 2026.** A new dashboard: headline numbers, RIS visibility bars, a registry-consistency bar, a graph of observed neighbors and a filterable prefix table.

- **0.1, December 12, 2026.** First public version at bgp.akcin.net: network, IP and prefix reports, the RPKI origin check and the JSON API, in four languages.

## Try it

Open [bgp.akcin.net](https://bgp.akcin.net/) and type your own ASN. From a terminal:

```
curl 'https://bgp.akcin.net/api/v1/diagnose?resource=AS13335'
curl 'https://bgp.akcin.net/api/v1/rpki?asn=AS13335&prefix=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/paths?resource=1.1.1.0/24'
curl 'https://bgp.akcin.net/api/v1/version'
```

Or run your own copy. It’s one small Go program with no database:

```
git clone https://github.com/mhmtkcn/derbent
cd derbent && go run .
```

Derbent is an early, non-commercial version, and the data belongs to RIPE NCC under their terms of use. The code is at [github.com/mhmtkcn/derbent](https://github.com/mhmtkcn/derbent). If it shows something wrong about your network, or you want a check it doesn’t have yet, open an issue or find me on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Data credits

Every routing, registry and RPKI result in Derbent comes from [RIPEstat](https://stat.ripe.net/), run by RIPE NCC, and the route collector data behind it comes from RIPE NCC’s [Routing Information Service](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/). That service only works because hundreds of networks around the world share their BGP feeds with it. Derbent uses the data under the [RIPEstat terms and conditions](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/), for non-commercial use, and every report links each figure back to its source and retrieval time. Thank you to RIPE NCC and to every network that peers with RIS.

## Sources

1. [Derbent, live at bgp.akcin.net](https://bgp.akcin.net/)
2. [Derbent on GitHub](https://github.com/mhmtkcn/derbent)
3. [RIPEstat Data API, the source of Derbent’s routing data](https://stat.ripe.net/docs/data-api/ripestat-data-api)
4. [RIPE NCC Routing Information Service (RIS)](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/)
5. [RIPEstat service terms and conditions](https://www.ripe.net/about-us/legal/ripestat-service-terms-and-conditions/)
6. [RFC 6811: BGP prefix origin validation with RPKI](https://www.rfc-editor.org/rfc/rfc6811)
7. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
