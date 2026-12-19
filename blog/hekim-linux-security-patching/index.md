---
title: "Hekim: A Daily House Call for Every Linux Server"
author: Mehmet Akcin
language: en
published: 2026-12-10
updated: 2026-12-12
canonical: https://mehmet.akcin.net/blog/hekim-linux-security-patching/
---

# Hekim: A Daily House Call for Every Linux Server

A small open-source tool that reads the critical CVE feeds twice a day, patches your servers or just tells you what’s waiting, and speaks up when it needs a person. Post-quantum by default.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-10

## The short version

- **What it is.** Hekim is a small open-source program that keeps Linux servers patched against critical vulnerabilities. One binary, no dependencies, free.

- **What it does.** Twice a day it reads the critical CVE feeds, installs your distribution’s security updates and checks its own work.

- **Your choice per server.** Let it patch on its own, or have it only tell you what’s waiting. Then one command installs it. Out of the box, it only tells you.

- **When it needs a person,** you hear about it three ways: a notice when you log in, an email, and an SNMP trap to your monitoring system.

- **Post-quantum by default.** Every connection it makes uses ML-KEM or strong symmetric crypto, and it refuses anything weaker.

Most break-ins don’t need a clever new attack. They use a bug that was fixed weeks ago on a server nobody got around to updating. Patching is the least exciting job in operations, and it’s the one that quietly decides how bad your year is.

I wanted something that does the boring part every day without being asked, and that speaks up clearly when it can’t. I looked first, because I’d rather use a good tool than write a new one. The pieces exist: unattended-upgrades and dnf-automatic install updates on one distribution each, Vuls finds vulnerabilities but doesn’t fix them, and Foreman or Uyuni patch whole fleets if you’re willing to run another server and database. I couldn’t find one small program that does the whole loop on each host. So I wrote Hekim.

## Why the name

*Hekim* is Turkish for physician. The Ottoman palace kept a *hekimbaşı*, a chief physician whose job was to check on the household every day, not to wait for someone to fall ill. That’s the job here. It sits next to my other small tools, which are named the same way: Ferman, Peyk, Zamantp and Sancak.

## What happens at each visit

- **It reads the news.** Hekim pulls critical entries from [cve.now](https://cve.now), which merges the CVE List, NVD, GitHub, OSV, CISA’s exploited-vulnerabilities catalogue and EPSS. It also reads the CISA catalogue directly, as a second source. Then it checks which of those entries touch software installed on that server.

- **It treats, or it reports.** On a server set to patch, it installs the security updates your distribution has published, using whatever that server already has: apt, dnf, yum, zypper, apk or pacman. Fixes only ever come from your own repositories. On a server set to notify, it installs nothing.

- **It checks its work.** Anything still pending, anything you told it to leave alone, any critical bug your distribution hasn’t fixed yet, and any reboot that’s needed becomes an open item.

- **It tells you.** Open items show up in the login notice, in an email (only when the list changes, so twice a day doesn’t become spam), and in a trap your monitoring tool can alert on. When it’s all fixed, the notice goes away and you get one “all clear”.

## Patch it, or just tell me

Automatic patching is a trade-off. An update can restart a database at the wrong moment. So the choice is one line per server: `action = patch` or `action = notify`. The installer asks you when you set it up. On a notify server, whoever reads the notice runs `sudo hekim apply`, and it’s done.

My own rule: let it patch the machines you can rebuild in minutes, and keep a person in the loop on anything that holds state or carries traffic. The defaults lean careful, too. It installs security updates only, never reboots unless you allow it inside a window you choose, and keeps your configuration files.

## Update: safe by default (version 1.3)

A few hours after I published this, I changed the defaults. **Out of the box, Hekim now changes nothing.** It reads the feeds and tells you what it finds. Automatic patching, automatic reboots and the new mitigations are all off until you turn them on, and the installer makes you type “yes” before it patches on its own.

**Mitigations, for the gap before a fix exists.** When a bug is being exploited and your distribution has no fix yet, Hekim can change a setting, close a port to everyone but your own networks, stop a service, or run a command you wrote. It only uses rules a root user wrote on that server, never anything a feed says. It will never stop SSH, databases, DNS, routing or web servers, never firewall port 22, and never overwrite a file it didn’t create. Each change is undone automatically once the distribution ships the fix. There are [example rules](https://github.com/mhmtkcn/hekim/tree/main/packaging/mitigations.d.example) to start from.

**Fixes that exist upstream but not in your distribution yet.** Hekim shows the vendor’s advisory or patch link and CISA’s recommended action, but it still never downloads code from outside your package manager. If you add the vendor’s own repository, Hekim uses it like any other.

Hekim is free software, provided as is, without warranty of any kind. If you turn on anything automatic, you do it at your own risk. Please read the [disclaimer](https://github.com/mhmtkcn/hekim/blob/main/DISCLAIMER.md) first.

## Is it ready for quantum computers?

Yes, for everything Hekim controls, and it’s on by default. It only talks to the CVE feeds and to your mail server over TLS 1.3 with the hybrid X25519 + ML-KEM-768 key exchange, so traffic recorded today can’t be decrypted later. If a server can’t do that, Hekim refuses the connection and tells you, rather than quietly falling back. I checked both feeds with [PQ Ready](https://pq.akcin.net) first; both support it. SNMP traps go out as SNMPv3, signed with SHA-512 and encrypted with AES-256. Those are symmetric algorithms, which quantum computers don’t break.

Two things aren’t there yet, and neither is in Hekim’s hands. Servers still prove their identity with classical certificates until certificate authorities issue post-quantum ones. Your distribution still signs its packages with classical keys.

## Try it

```
git clone https://github.com/mhmtkcn/hekim
cd hekim && make && sudo make install
sudo hekim -dry-run run
```

The last line shows everything it would do and changes nothing. It’s BSD-licensed and lives at [github.com/mhmtkcn/hekim](https://github.com/mhmtkcn/hekim). I’ve tested it end to end on Ubuntu. If you run it on RHEL, SUSE, Alpine or Arch, I’d really like to hear how it goes. Open an issue, or find me on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Sources

1. [Hekim on GitHub](https://github.com/mhmtkcn/hekim)
2. [cve.now, a merged feed of CVE, NVD, GitHub, OSV, CISA KEV and EPSS data](https://cve.now)
3. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
4. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
5. [Vuls, an agentless vulnerability scanner](https://github.com/future-architect/vuls)
