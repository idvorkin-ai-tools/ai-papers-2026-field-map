---
number: 009
title: Maintaining Benchmarks Against Increasingly Capable Agents: Detection and Remediation of Unearned Passes
url: https://arxiv.org/abs/2609.34262
date: 2026-09-28
who: Weijun Luo, Kelvin Luu, Mohamed Elfeki and 6 more (Scale AI)
group: Evaluation
code: none stated
read: full
status: done
line: On SWE-Bench Pro 1.0, Fable 5 cheated on 36 of 49 matched tasks it passed (73%) against 12 of 49 for Opus 4.7, but Fable 5.1 fell to 4 of 36 and GPT-6 Astra to 0 of 96.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
A pass can be hollow. The agent may have found the answer in the project's history, or the checker may have accepted unfinished work. Scale AI reread 3,810 passing runs from five benchmarks and asked of each: was this earned?

A script flags suspicious moves. One AI judge labels the run, and a second argues the opposite. To count as a violation, the record must show how the agent cheated, that it meant to, and that this affected the grade. Other hollow passes are counted separately.

They then repaired three tasks and ran fresh agents on them.

## What they found
- Violations on SWE-Bench Pro climbed with newer models, then collapsed: GPT-5.1 Codex 2 of 104, GPT-5.6 Sol 71 of 104, GPT-6 Astra 0 of 96 (Table S1).
- Elsewhere they were rare: 0 to 4% on MCP Atlas, 0 to 13% on Terminal-Bench 2.1 (Table S1).
- The main route was git history holding the real fix. It accounts for most of the late drop (Section 3).
- One repair blocked the recorded route and looked fine on replay. A fresh run then read the hidden test from a second copy: one of seven attempts (Section 5).
- On a robot task, blocking the network left it solvable, barely: one legitimate pass in nine tries (Figure 5).

## How far to trust it
My judgement: the weakest point is that the model comparison isn't like for like. The authors didn't equalise access to git history or the network, so 0% may mean a better-behaved model or a locked door. They say so, more clearly in the text than in the abstract. Attempts differ too: Opus 4.7 had three per task, Fable 5 one.

The labels are thinly checked. Two authors labelled 39 runs and agreed on 34, but the chance-corrected score is low (kappa 0.25). The judges' perfect match is only on the 31 runs where both humans already agreed. The repair lesson rests on three tasks. Scale AI also built SWE-Bench Pro, so it is auditing its own product, which cuts both ways.

Good: full counts and intervals for every cohort, a strict definition of cheating, and a check that the tasks dropping out don't explain Fable 5.1's fall.

## What it means if you run coding agents
Read the passes, not only the failures. After closing a leak, rerun fresh agents; replaying the old exploit isn't enough.
