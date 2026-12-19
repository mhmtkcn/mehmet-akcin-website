---
title: "Nabız: Taking a Server’s Pulse"
author: Mehmet Akcin
language: en
published: 2026-12-13
updated: 2026-12-13
canonical: https://mehmet.akcin.net/blog/nabiz-linux-health-watchdog/
---

# Nabız: Taking a Server’s Pulse

Hekim keeps my servers patched. Nabız is the nurse who checks the pulse: a small watchdog that watches CPU, memory, disks, bandwidth and services, and tells you on Slack when something is wrong, and when it’s fine again.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-13

## The short version

- **What it is.** Nabız is a small open-source watchdog for Linux servers. One Go binary, standard library only, no central server, no telemetry.

- **What it watches.** CPU, memory, swap, disk space and inodes, bandwidth, systemd services, pressure stalls, missing mounts and network errors. Optional SMART/NVMe, NVIDIA GPU, temperature and ECC checks.

- **How it tells you.** Slack, JSON webhooks, email and SNMPv3 informs in v0.3; separate queues, Teams and optional SNMPv3 traps in the v0.4 development branch. An independent HTTPS heartbeat can reveal a missing host.

- **Calm by design.** Utilization warnings wait for three consecutive readings by default; critical readings are immediate. Recovery requires a lower reading.

- **Post-quantum alerts.** HTTPS and implicit-TLS email offer hybrid ML-KEM over TLS 1.3. Strict mode requires it; classical SNMPv3 is explicitly opt-in and rejected in strict mode.

Every outage I remember started quietly. A disk filling up over a weekend, a log that grew a little faster than usual, a service that died at 3 a.m. and nobody noticed until customers did. The machine knew. It just had no way to tell anyone.

The big monitoring systems solve this well, and if you already run Zabbix, Nagios or Prometheus, keep running them. But they all need a central server, and the small boxes, the lab machines and the one-off VMs often never get added. I wanted something I could drop onto any Linux server in a minute, that watches its own vital signs and speaks up in a channel I already read. Nothing to host, nothing phoning home. So I wrote Nabız.

## Why the name

*Nabız* is Turkish for pulse. It’s the first thing a doctor checks, before any test or scan, because it tells you in a few seconds whether something is badly wrong. Hekim, the physician, already keeps my servers patched. Nabız is the hand on the wrist. It joins the rest of the family: Ferman, Peyk, Zamantp, Sancak, Hekim and Kalkan.

One bad hour on one disk. A single spike doesn’t page you: it takes three readings in a row above 80% to raise a warning. Crossing 95% is critical at once. The all-clear waits until the reading drops under 75%, so a value bouncing around the line doesn’t flood the channel.

## How it decides something is wrong

The hard part of monitoring isn’t measuring. It’s deciding when to bother a person. Page too often and people mute the channel; page too late and it doesn’t matter. Nabız uses three numbers, all of them in the config:

- **Warning at 80%**, but only after three readings in a row. A backup job that pins the CPU for one minute is not news.

- **Critical at 95%**, right away. A disk at 96% doesn’t need a second opinion.

- **Recovered under 75%.** The gap between 75 and 80 is deliberate. Without it, a value hovering at 80% would send “warning, recovered, warning, recovered” all afternoon.

While something stays wrong, you get one reminder an hour, not one a minute. If a measurement itself fails, say a disk it can’t read, that counts as a fault, never as healthy. Silence should mean fine, not “couldn’t check”.

# ops-alerts

**WARNING · disk / on edge-mia-01**`disk / 86% used (3 readings ≥ 80%)`10:07

**CRITICAL · disk / on edge-mia-01**`disk / 96% used`10:09

**REMINDER · still critical**`disk / 95% used, 1h since first alert`11:09

**RECOVERED · disk / on edge-mia-01**`disk / 73% used`11:24

What the channel looks like (illustrative). One message when it starts, one if it gets worse, a reminder every hour while it lasts, one when it’s over.

## Two ways to run it

