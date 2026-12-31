---
title: "The Post-Quantum Deadline Just Moved. Here Is What the Internet Needs to Do in 2027."
author: Mehmet Akcin
language: en
published: 2026-12-31
updated: 2026-12-31
canonical: https://mehmet.akcin.net/blog/post-quantum-cryptography-2027-nist-deadlines/
---

# The Post-Quantum Deadline Just Moved. Here Is What the Internet Needs to Do in 2027.

New NIST deadlines, what they mean for networks and a practical 30-day migration plan.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-31

Yesterday, five US government agencies changed the conversation about internet security. The date we had been planning around moved forward. More importantly, the warning is not just about waiting for a quantum computer.

On December 30, 2026, ODNI, ONCD, NSA, CISA and NIST issued a [joint follow-up statement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) identifying specific traditional public-key algorithms that should be replaced faster. NIST published a [revised transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines) the same day. These are official developments worth reading, especially if you operate networks, cloud platforms, financial services or critical infrastructure.

## What exactly changed?

The government says mathematical results from advanced US AI laboratories have revealed risks to some conventional public-key cryptography. The statement does not publish the underlying cryptanalytic results or demonstrate that anyone can decrypt every HTTPS connection today. We should distinguish what is documented from what is speculation.

- **Immediately:** mitigate DSA, deprecated Diffie–Hellman groups (including IKE 22, 23 and 24), and pairing-based cryptography. Smaller elliptic curves such as P-256 and Ed25519 are now deprecated under NIST guidance.
- **January 1, 2028:** new standalone protection using the affected smaller curves is disallowed under NIST's schedule. Limited legacy verification and key recomputation remain possible.
- **January 1, 2029:** other covered classical public-key algorithms, including RSA and P-384/P-521, become deprecated.
- **January 1, 2033:** general disallowance of covered quantum-vulnerable public-key algorithms is planned.

These dates supersede the earlier NIST IR 8547 schedule; they are not universal legal deadlines for every business, nor predictions of when a quantum computer will break encryption. Approved composite key establishment with ML-KEM may include a classical component under the specified NIST conditions. Do not mistake such a hybrid for standalone classical key exchange.

## What does that mean for my browser, email and data?

Picture two people establishing a private conversation. First they need a secret for encrypting their messages. Then they need proof that the person on the other end is who they claim to be. Those are different cryptographic jobs: key establishment and authentication. Your HTTPS connection can use post-quantum key establishment while the certificate authenticating the website still uses RSA or elliptic-curve signatures.

Traditional public-key algorithms are vulnerable to sufficiently powerful quantum cryptanalysis. Another concern is that encrypted traffic captured today might be retained and deciphered later. That matters for medical records, government documents, financial information and intellectual property that must remain confidential for years. It does not mean the current announcement proves such decryption is happening. Nor does it mean that AES encryption has suddenly become obsolete: NIST still lists AES as acceptable.

## What can replace the algorithms?

NIST standardized ML-KEM (FIPS 203) for establishing keys, and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for digital signatures. A practical first step for many HTTPS services is a compatible TLS 1.3 hybrid such as X25519MLKEM768. The goal is to use standardized, maintained implementations, not to invent our own cryptography. Moving temporarily to a still-approved classical algorithm may reduce immediate risk but is not a permanent post-quantum solution.

## Why network operators should care

This is a migration of trust, not a wholesale replacement of the internet. The packet forwarding infrastructure is not necessarily the problem. Look at management-plane SSH, VPN key establishment, HTTPS APIs, internal PKI, mail gateways, DNSSEC, routing-security signatures and signed firmware or software updates. For a carrier, distinguish customer-managed encrypted sessions from services the carrier terminates or authenticates.

Some of these ecosystems cannot migrate independently of their peers, hardware suppliers, certificate authorities or protocol standards. An abrupt blanket change could break connectivity. Test real clients, monitor failed handshakes, compare CPU and latency, and keep a rollback plan. Don't buy quantum-branded hardware before establishing what the software and protocols already support.

## A 30-day plan that does not require a quantum laboratory

- **Inventory:** list services, libraries, certificates, signing keys, algorithms, key lengths, owners and dependencies, including internal assets. Record how long data must remain confidential.
- **Prioritize:** identify immediate-mitigation algorithms first; next identify deprecated smaller curves, exposed trust anchors, sensitive data and internet-facing systems. Validate observations against actual configuration.
- **Ask suppliers:** request a version-specific roadmap for standardized PQC, certificate support, hardware compatibility and upgrade costs. A marketing label is not a technical answer.
- **Pilot:** test hybrid key exchange where interoperable; assess certificate and signature migration independently. Include legacy clients, mobile devices, mail delivery and rollback.
- **Measure:** assign an accountable owner and target date for each finding. Repeat observations and track changes, including what you could not test.

## A free place to start: PQ Ready

I built [PQ Ready](https://pq.akcin.net) as an open-source way to make this conversation measurable. Enter a domain and it checks observable public website, DNS and mail behavior, with optional checks for additional services. It shows the key exchange negotiated in a sample, certificate observations, suggested actions and a cryptographic bill of materials. You can also inspect the [source code](https://github.com/mhmtkcn/pq).

The revised schedule is the basis for the next update to the tool's deadlines and algorithm warnings. A readiness grade is not a certification: it cannot see internal VPN settings, every load-balanced backend, all possible client negotiations or your entire trust infrastructure. An unsuccessful test may mean the scanner lacks evidence, not necessarily that the target is insecure.

## The message for 2027

If you run an internet business, make cryptographic agility a product and procurement requirement. Ask whether you can change algorithms without replacing hardware, breaking customer applications or spending years on a redesign. If you manage a business, ask for evidence and ownership, not a presentation about quantum computing.

My recommendation is simple: inventory now, mitigate the most urgent risks, pilot interoperable standards, then expand in stages. The internet has changed its foundations before. The safest way through this transition is not panic, but disciplined engineering.

**Start with your own domain:** [pq.akcin.net](https://pq.akcin.net).

## Sources

1. [NSA · USG follow-up joint statement · 30 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
2. [NIST · Accelerating cryptographic algorithm transition timelines](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
3. [NIST · Cryptographic algorithm transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines)
4. [NIST · PQC standards](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved)
5. [PQ Ready · Open source](https://github.com/mhmtkcn/pq)
