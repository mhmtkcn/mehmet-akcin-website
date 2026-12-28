---
title: "AI Can Write Code. It Cannot Own the Consequences."
author: Mehmet Akcin
language: en
published: 2026-12-28
updated: 2026-12-28
canonical: https://mehmet.akcin.net/blog/ai-engineering-accountability/
---

# AI Can Write Code. It Cannot Own the Consequences.

What a real routing interoperability test taught me about engineering judgment, evidence and responsibility in the AI era.

By [Mehmet Akcin](https://mehmet.akcin.net/), 2026-12-28

Over the past few weeks, I’ve been using AI to accelerate my open-source software development. The biggest lesson hasn’t been how much code AI can write. It’s how important engineering judgment becomes when writing code is no longer the bottleneck.

I started my career in engineering and eventually became a CEO. Spending more time building software again has reminded me of something I learned a long time ago: the Internet doesn’t care how impressive your implementation looks. It cares whether it works when something goes wrong.

## Fifteen pull requests, and one more interesting test

In a recent AI-assisted maintenance sweep, we inventoried 44 repositories under my GitHub account, including forks. Fifteen security and hardening pull requests were merged. That’s a count of changes, not a count of distinct vulnerabilities or a claim that every repository is now secure.

One of the most interesting pieces of work was a separate interoperability test for [Sancak](https://github.com/mhmtkcn/sancak), my open-source routing software. I wanted more than a unit test telling me that a function returned the expected value. I wanted to know whether a real BIRD router could establish an authenticated IPv6 BGP session, learn the advertised prefix and next hop, and detect a failure through BFD before the BGP hold timer expired. Then I wanted to see the session recover.

The initial lab test failed. The expected failure-detection log appeared at the polling deadline. We corrected the test’s polling window, keeping it well below the hold timer, and ran the whole failure-and-recovery check again. The isolated BIRD lab, Go tests, race checks, vet and dependency audit passed before the [pull request was merged](https://github.com/mhmtkcn/sancak/pull/12). This was a disposable CI environment, not a production routing validation.

I find that example more valuable than a hundred green unit tests if none of them exercises the actual behavior that matters.

## What I want from AI-assisted engineering

There are four questions I increasingly ask before accepting a change:

- **What are we fixing?** Describe a real problem and the behavior we expect after the change, before writing a patch.

- **What could break?** Understand the dependencies, the failure modes and the scope of the change. Make the smallest correction that solves the problem.

- **How do we know it works?** Look at the test evidence for the exact revision being merged. Where practical, exercise real components and the failure path, not just the happy path.

- **Who owns the consequences?** Respect the maintainer’s contribution rules, disclose assistance where required and be prepared to maintain, revert or repair the change.

Sometimes the right outcome is not a merge. If a dependency does not yet have a published fix or an essential platform test hasn’t completed, I would rather keep the pull request open than pretend the work is finished. A green CI run, by itself, is not a certification of production readiness.

## From engineering to leadership

I think this applies to the way we run companies, too. AI reduces the cost of producing a proposal, an analysis, a change to a system or a decision memo. It does not remove the need to understand the assumptions, challenge the evidence or assign clear ownership.

For an infrastructure company, the cost of a wrong decision often shows up somewhere else: a customer who cannot connect, an engineer on call at three in the morning or a network that takes longer to recover than it should.

I want us to use AI aggressively where it makes us better. But I also want the people accountable for the systems to have more time to think, not less.

My goal for 2027 isn’t to produce the most code. It’s to build useful things, make them more reliable and earn the trust of the people who depend on them.

AI can write code. The responsibility for what we ship is still ours.

## Sources

1. [Sancak](https://github.com/mhmtkcn/sancak)
2. [BIRD interoperability lab and CI evidence](https://github.com/mhmtkcn/sancak/pull/12)
