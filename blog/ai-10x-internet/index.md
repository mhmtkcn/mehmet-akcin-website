---
title: "If AI Accelerates 10x, What Happens to the Internet?"
author: Mehmet Akcin
language: en
published: 2026-12-19
updated: 2026-12-19
canonical: https://mehmet.akcin.net/blog/ai-10x-internet/
---

# If AI Accelerates 10x, What Happens to the Internet?

What changes for networks and data centers when the next customer is an AI agent? Ten reflections from more than two decades of building Internet infrastructure.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-19

Give me a map of a proposed data center and tell me it has two fiber providers. My first question is usually, “Do they cross the same bridge?”

I thought about that bridge while reading Elad Gil’s [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001). A model can improve in a matter of weeks. A second fiber route can take years. If Elad is even close to right about the pace of AI, I wonder how often the two will get out of sync.

I’ve spent more than two decades working on DNS, anycast, content delivery and global networks. Here are ten things I’m thinking about going into 2027.

## 1. What happens to rush hour when your customers never sleep?

For much of my career, you could learn a lot about a city from its traffic graph. People got home, watched a match, played a game and went to bed.

Now imagine millions of agents researching, writing software, calling APIs and checking each other’s work overnight. Some jobs could run when capacity is cheap. Others might all start at the same time because somebody picked midnight as the default.

I’d like to know what happens to the peak hour. That’s the hour we have to engineer for.

## 2. Where should inference run?

A model can train thousands of kilometers from the people who will eventually use it. Try having a conversation with a voice assistant that pauses a little too long after every sentence. Suddenly you care a great deal about where the computation happens.

We faced a version of this problem in content delivery. We moved popular content closer to users. A cached video can sit on a disk until someone asks for it. An inference request needs compute available when it arrives.

I expect a mix of large facilities and smaller regional deployments. Before putting a GPU closer to a user, I’d measure how much of the wait comes from the network, how much from the queue and how much from the model itself.

## 3. Two providers can share a single point of failure

Back to that bridge. Two carriers can sell you separate circuits and still use the same conduit. A single cut can take out both. Even buildings hundreds of kilometers apart can share a critical stretch of fiber.

I want to see the actual routes, the cable landing stations, the exchanges, the networks I can peer with and the capacity available if one path disappears. I’d ask those questions before signing for the land.

## 4. The next data center markets may surprise us

Power, cooling, land and the time it takes to energize a site can change where it makes sense to build. I see opportunities in Latin America, the Middle East, Africa and Central Asia.

Cheap electricity gets my attention. What matters next is when the utility can deliver it, who can operate the facility, how predictable the rules are and which networks can reach it.

Every country has a choice to make. Which part of the AI economy can it supply particularly well?

## 5. Your next customer may never visit your website

Imagine a developer asking an agent to do this.

> Deploy my application in five countries. Keep latency low, survive the loss of one location and stay under $10,000 a month.

Can the agent find your inventory, compare latency, calculate bandwidth charges and provision a server within an approved budget? Can it remove the server and verify that billing stopped?

We’ve spent decades making websites easy for people to browse and search engines to index. I’d now give an agent the documentation and watch where it gets stuck.

## 6. I’d start with the first minutes of an outage

A single fiber cut can produce hundreds of alarms, route changes and customer reports. A useful assistant could line up the timestamps, compare the affected paths with previous incidents and show the engineer the evidence for its best explanation.

I’d test it on incidents we’ve already solved. Hide the final report. Give it only what the engineer knew in the first few minutes. How often does it get the cause right? More importantly, when it gets it wrong, how convincing does it sound?

I’d want answers before letting it change a live network.

## 7. Who gave the agent permission?

It’s becoming easier to produce software faster than we can review and maintain it. Agents add another question for whoever gets the call at 3 a.m.

If a route changed, I want to know which identity made the change, who authorized it, what information it used and how to revoke access. I also want a record I can reconstruct after the incident.

## 8. Experience changes the questions you ask

I’ve been spending more time writing code, testing models and contributing to open source. I’d forgotten how much I enjoy it.

AI can produce a lot of code in an afternoon. An engineer who has lived through a routing incident knows which failure to simulate. A data center operator knows which date in a feasibility study to challenge. An entrepreneur knows that a technically impressive product can still be a terrible business.

Some of the most interesting AI founders of the next decade may already have 20 or 30 years of experience in another industry.

## 9. I’m getting comfortable being a beginner again

One observation in Elad’s essay stuck with me. People who use AI every day can develop a very different sense of what’s possible from people who try it occasionally.

When a model fails at a task, I want to keep a copy of the test. A few months later, I can try it again.

My plan for 2027 is simple. Build something every week. Test it with real users. Contribute to open source. Spend more time understanding the problem and stop experiments sooner when the evidence says they aren’t working.

## 10. Software and construction run on different clocks

A team can ship a new model while a data center developer is still waiting for a transformer. Laying a submarine cable, building a transmission line or bringing a large campus online can take years.

That timing gap is where I expect some of the most interesting engineering work to happen. Which workloads can move? Where is there spare capacity today? Which physical constraint is worth fixing first?

## What keeps me curious

From the expansion of the DNS root system through anycast to content delivery and cloud computing, I’ve seen each generation create demand for infrastructure that was hard to justify a few years earlier.

Some of what we build for AI will sit idle. Some of the places we overlook today will turn out to be exactly where we needed capacity.

After more than two decades in this industry, I’m waking up early to write code and try things I couldn’t do a few months ago. That alone tells me something important is happening.

**The Internet made information globally accessible. AI has the potential to do the same for intelligence.**

And somewhere, someone still has to find a second way across the river.

*Thank you to Elad Gil for writing [AI 10X acceleration in 2027](https://x.com/eladgil/status/2133665154470683001) and inspiring these reflections.*

## Sources

1. [Elad Gil, “AI 10X acceleration in 2027”](https://x.com/eladgil/status/2133665154470683001)
