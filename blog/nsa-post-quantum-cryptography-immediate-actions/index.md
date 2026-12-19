---
title: "The NSA Says Move to Post-Quantum Cryptography Now. Here Is What to Do First."
author: Mehmet Akcin
language: en
published: 2026-12-03
updated: 2026-12-12
canonical: https://mehmet.akcin.net/blog/nsa-post-quantum-cryptography-immediate-actions/
---

# The NSA Says Move to Post-Quantum Cryptography Now. Here Is What to Do First.

The six immediate actions in plain language, what really changed this week, and a 30-day plan for network, cloud and security teams.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-03

## Executive summary

- **What happened.** On December 2 the NSA told owners of national security systems to speed up the move to post-quantum cryptography, and eight of the largest technology companies said everyone else should too.

- **What it means.** There is no public evidence of a practical break. The risk is data recorded today and decrypted later, and hardware bought now that cannot be upgraded.

- **My recommendation.** Do not wait for more details. Start this month: name one owner, inventory what faces the internet, turn on TLS 1.3 with hybrid key exchange where your software already supports it, and put post-quantum requirements in every new purchase order.

- **What I am doing at EdgeUno.** This week I am naming one owner for the migration, with the budget and my backing to do it. Within 30 days that team brings me a dated plan they built themselves. From January we buy no network or security equipment without a written post-quantum roadmap from the vendor. And we will share our plan with customers who ask.

After the NSA published *Immediate Actions to Push Toward Post-Quantum*, my feed on X split in two. Half said encryption is broken. The other half said this is nothing new. Neither is quite right, and the real work sits in the gap between them.

## Why I pay attention to this

I worked at ICANN from 2006 to 2013. I was part of the team that ran L-root, one of the internet's 13 root servers, and in January 2010 it became the first root server to serve DNSSEC data. I was on the original design team that signed the DNS root zone, with ICANN as the holder of the root key signing key (KSK). I was also ICANN's Ceremony Administrator for KSK operations. That is the person who runs the key ceremony: every step with the root key happens at the Ceremony Administrator's direction, in front of the community's Crypto Officers and the auditors. ICANN called signing the root the biggest structural improvement to the DNS in twenty years. That project taught me a lesson I have not forgotten. Changing cryptography on the internet is rarely a math problem. The math was ready long before we were. What takes years is finding every place the old crypto lives, getting vendors to ship, and dealing with the boxes nobody can upgrade. The root key rollover proved it again: planned for October 2017, postponed, and completed in October 2018.

That is exactly what this advisory is about. It is a short document, and most of it is about inventory, vendors and stuck systems.

## What actually happened, without the drama

- **June 22.** Executive Order 14412 set dates for US federal systems: post-quantum key establishment on the most sensitive systems by the end of 2030, post-quantum digital signatures by the end of 2031.

- **August.** The IETF published RFC 10024, the standard for hybrid post-quantum key agreement in TLS 1.3.

- **November 30.** An AI research team released four research papers on lattice cryptography, the math under ML-KEM and ML-DSA. The main result is a new quantum algorithm for certain lattice problems. The company and outside cryptographers said it has no practical effect on systems today. One expert estimated the attack would need a computer the size of a galaxy. Both algorithms are still the recommendation.

- **December 2.** The NSA told owners of national security systems to speed up, citing recent discoveries by frontier AI companies that affect some cryptographic systems in use. It did not publish the details. The joint government statement said recent advances "do not present an immediate and widespread threat," and warned that this could change as AI advances.

- **Also December 2.** Amazon, Apple, Google, Microsoft and Oracle publicly backed the guidance.

So there is no new algorithm, no new deadline, and no public evidence of a practical break. What changed is the tone. The message moved from "plan" to "do." Nobody outside those briefings knows exactly what was disclosed. Cryptography engineer Filippo Valsorda reads the advisory as a hint that common 256-bit elliptic curves (P-256, X25519, Ed25519) may be much weaker than assumed, possibly even without a quantum computer. The NSA has not confirmed that, and other cryptographers push back: the NSA has required P-384 for its own systems for about a decade, so leaving 256-bit curves off its list is not new. I am not going to guess. You do not need to know to act.

## Why move now

- **Harvest now, decrypt later.** Anyone can record your encrypted traffic today and wait. If your data needs to stay private for ten years, the clock started already.

- **Hardware lives a long time.** A router, firewall or HSM you buy in 2027 will still be in the rack in 2034. If it cannot do post-quantum, you bought a problem.

- **AI is speeding up cryptanalysis research.** This week's lattice papers were AI-assisted. New attacks may now be found faster than anyone planned for.

## The six actions, in plain language

- **Inventory where you use cryptography.** TLS, IPsec, SSH, certificates, code signing, Wi-Fi, identity. For each system write down the product, patch level, owner and algorithm. You cannot fix what you cannot list.

