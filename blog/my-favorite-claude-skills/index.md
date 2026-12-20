---
title: "My Favorite Claude Skills as an Engineer and CEO"
author: Mehmet Akcin
language: en
published: 2026-12-20
updated: 2026-12-20
canonical: https://mehmet.akcin.net/blog/my-favorite-claude-skills/
---

# My Favorite Claude Skills as an Engineer and CEO

From choosing a city for a GPU cluster to checking a website before launch, here are five skills I’d put in Claude.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-20

Like many of you, I find myself switching between Claude, ChatGPT, Gemini and Grok. Sometimes several times a day. I enjoy using all four. Every few weeks something changes that makes me reconsider how I use them.

I’ve stopped trying to figure out which one is the best. I’m much more interested in figuring out how to get the best out of each one.

Earlier this month I wrote about [The 5 AI Skills I Use Every Week](https://mehmet.akcin.net/blog/ai-skills-i-use/). I wanted to go a little further and share my favorites for each platform. I’ll start with Claude.

## 1. Skill Creator

If you’re going to install only one skill, start here.

Whenever I find myself explaining the same thing to an AI assistant for the third time, I start wondering whether I should turn it into a skill. How I review a business proposal. How I want code reviewed. Even how I prefer my emails written.

[Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) helps turn those instructions into something reusable. After more than two decades in engineering, I find it amusing that I’m essentially writing documentation for my own brain.

## 2. My personal board of advisors

I built this one for myself. Running a company can be lonely. People around you may have perfectly valid reasons for seeing things differently, but you don’t always get to hear every perspective before making a decision.

So I created six virtual advisors, each with a different brief.

- Benjamin Graham challenges my financial assumptions.

- Mimar Sinan examines the engineering constraints.

- San Martín looks for opportunities to expand.

- Inca Garcilaso takes the customer’s side.

- Juscelino Kubitschek asks how we’ll get it done.

- Santander considers people, culture and trust.

I deliberately chose people from different periods, disciplines and parts of the world. They disagree with each other. Occasionally, they all disagree with me. Those are usually the conversations I find most interesting.

## 3. First principles

I spend a lot of time thinking about networks, data centers and increasingly AI inference. Almost every infrastructure discussion comes with assumptions someone made years ago and everyone else inherited.

> Where should we deploy our next GPU cluster in Latin America?

Before discussing cities, I want to understand where demand originates, what latency actually matters, how much power is available, what connectivity costs and who will pay for the capacity.

This skill makes me separate what I know from what I believe. One of my favorite instructions is surprisingly simple.

> If you can’t find evidence that something happened, tell me you couldn’t find the evidence. Don’t conclude that it never happened.

That distinction matters enormously when you’re running a business.

## 4. Web App Testing

I’ve been spending more time writing software again. Projects like [Piri](https://piri.akcin.net/) and [Menzil](https://miami.akcin.net/mtr/) have reminded me how much I enjoy building things. They’ve also reminded me how much I dislike discovering that something works perfectly on my computer and fails for someone else.

For anyone building a web app, I’d recommend looking at Anthropic’s [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) skill. It uses Playwright to interact with a local application. Here’s what I’d ask it to check before a release.

- Does navigation work on a smaller screen?

- What happens when an API takes 15 seconds to respond?

- Can someone use the application without a mouse?

- What happens when there’s no data to display?

- Does the browser’s back button behave as expected?

AI has made writing software considerably faster. I’m particularly interested in making testing just as fast.

## 5. Website Security Check

I’m slightly biased about this one because I built it.

I’ve been watching people build and publish websites in an afternoon. It’s fantastic. Someone with an idea can now have a working product before dinner. But who’s checking the security before they go live?

That question bothered me enough to build [Website Security Check](https://github.com/mhmtkcn/site-launch-check), a free, open-source skill. It helps review security headers, cookie settings, private pages and deployment practices.

I wanted it to explain how to fix an issue, what the change might break and how to verify that the fix worked. Telling someone they have a problem is the easy part.

I made it available for both Claude and OpenAI. The underlying header checker runs locally and requires no API keys. [Download the Claude skill (ZIP)](https://github.com/mhmtkcn/site-launch-check/raw/main/website-security-check-claude.zip)

## One thing I’d encourage everyone to do

Build at least one skill yourself.

Think about something you’ve spent ten or twenty years learning to do well. Something you can do almost instinctively today. Now try writing down exactly how you do it.

You’ll probably discover that you know considerably more than you thought and that some of your own assumptions deserve another look.

I started writing skills to teach an AI assistant how I think. In the process, I’ve learned quite a bit about how I think.

I’ll share my favorite ChatGPT skills next. In the meantime, if you’ve built a Claude skill you genuinely use every day, I’d love to hear about it on [X](https://x.com/mhmdatx) or [LinkedIn](https://www.linkedin.com/in/mehmet).

## Sources

1. [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
2. [Web App Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing)
3. [Website Security Check](https://github.com/mhmtkcn/site-launch-check)
