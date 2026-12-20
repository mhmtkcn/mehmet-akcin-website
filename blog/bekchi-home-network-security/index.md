---
title: "From Bekchi to DeviceHawk"
author: Mehmet Akcin
language: en
published: 2026-12-11
updated: 2026-12-20
canonical: https://mehmet.akcin.net/blog/bekchi-home-network-security/
---

# From Bekchi to DeviceHawk

Formerly Bekchi. The original Mac build is retired. DeviceHawk is in private testing for Apple silicon Macs running macOS 13 or later.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-11

Is that unfamiliar device your TV, a printer or a phone? DeviceHawk shows you what responded on your home network. Give it a name you’ll recognize and save the model and software version right on your Mac.

[Visit devicehawk.app](https://devicehawk.app/)

[Try the interactive demo](https://devicehawk.app/#demo). Explore a home with 24 devices and see which three need attention. The demo uses sample data, so you can try it without scanning your Wi-Fi.

## See how it works

- **Choose a device**. Open a device in the dashboard and compare its model with the one in your TV’s settings.
- **Give it a name**. When you’re sure it’s yours, choose Identify device. Save a name like “Living room TV.”
- **Save its version**. Find the exact software version in the TV settings. Type it into DeviceHawk and save the manufacturer’s HTTPS page if you use one.
- **Check again**. Choose Scan Now to create a new report. If a notice may apply, compare it with the model and version before updating.

Your saved list and scan history stay on your Mac. The app downloads public advisories separately, without sending your device list. It doesn’t require an account.

DeviceHawk compares available details with recent and modified records from the National Vulnerability Database and known exploited vulnerabilities from CISA. Some devices don’t share enough information. An empty report doesn’t guarantee everything is safe.

Archived notes on Bekchi 0.25.0 (retired)

## The short version

- **What it is.** Bekchi is a free Mac app that checks every device on your home network, from TVs and cameras to smart plugs, speakers and the fridge, and tells you in plain words what’s unsafe and how to fix it.

- **What it looks for.** Bugs attackers are using right now, risky open doors like Telnet or Android debugging, factory passwords if you ask it to, firmware updates that are waiting, and TVs that report what you watch.

- **How it knows.** Where a device will say, it reads the exact model and firmware version, then checks the official vulnerability records at that version. That keeps the false alarms down.

- **Results stay on your Mac.** No account, no cloud, nothing to sign up for.

- **Free, but not open source.** Unlike my other tools, this one is closed source for now, while I work toward a proper App Store release.

A typical home now has dozens of things connected to Wi-Fi. Most of them got set up once and never updated again. The camera over the garage still has the password it shipped with, the TV is quietly sending what you watch to an advertising company, and the router may have a bug that’s already being used in attacks. All of it sits on the same network as your laptop and your kids’ iPads. You can’t see any of it.

I wanted something that looks every day and tells me, the way I’d want a security engineer to tell me: which device, what’s wrong, how bad, and the exact setting to change. I looked first. Fing is good at listing devices, and a few newer apps add a security score. None of the ones I looked at say they check a device’s actual firmware against the bugs being exploited this week, and none mention post-quantum readiness. So I built Bekchi.

## Why the name

*Bekçi* is Turkish for the night watchman. In Ottoman towns, and in Turkish neighbourhoods to this day, the *bekçi* walks the streets after dark so everyone else can sleep. He doesn’t fix your door. He tells you it’s open. That’s the job.

## What it checks

- **Who’s on your network.** It sweeps the network and listens for the names devices announce about themselves, then looks up each maker.

- **Exactly what each device is.** Many devices will tell you their model and firmware if you ask politely: Roku, Chromecast, Sonos, Philips Hue, Samsung and Sony TVs, Apple TV, Shelly and Kasa plugs, network printers, and every eero node among them. Bekchi only reads. It never logs in or changes anything.

- **Known bugs at that exact version.** It checks NIST’s vulnerability database, the official CVE records, the EU’s vulnerability database, and the US and EU lists of bugs being exploited right now. When a bug was fixed before the firmware you’re running, Bekchi hides it instead of scaring you.

- **Open doors.** Telnet, Android debugging, camera streams without a password, admin pages over plain HTTP, ports your router opened to the internet without asking.

- **Privacy.** Optionally, which companies each device talks to, including the services smart TVs use to report what’s on screen, with the setting that turns it off.

The dashboard opens in your browser, ranks what needs attention, and shows the fix for each item. Tick things off in the fix-it checklist as you go, and the next scan confirms each one really is fixed. One click gives you a home security report you can print or save as a PDF. It also checks your Wi-Fi settings and your Matter and Thread smart-home devices.

## What it can’t do

A network scan only sees what a device shows the network. Plenty of appliances publish no vulnerability data at all, so a clean result means nothing known, not nothing wrong. Firmware updates are still the best defence. This is also an early version. I’ve tested it on my own home network, and I expect to fix things as more homes run it.

## Is it ready for quantum computers?

For the connections Bekchi makes itself, yes, and it’s on by default. When it looks up your device models, it only accepts TLS 1.3 with the hybrid X25519 + ML-KEM-768 key exchange, so what it sends can’t be recorded today and decrypted later. If a database can’t do that, Bekchi says so and you decide. It also checks every device on your network and tells you which ones still use classical encryption.

Updates are signed with ML-DSA-65, the post-quantum signature standard (FIPS 204). The app only installs a release signed with Bekchi’s own key, so a tampered download on this site would be refused. One thing isn’t there yet: the app isn’t signed by Apple until I set up the developer account.

## Install it

There’s nothing else to install: Bekchi carries its own Python.

- Unzip the download and drag **Bekchi** into Applications.

- The first time you open it, macOS will block it because it isn’t signed yet. Go to System Settings › Privacy & Security and click **Open Anyway**. If macOS then asks about *python3.13*, approve it the same way: it’s Bekchi’s built-in Python.

- Click **Allow** when macOS asks about devices on your local network, then **Scan now**.

Updates come to you. Every time you open Bekchi, after every scan and at login, it checks this site for a new version. When there is one, the dashboard shows **Update now**: one click downloads it, checks its checksum, swaps it in place and reopens the app. No trip to the website, no files to delete. If you’d rather it install updates by itself, run `bekchi config --auto-update on`.

## What’s new

**0.25.0** (December 12, 2026)

- **No more Terminal.** Rename a device, mark it as checked, or hide a vulnerability that doesn’t apply, right from the device panel.

- **Settings in the app.** Turn on daily scans, new-device alerts and automatic updates with a tick.

- **A friendlier first run.** The first scan shows what it’s doing and why macOS asks about your local network. If a scan fails, you get one plain sentence and a Scan again button.

**0.24.0** (December 11, 2026)

- **Post-quantum signed updates.** Every release is signed with ML-DSA-65 (FIPS 204), and Bekchi refuses any update that isn’t signed with its own key.

- **Fix-it checklist.** Tick things off as you fix them. The next scan confirms each one, or tells you it’s still there.

- **Home security report.** One click gives you a clean report to print or save as a PDF.

- **More devices tell their version.** Kasa plugs, Sony TVs and network printers now report their exact model and firmware, and Bekchi shows when eero has a firmware update waiting for each node.

**0.23.1**

- Fixed a crash in `bekchi update` on Macs that also had a developer copy of the code.

Bekchi is free to use on networks you own or are allowed to test. It’s provided as is, without warranty, and the full terms are in the [license](https://mehmet.akcin.net/bekchi/License.txt). I’d really like to hear what it finds on your network, and what it gets wrong. Find me on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Sources

1. [CISA, Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
2. [NIST, National Vulnerability Database](https://nvd.nist.gov)
3. [CVE Program, official CVE records](https://www.cve.org)
4. [ENISA, European Vulnerability Database](https://euvd.enisa.europa.eu)
5. [FIRST, Exploit Prediction Scoring System (EPSS)](https://www.first.org/epss/)
6. [PQ Ready, a post-quantum readiness checker](https://pq.akcin.net)
