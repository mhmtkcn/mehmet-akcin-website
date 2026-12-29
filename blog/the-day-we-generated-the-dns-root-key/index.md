---
title: "The Day We Generated the DNS Root Key"
author: Mehmet Akcin
language: en
published: 2026-12-12
updated: 2026-12-29
canonical: https://mehmet.akcin.net/blog/the-day-we-generated-the-dns-root-key/
---

# The Day We Generated the DNS Root Key

Eight seconds in the log. Thirty-five pages of instructions. My part in the first root key ceremony, and what I still use from that day as an engineer and CEO.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

There are two lines in a [log file from June 16, 2010](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log) that I’d like you to see. At `21:19:16 UTC` the machine started generating a key pair. At `21:19:24` it reported success.

Eight seconds. The [script we followed](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf) runs to 35 pages.

I was in Culpeper, Virginia, that day. If you open the first page of the script, you’ll see my name next to two letters, **CA**. They stand for Ceremony Administrator. I ran ICANN’s first production key ceremony for the DNS root.

Culpeper, Virginia, June 16, 2010. I’m at the front table, in the red shirt and black tie.

## How I got to that room

I joined ICANN in 2006. Back then, L-root, one of the internet’s 13 named DNS root servers, operated from a single location. I was on the team that first deployed anycast for L-root, starting with [Los Angeles and Miami](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13). Two sites could answer queries sent to the same IP address. If one went offline, routing could take the traffic to the other.

In March 2013, [Joe Abley documented 273 nodes in 143 locations](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3). I left ICANN later that year.

Anycast helped us get an answer to you. DNSSEC tackled a different question. How could your resolver tell whether the answer was authentic?

## What I did in Culpeper

I was part of the [original Root DNSSEC Design Team](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49). ICANN and VeriSign worked together on the design with support from the U.S. Department of Commerce’s NTIA. On June 16, as Ceremony Administrator, I carried out the steps that generated the root’s first production Key Signing Key (KSK). ICANN was the custodian. Crypto Officers, witnesses and auditors were there to check the work.

The root KSK signs the set of public keys for the root zone. Other keys sign the zone’s data. A validating resolver can start with a trusted root key and follow a chain of signatures and delegation records down to a signed domain.

That’s why the other names on page one matter. You can see who had which responsibility, [watch the ceremony from three camera angles](https://www.iana.org/dnssec/ceremonies/1) and compare what happened with the script. Sixteen years later, you can still check my work.

Three days later I [spoke to Webrazzi in Turkish](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/). On July 12, I ran the [second ceremony in El Segundo](https://www.iana.org/dnssec/ceremonies/2), California. On July 15, [the root trust anchor was published](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates).

## From DNS to delivering content

At Microsoft, I helped the DNS team bring the server closer to IETF standards. Then I wanted to work on what happens after DNS gives you an address. How do you get a large download to someone thousands of miles away? That took me into content delivery networks and later to Yahoo’s global network.

## Why I still write code

I’m the CEO of EdgeUno today. I came to this job as an engineer. I still write code on nights and weekends.

Take a DNSSEC key change. I can see the new key on my server, but your resolver may still have the old set cached. What happens if I start signing with the new key alone?

That’s a question I wanted [Ferman’s rollover checker](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks) to answer before anyone published a change. It checks a proposed zone against the current one and the parent’s DS records. It asks the operator to supply timing information about [how long the old keys could stay in caches](https://www.rfc-editor.org/rfc/rfc7583.html). It leaves key removal to a person.

Go back to the log and look for `19036`. That was the key tag. A few weeks after those eight seconds in Culpeper, DNS operators around the world could use that number to identify the key we had generated.

## Sources

1. [IANA · Root KSK Ceremony 1 · Recordings](https://www.iana.org/dnssec/ceremonies/1)
2. [ICANN · Ceremony 1 · PDF](https://data.iana.org/ksk-ceremony/1/ceremony1-script.pdf)
3. [IANA · kskgen · 2010-06-16](https://data.iana.org/ksk-ceremony/1/kskgen-20100616-211906.log)
4. [IANA · Root DNSSEC Launch Status Updates](https://www.iana.org/archive/root-dnssec-launch/launch-status-updates)
5. [IANA · Root KSK Ceremony 2](https://www.iana.org/dnssec/ceremonies/2)
6. [Webrazzi · Mehmet Akcin · 19.06.2010](https://webrazzi.com/2010/06/19/icann-turk-muhendis-ile-dnssec-ve-web-guvenligi-hakkinda-konustuk/)
7. [ICANN · Update on IANA · 2007, p. 13](https://archive.icann.org/en/meetings/losangeles2007/files/losangeles/presentation-ccnso-iana-updates-davies-30oct07.pdf#page=13)
8. [J. Abley · L-Root Anycast Node Identification · March 2013](https://datatracker.ietf.org/doc/html/draft-jabley-dnsop-anycast-mapping-00#section-3)
9. [Ferman · DNSSEC](https://github.com/mhmtkcn/ferman-dns#automated-rollover-checks)
10. [IETF · RFC 7583 · DNSSEC Key Rollover Timing Considerations](https://www.rfc-editor.org/rfc/rfc7583.html)
11. [ICANN 37 · Root DNSSEC Design Team · Nairobi, 2010, p. 49](https://archive.icann.org/en/meetings/nairobi2010/bitcache/Signing%20the%20Root%20-%20Kim%20Davies%2C%20IANA-vid%3D9503%26disposition%3Dattachment%26op%3Ddownload.pdf#page=49)
12. [RFC 7108 · L-Root Anycast Nodes](https://www.rfc-editor.org/rfc/rfc7108.html)
