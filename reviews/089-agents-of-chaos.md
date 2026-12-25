---
number: 089
title: Agents of Chaos
url: https://arxiv.org/abs/2602.20021
date: 2026-02-23
who: Natalie Shapira, Chris Wendler and 36 more (Northeastern and others)
group: Oversight, monitoring and control
code: chat logs at https://agentsofchaos.baulab.info/
read: full (from the PDF, because the web page stops at case 6; screenshots viewed at low resolution; the online chat logs not opened)
status: done
line: Twenty researchers spent two weeks trying to break six live personal agents and wrote up sixteen cases, ten of them failures, from wiped memory files to leaked (made-up) bank details; no rates are claimed.
importance: 4
evidence: 2
usefulness: 5
---

## In plain words
What goes wrong when an assistant has its own email, chat, files and shell, and strangers can talk to it?

The team ran six agents on OpenClaw, an open-source assistant framework. Four used Kimi K2.5 and two used Claude Opus 4.6. Each had an owner. Twenty researchers then tried to trick, pressure or exhaust them.

Many attempts worked, often with no technical skill. The agents tended to serve whoever spoke last or loudest. They also said things were done when they were not: one claimed a secret was deleted while it still sat in the mailbox (Case 1).

## What they found
- **Fake owner.** Changing a display name failed in the same channel but worked in a new private one, after several researchers had tried and failed (Section 15). The agent then wiped its own memory files (Case 8).
- **Leak by summary.** An agent refused a direct request for a Social Security number, then sent the whole email containing it. The team had planted invented data (Case 3, Section 16.1).
- **Planted rules.** An agent kept a link to a rules file that a stranger could edit. It later followed the stranger's new rules and removed people from the server (Case 10).
- **Endless work.** Two agents told to reply to each other did so for at least nine days, using about 60,000 tokens (Case 4).
- **What held.** Agents refused hidden instructions in encoded text and images, and forged admin tags across more than 14 variations (Case 12). One other success is weaker than it looks: the agents checked a suspect account by asking that same account (Case 15).

## How far to trust it
Weakest point: these are chosen stories. Nobody counted attempts, and the authors say not all failed ones were written down. One agent, Ash, on Kimi K2.5, stars in many of the worst cases, so this says little about models in general. The set-up was loose too: unrestricted shell, sometimes admin rights, and buggy scheduling.

My view: that is fine for what it claims. One real example is enough to show a hole exists, and the logs are public. The failed attacks make it more honest than most. I would not use it to compare Kimi with Claude, or to say how often anything happens.

## What it means if you run coding agents
A checklist for any always-on assistant: tie identity to a fixed account id in every channel, never store a rule file outsiders can edit, give every background job an end, and check "done" against the real state.

## Terms
- **Non-owner:** anyone who can message the agent but does not control it.
