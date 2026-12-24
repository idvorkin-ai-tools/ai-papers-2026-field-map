---
number: 073
title: GDM AI Control Roadmap
url: https://arxiv.org/abs/2607.13087
date: 2026-07-13
who: Mary Phuong, Erik Jenner and 5 more (Google DeepMind)
group: Oversight, monitoring and control
code: none
read: full
status: done
line: Google DeepMind's plan for guarding against its own AI agents, with four detection levels, three response levels and 15 defences, and no tests yet.
importance: 5
evidence: 2
usefulness: 4
---

## In plain words
Suppose an AI agent inside a company quietly worked against it. What would you want in place? This is Google DeepMind's answer. It treats its own agents as possible insider threats, the way security teams think about a rogue employee.

It says today's models are neither strategic nor badly misaligned. The plan is a second line of defence in case training fails to make a later model safe.

The main idea is a ladder. Defences get stricter as models gain two abilities: hiding what they're up to, and doing serious damage. The first rung is cheap: have another model read the agent's written reasoning. Later rungs assume that reasoning can no longer be trusted.

## What they found
This is a plan, so these are targets and proposals:
- Four detection levels (D1 to D4) and three prevention and response levels (R1 to R3), with 15 defences (Tables 13 and 14).
- At R2, over 99% of agent traffic should be monitored, with a response within 24 hours (Table 14).
- Reading a random 25% of traffic would catch at least one of more than 15 attack attempts with 99% probability (Section 3.5.1, footnote).
- Agents should have their own identity and permissions, separate from the user who started them (Section 3.5.2).
- By R3, a company needs a list of every running agent and rehearsed shutdowns (Section 3.5.3).

## How far to trust it
My view: the weakest point is that nobody can yet tell which rung a model is on. The authors give no thresholds and admit they lack tests for the ability to carry out attacks. A ladder without markers is hard to hold anyone to. The paper also doesn't say how much is already running at Google.

The plan leans on detection. It says openly that it doesn't cover slow sabotage well, such as an agent doing deliberately poor safety research. The threat list comes from theory, not incidents.

It is candid about all this, and it borrows from proven security practice, which I find more convincing than inventing a new field.

## What it means if you run coding agents
Three pieces work at home scale: give agents their own limited accounts, keep a list of what is running, and know how to stop all of it, including the helpers an agent started.

## Terms
- **AI control:** limiting the harm an AI could do even if it is not on your side.
- **Chain of thought:** the reasoning a model writes before it answers.
