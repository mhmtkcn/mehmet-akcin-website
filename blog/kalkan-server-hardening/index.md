---
title: "Kalkan, and the Toolbox I’ve Kept for Years"
author: Mehmet Akcin
language: en
published: 2026-12-12
updated: 2026-12-12
canonical: https://mehmet.akcin.net/blog/kalkan-server-hardening/
---

# Kalkan, and the Toolbox I’ve Kept for Years

I’m publishing the scripts and small tools I’ve run on my own servers for years. The newest is Kalkan, a careful hardening tool that checks SSH and the firewall, writes a plan, and changes nothing until you approve it from the console.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-12

## The short version

- **Why these tools exist.** For years I’ve kept a folder of scripts and small programs that I run on my own servers. I’m cleaning them up and publishing them, free and open source, so nobody else has to write them from scratch.

- **The newest one is Kalkan,** a careful hardening tool for Linux and BSD servers. It checks your SSH and firewall setup, writes out a plan, and changes nothing until you approve it from the console.

- **There are eight now,** each doing one job, and each named after something from Ottoman history. My [homepage](https://mehmet.akcin.net/) shows where each one sits on the path a request takes.

- **Kalkan is early.** Version 0.1 is experimental. Try it on a test machine before anything that matters.

Everyone who has run servers for a while has the folder. It’s the scripts you copy onto every new machine before you trust it. Mine has grown over many years of running networks and servers. Some of it is clever, most of it is boring, and every piece exists because something broke once.

A folder of scripts only helps the person who wrote it. Lately I’ve been turning mine into proper tools: one program each, documented, tested and licensed, so anyone can pick them up. Ferman and Peyk handle DNS, Zamantp keeps the time, Sancak announces the routes, Menzil draws the path, PQ Ready checks the lock, Hekim keeps servers patched, and Bekchi watches the home network. Kalkan is the newest.

## Why the name

*Kalkan* is Turkish for shield. A shield doesn’t win anything on its own. It takes the first blow so the person behind it can keep working. That’s the job: close the easy doors on a server before someone tries them.

## What it does

- **It looks.** `kalkan audit` reads the settings your SSH server is actually using, checks whether a firewall is active, and lists what needs your attention. It only reads, and it changes nothing.

- **It plans.** You pick a profile: balanced, strict, or your own settings in a small JSON file. Kalkan writes out exactly what it would change. If you give it the networks you manage servers from, the plan includes a firewall rule that lets only those networks reach SSH.

- **It changes things only when you’re at the console.** Applying needs root, an explicit approval, and your word that you have a console that doesn’t depend on SSH. Kalkan backs up the SSH configuration, checks the new one with `sshd` before writing it, and never restarts SSH for you. Rolling back is one command.

## Why it’s so careful

The quickest way to lose a server is to harden SSH from inside an SSH session. It’s a classic mistake, and a hardening tool that makes it easy is worse than none. So Kalkan is built around not locking you out. It leaves keyboard-interactive login alone, because that’s often how multi-factor authentication works. It keeps its settings in one clearly marked block at the top of the file, so you can see and remove them. And it says plainly what it doesn’t check, rather than handing you a score that looks more certain than it is.

The firewall rule is the same. It sits in its own table, leaves your existing rules alone, lasts until the next reboot, and only Kalkan’s own receipt lets it remove that table again.

## Is it ready for quantum computers?

Kalkan does no cryptography and makes no network connections, so there’s nothing in it for a quantum computer to break. What it doesn’t do yet is check whether your SSH server offers post-quantum key exchange, such as `mlkem768x25519-sha256` in recent OpenSSH releases. That’s the next check I’m adding.

## Try it

```
git clone https://github.com/mhmtkcn/kalkan
cd kalkan && go build -trimpath -o kalkan ./cmd/kalkan
sudo ./kalkan audit
```

The last line only reads. Kalkan targets Ubuntu, Debian, RHEL, Rocky Linux, AlmaLinux, FreeBSD and OpenBSD, and it’s Apache-2.0 licensed at [github.com/mhmtkcn/kalkan](https://github.com/mhmtkcn/kalkan). Version 0.1 is experimental and hasn’t been through a full test on every one of those systems yet, so please run it on a copy of a server first.

That’s the whole idea behind publishing these. If one of them saves you a weekend, it was worth it. If something breaks, or you have a script of your own that deserves to be a tool, open an issue or find me on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Sources

1. [Kalkan on GitHub](https://github.com/mhmtkcn/kalkan)
2. [OpenBSD manual: sshd_config, including Match blocks and authentication options](https://man.openbsd.org/sshd_config)
3. [nftables, the Linux packet filtering framework](https://netfilter.org/projects/nftables/)
4. [OpenBSD manual: pf.conf](https://man.openbsd.org/pf.conf)
5. [CIS Benchmarks, OS-specific hardening guidance](https://www.cisecurity.org/cis-benchmarks)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