- **Move TLS to version 1.3.** Turn on post-quantum settings where the product has them. Where you need hybrid, follow RFC 10024. Remove weak curves and old Diffie-Hellman groups. If a server cannot do 1.3, harden TLS 1.2 and record it.

- **Get post-quantum certificate authorities and roots of trust.** If someone else runs your PKI, ask them for their date.

- **Replace certificates and re-sign software.** Reissue what depends on deprecated algorithms, re-sign firmware and update packages, and write down which team owns each certificate.

- **Update software and firmware.** A lot of post-quantum support already ships in vendor releases, switched off. Test, upgrade, then remove the old defaults. Where there is no update, ask the vendor in writing.

- **Triage what cannot be upgraded.** Isolate it, segment it, watch live traffic for weak cryptography, and put a replacement date on it.

## What I would do first

**Key exchange before signatures.** Recorded traffic can be decrypted later. A signature cannot be forged in the past. So fix key exchange on everything that faces the internet first, and schedule signatures and certificates second. The federal dates follow the same order. One exception: for hardware you are buying now, check signatures and roots of trust first, because you cannot fix those after it ships.

**Use hybrid where you can.** Hybrid combines a classical elliptic-curve exchange with ML-KEM and stays safe as long as one of the two holds. After this week's lattice research, that hedge looks sensible to me. It matters even more if the 256-bit curves turn out weak: ML-KEM still protects the connection. Avoid key exchange that relies on a 256-bit curve on its own. RFC 10024 defines three options, and X25519MLKEM768 is the one most widely deployed. One caution: US national security systems follow CNSA 2.0, which has its own stricter rules. If you sell to that market, read the NSA FAQ before you choose.

**Fix the purchase order.** Ask every vendor for a written post-quantum roadmap before you sign. Australia's ACSC, CISA and the NSA published a list of questions to ask. Use it.

**Be honest about internet plumbing.** RPKI still relies on RSA signatures, and DNSSEC on RSA and elliptic-curve signatures. Post-quantum signatures are much larger, which is a real problem for DNS, and the standards work is still in progress. Nobody should sell you "quantum-safe routing" today. Track it. Do not pretend it is done.

**Build for agility.** This week showed the recommended algorithms may change again. The design that wins is the one where swapping an algorithm is a configuration change and not a forklift upgrade.

## What this means in Latin America

The advisory is written for US national security systems. If you run a bank in São Paulo, an ISP in Bogotá or a cloud platform in Mexico City, it does not bind you. Use it anyway. It is the best free checklist available, and customers who sell into the United States will start sending you questionnaires.

The large clouds and CDNs are ahead. The gap in our region is in the middle: site-to-site VPNs, older firewalls, load balancers and management interfaces nobody has touched in years. That is where I would look first.

## A 30-day plan

- **Week 1.** Name one owner for the migration. One person, not a committee.

- **Weeks 1 and 2.** Inventory everything that faces the internet. Internal systems come next.

- **Weeks 2 and 3.** Turn on TLS 1.3 and hybrid key exchange wherever your current software already supports it.

- **Week 3.** Send the vendor questions to your top ten suppliers and add post-quantum language to new purchase orders.

- **Week 4.** Publish the list of systems that cannot be upgraded, with isolation steps and replacement dates. Review it monthly with leadership.

## Frequently asked questions

**What is post-quantum cryptography?** Encryption and signature algorithms designed to resist attacks from quantum computers. The main NIST standards are ML-KEM for key exchange and ML-DSA for signatures.

**What is CNSA 2.0?** The NSA's list of approved algorithms for US national security systems. New purchases for those systems must support it from 2027.

**Does this apply outside the United States?** Not legally. In practice the same steps protect any organization, and the UK's NCSC said the warning reinforces the need to speed up migration, at a measured pace.

*If you are working through this migration too, tell me what is slowing you down. I read the replies.*

## Sources

1. [NSA, Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
2. [ONCD, NSA, CISA joint statement, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
3. [NSA press release, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
4. [ICANN, DNSSEC deployment in the root zone begins, January 27, 2010](https://www.icann.org/en/announcements/details/dnssec-deployment-in-root-zone-of-dns-begins-at-icann-27-1-2010-en)
5. [VentureBeat, December 3, 2026 (Valsorda reading of the advisory)](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)
6. [CSO Online, December 3, 2026 (Valsorda on P-256, X25519, Ed25519)](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)
7. [IETF RFC 10024, hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024)
8. [Executive Order 14412](https://www.presidency.ucsb.edu/documents/executive-order-14412-securing-the-nation-against-advanced-cryptographic-attacks)
9. [ASD ACSC, CISA, NSA: Post-quantum questions to ask your vendors](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)
