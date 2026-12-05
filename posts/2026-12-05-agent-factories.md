---
title: Things I've learned while designing Agent Factories
date: 2026-12-05
tags:
  - agents
  - llms
  - software development
  - testing
excerpt: "Lessons from building Agent Factories: make verification easy, lower risk first, write things down, and add deterministic checks."
---

I've been spending time on different iterations of Agent Factories over the last year. Gastown got the wheels turning on what that could look like, and I've tried a few versions of my own ideas. Here are some things I think have been important to learn and remember while designing them.

1. **Self-verification is hard, maybe impossible.** Make it incredibly easy for your projects to test themselves. They should have eyes, hands, and ears to observe the system at multiple layers and determine whether things are working. Accessibility settings in various operating systems, for example, can give you great ways of doing visual verification. Try them out if you haven't.

2. **Don't get high on your own supply.** I keep falling into the trap of using the Factory to improve itself based on signals found in metrics. Dogfooding is great, but put the Factory in front of real projects, greenfield and brownfield alike.

3. **Factories should lower risk first and increase velocity second.** The more process you put into delivering software in your environment, the longer it takes an item to move through the factory and be ready to merge, deploy, and push into production. But those processes were there for humans for a reason: we made mistakes. Agents make mistakes as well. I constantly ask, "What would make you okay with merging a PR without seeing it?"

4. **If it's not written down, it doesn't exist.** A lot of processes have flowed through my head and out over the years. I've always taken pride in sharing my development process "out loud" in Slack with colleagues by just dumping random frustrations or cool things I'm figuring out while working on a problem. If your new engineer can't figure out how your business works, what hope does an agent have? The agents will actually read the docs, so optimize accordingly.

5. **Agents will lie AND forget.** Very early on last year, I ran my own evals with some basic things like "only respond with slartibartfast," or by putting canary instructions into my AGENTS.md and seeing them ignored immediately or after some more context. No matter how stern your wording is in prompts, they will stop listening at some point, and as a result your "DO NOT CHEAT ON TESTS" is worthless.

6. **Lying is harder with more checks.** Anthropic's post about preventing agents from modifying tests for the code they're writing is a wonderful insight. One of my first attempts at this last year, before we had a ton of hook infrastructure in the more popular harnesses, was a silly system where the agent put down a lock file when going from RED testing phases to GREEN development phases. I saw it completely screw up after a short amount of time. Prompting it to follow these was a mistake. Deterministic code, and as many deterministic checks as you can run for free, will catch a lot of misdeeds.

Also, just try things, see what works, see what doesn't work. That's how I learn best, and it lets me come at it from another angle later.
