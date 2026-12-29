---
title: "Why Is SSH on Port 22? The Stories Behind the Internet’s Port Numbers"
author: Mehmet Akcin
language: en
published: 2026-12-29
updated: 2026-12-29
canonical: https://mehmet.akcin.net/blog/why-ssh-is-port-22/
---

# Why Is SSH on Port 22? The Stories Behind the Internet’s Port Numbers

SSH asked for 22 by email. The web started on somebody’s parents’ phone number. BGP began on napkins. Here’s how the internet’s best-known ports got their numbers.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-29

In July 1995 a Finnish programmer named Tatu Ylonen needed a number. He had written a program to replace Telnet and FTP, and he was about to release it. Telnet lived on port 23. FTP lived on port 21. He [emailed IANA](https://ssh.com/ssh/port) and asked for 22.

Going by the email headers, he had his answer in just under 14 hours. There was no committee or fee. Joyce Reynolds wrote back that 22 was his.

An IP address gets a packet to the right machine. The port number tells that machine which program should get it. We type these numbers into firewalls every week, and most of us never ask who picked them. I went back to the old lists to find out. Some numbers have a wonderful story. For others the reason was never written down, and I’ll say so.

## First, there was a czar

In May 1972 Jon Postel, then at UCLA, [proposed](https://www.rfc-editor.org/rfc/rfc349.txt) that somebody keep an official list of socket numbers, the ancestors of today’s ports. He called the job "czar" and volunteered with two words and a question mark: "me ?"

By December the list opened by calling him ["the czar of socket numbers"](https://datatracker.ietf.org/doc/rfc433/). Telnet was 1. File transfer was 3. Remote job entry was 5, echo 7, discard 9.

Notice that they’re all odd. Connections on the early ARPANET ran in one direction only, so a conversation needed [two of them, on a pair of neighboring numbers](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html). TCP connections go both ways, so the second number was no longer needed. The gaps stayed.

## 21: FTP

FTP began on 3. When the protocol was redesigned, both versions had to live side by side, so the new one got its own number. A [1977 list](https://www.rfc-editor.org/rfc/rfc739.txt) has "Old File Transfer" on 3 and "New File Transfer" on 21. The old one died and nobody moved the new one back.

## 23: Telnet

Telnet has the same history. "Old Telnet" was 1, the first number on the list. "New Telnet" was 23. If you’ve ever wondered why the oldest login protocol on the internet doesn’t have the lowest number, it used to.

## 25: Email

Email had a different port first. In 1980 the Mail Transfer Protocol was [assigned 57](https://www.rfc-editor.org/rfc/rfc772.txt). A year later Postel published its simpler replacement, SMTP, [on port 25](https://www.rfc-editor.org/rfc/rfc788.txt). That number was secondhand too. In 1977 it belonged to something called the Distributed Programming System.

By 1983, 57 was listed for ["any private terminal access"](https://www.rfc-editor.org/rfc/rfc870.txt), and email has been on 25 ever since.

## 53: DNS

This is the one I’ve spent the most time with. The [October 1983 list](https://www.rfc-editor.org/rfc/rfc870.txt) already shows 53 as the Domain Name Server. Paul Mockapetris’s [DNS specification](https://www.rfc-editor.org/rfc/rfc883.txt) is dated November 1983, so the port made it into print a month before the protocol did.

An older name service was sitting on 42. I haven’t found a note explaining why DNS got 53.

## 123: Time

In 1983 everything from 109 to 123 was unassigned, and a simpler time service was on 37. Two years later David Mills published [NTP on 123](https://www.rfc-editor.org/rfc/rfc958.txt).

In Britain you dial 123 for the speaking clock. I’d love that to be the reason, but I found nothing from Mills that says so.

## 110 and 143: Reading your email

POP2 had 109. When Marshall Rose wrote [POP3](https://www.rfc-editor.org/rfc/rfc1081.html) in 1988, it went next door to 110. IMAP was on 143 by the [1990 list](https://www.rfc-editor.org/rfc/rfc1060.txt). If you set up an email client in the nineties, you probably still know both by heart.

## 179: BGP

In 1989 Kirk Lougheed and Len Bosack of Cisco sat down with Yakov Rekhter of IBM in a cafeteria at an IETF meeting. They sketched a new routing protocol [on napkins](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html), in one afternoon. The napkins ended up in a landfill, though Cisco kept photocopies.

The [spec came out that June](https://datatracker.ietf.org/doc/html/rfc1105/) with TCP port 179 in it. We know what they had for paper but not why they got 179. The networks that make up the internet still tell each other what they can reach over that port.

## 80: The web

The web’s first port was 2784. [According to Jeremy Keith](https://adactio.medium.com/2f2e2224eace), those were the last four digits of Tim Berners-Lee’s parents’ phone number. Early CERN code still had a line telling the browser to try the old port if nothing answered on 80.

Why 80? In the [March 1990 list](https://www.rfc-editor.org/rfc/rfc1060.txt), 79 is taken by Finger, 81 by a name server, and 80 isn’t there at all. It was free, and it’s easier to remember than somebody else’s parents’ phone number.

## 443: The secure web

HTTPS shows up in the [October 1994 list](https://www.rfc-editor.org/rfc/rfc1700.txt) next to the name Kipp Hickman and an address at mcom.com. That was Mosaic Communications, the company we came to know as Netscape. Hickman was working on SSL.

The popular guess is that 443 was simply the next number available. I couldn’t confirm it. Today it’s probably the port your browser used to load this page.

## 22: SSH

Back to Tatu. He was already using 22 in his beta. It was empty, it sat between the two protocols he wanted to replace, and he thought a number like that might give the software some "aura of credibility."

He also admitted that he found writing to Postel scary. This was the man behind the core internet RFCs. He sent the email anyway, and two days later SSH 1.0 was out.

## 465 and 587: The port that came back

Port 465 was registered for encrypted email in the nineties. Then the registration was revoked, and the number went to an unrelated Cisco protocol. Everyone was supposed to send mail through 587 and switch on encryption after connecting.

A lot of mail software never got the message and kept using 465. In 2018 the IETF gave in. [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) made 465 official again and called the double registration a "wart."

## 666: Doom

Look up 666 in the [official IANA registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666) and you’ll find "doom Id Software." It shares the number with an older service called mdqs. The registry doesn’t give a reason. I don’t think it needs to.

## 8080: The spare

On Unix, ports below 1024 belonged to the administrator. If you wanted to try a web server without root, you needed a higher number. The [CERN server manual](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts) suggested a few, including 8080 and the old 2784. 8080 looks like 80 written twice, and that’s the one that stuck.

## 5353: DNS for your living room

When your laptop finds a printer without anyone configuring it, it’s often using multicast DNS on 5353, which is 53 twice. The authors, both at Apple, [explained why they didn’t use 53](https://www.rfc-editor.org/rfc/rfc6762.txt). Some VPN software sends all port 53 traffic to a remote server, and your printer isn’t there.

## 6379: Redis

On a phone keypad, 6379 spells MERZ, after Alessia Merz, an Italian showgirl. Redis creator Salvatore Sanfilippo has [explained](https://news.ycombinator.com/item?id=35893871) that people read it as an insult and got it wrong. He and a friend liked how lightly she answered questions on TV, and it reminded them of programming for fun.

## Try it yourself

I later worked at ICANN, which runs IANA, so I have a soft spot for these lists. For years this one was looked after by two people, Jon Postel and Joyce Reynolds, who answered their email.

If you’re on a Mac or Linux, open a terminal and type `less /etc/services`. Most of these numbers are in there. If you know why BGP got 179 or DNS got 53, and you can show me where it’s written down, please tell me. I’ll add it here.

## Sources

1. [RFC 349 · Proposed Standard Socket Numbers · 1972](https://www.rfc-editor.org/rfc/rfc349.txt)
2. [RFC 433 · Socket Number List · 1972](https://datatracker.ietf.org/doc/rfc433/)
3. [RFC 739 · Assigned Numbers · 1977](https://www.rfc-editor.org/rfc/rfc739.txt)
4. [J. B. Crawford · NCP, FTP](https://computer.rip/2020-05-20-file-transfer-pseudoprotocol.html)
5. [RFC 772 · Mail Transfer Protocol · 1980](https://www.rfc-editor.org/rfc/rfc772.txt)
6. [RFC 788 · SMTP · 1981](https://www.rfc-editor.org/rfc/rfc788.txt)
7. [RFC 870 · Assigned Numbers · 1983](https://www.rfc-editor.org/rfc/rfc870.txt)
8. [RFC 883 · Domain Names · 1983](https://www.rfc-editor.org/rfc/rfc883.txt)
9. [RFC 958 · NTP · 1985](https://www.rfc-editor.org/rfc/rfc958.txt)
10. [RFC 1081 · POP3 · 1988](https://www.rfc-editor.org/rfc/rfc1081.html)
11. [RFC 1060 · Assigned Numbers · 1990](https://www.rfc-editor.org/rfc/rfc1060.txt)
12. [Cisco · The Two-Napkin Protocol](https://weare.cisco.com/c/r/weare/amazing-stories/amazing-things/two-napkin.html)
13. [RFC 1105 · BGP · 1989](https://datatracker.ietf.org/doc/html/rfc1105/)
14. [Jeremy Keith · 2784](https://adactio.medium.com/2f2e2224eace)
15. [RFC 1700 · Assigned Numbers · 1994](https://www.rfc-editor.org/rfc/rfc1700.txt)
16. [Tatu Ylonen · SSH Port](https://ssh.com/ssh/port)
17. [RFC 8314 · 465, 587 · 2018](https://www.rfc-editor.org/rfc/rfc8314.html)
18. [IANA · 666](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=666)
19. [W3C · CERN httpd · Privileged Ports](https://www.w3.org/Daemon/User/Installation/PrivilegedPorts)
20. [RFC 6762 · Multicast DNS · 2013](https://www.rfc-editor.org/rfc/rfc6762.txt)
21. [Salvatore Sanfilippo (antirez) · Hacker News · MERZ](https://news.ycombinator.com/item?id=35893871)