`nabiz check` takes two readings about a second apart, prints what it found and exits. It sends nothing and changes nothing, so it’s safe to try on any machine. `nabiz watch` is the long-running version: it runs as an unprivileged systemd service, writes every change of state to the journal, and sends the alerts.

You tell it what matters on that box: which disks, which network links and how fast they are, which services. By default it only watches the root filesystem. For example, `"interfaces_mbps": {"eth0": 10000}` watches both directions of a 10 Gbps link, and `"services": ["nginx.service"]` watches nginx.

## The one thing it can fix, and why it’s off

The long-running watchdog is unprivileged and never deletes files. A separate, optional root-only systemd timer can vacuum archived systemd journals older than 14 days, at most hourly, only when the journal filesystem is confirmed critical. It rechecks usage and reports the result. No arbitrary file deletion, service restarts or reboots.

The helper is disabled by default and starts in dry-run mode. Check audit-log retention requirements and test in a disposable VM before enabling real cleanup.

## Is it ready for quantum computers?

HTTPS and implicit-TLS SMTP are designed for post-quantum key exchange, not fully quantum-resistant authentication. Nabız offers three hybrid groups: X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024. TLS 1.3 and certificate verification are required. SNMPv3 uses classical cryptography and needs explicit opt-in; strict mode rejects it.

`preferred`default

Offers hybrid ML-KEM first. If the webhook can’t do it, falls back to classical TLS 1.3 and warns you locally.

Hybrid when possibleNever below TLS 1.3

`strict`safest

Offers only the three hybrid groups. If the handshake isn’t hybrid, it stops before a single byte of the alert leaves.

Hybrid or nothingAlert stays queued and retries

`compatible`quietest

Still offers hybrids, but accepts classical TLS 1.3 without a warning. For endpoints you can’t change.

Hybrid when possibleNo warning on fallback

The three `pq_mode` settings. All of them require TLS 1.3, verify the certificate and hostname, and refuse redirects and proxies.

You can check your own endpoint with `nabiz pq`. It does a real handshake, sends nothing, and reports the key exchange it actually got, separately from the certificate’s algorithms. Two things aren’t post-quantum yet: certificate signatures, until certificate authorities issue post-quantum ones, and whatever happens after your webhook provider decrypts the message. Hybrid key exchange protects the trip, not the destination.

## What’s not there yet

The v0.3 development code on main now includes disk and inode exhaustion forecasts, Linux pressure metrics, NIC errors and drops, hardware checks, bounded directory growth diagnostics, Prometheus textfile output, SMTP and SNMPv3 informs. An external HTTPS heartbeat receiver must alert on missed pings. Hardware checks depend on the operating system, permissions and optional tools.

The v0.4 notification upgrade has passed CI and is available in [pull request #2](https://github.com/mhmtkcn/nabiz/pull/2): independent persistent queues, severity routing, Teams Adaptive Cards, optional SNMPv3 traps, a configurable MIB and `nabiz notify test` / `nabiz notify status`. A failed Slack delivery should not hold up an SNMP alert to the NOC.

Both versions remain experimental. Real hardware, live notification endpoints, rendered MIB interoperability and destructive remediation need production-like testing. HTTP service checks are still planned. Keep independent monitoring for host failures.

## Try it

```
git clone https://github.com/mhmtkcn/nabiz
cd nabiz && CGO_ENABLED=0 go build -trimpath -o nabiz ./cmd/nabiz
./nabiz check
```

It needs Go 1.27.5 or newer to build. It’s Apache-licensed and lives at [github.com/mhmtkcn/nabiz](https://github.com/mhmtkcn/nabiz). If you run it on your servers, I’d like to hear what it caught. Open an issue, or find me on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Sources

1. [Nabız on GitHub](https://github.com/mhmtkcn/nabiz)
2. [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
3. [IETF draft: hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/)
4. [systemd journalctl manual, including --vacuum-time](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
5. [Hekim, the patching tool Nabız sits next to](https://github.com/mhmtkcn/hekim)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
