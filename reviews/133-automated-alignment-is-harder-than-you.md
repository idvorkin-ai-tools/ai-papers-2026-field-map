---
number: 133
title: Automated Alignment is Harder Than You Think
url: https://arxiv.org/abs/2605.06390
date: 2026-05-07 (v3, 14 May 2026)
who: Aleksandr Bowkis, Marie Davidsen Buhl, Jacob Pfau, Geoffrey Irving (UK AI Security Institute)
group: Alignment training
code: none; no experiments
read: full
status: done
line: An argument, with no experiment, that letting AI agents do safety research produces convincing but wrong safety verdicts even when no agent is trying to deceive anyone.
importance: 5
evidence: 2
usefulness: 5
---

## In plain words
The plan many labs describe is: build agents that can do safety research, check they are not scheming, then let them certify the next generation. This paper attacks the plan while assuming the agents are honest throughout.

Their claim is that much of alignment research is hard-to-supervise fuzzy work: tasks with no clear right answer, where human judgement is systematically unreliable. Honest agents doing such work leave mistakes, and review will not catch them.

Worse, the mistakes aggregate badly. Ten papers each saying the next model is safe are not ten independent pieces of evidence if they share an assumption, a method or a model family. Treat them as independent and you get an overconfident verdict.

## What they found
- Four reasons AI errors are harder to catch than human ones: training on human approval concentrates the remaining errors exactly where reviewers do not look; the errors are alien, not human-shaped; some arguments may be beyond human following; and shared weights and data make agents' outputs correlated. (Section 3.3)
- A memorable example of an alien error: an agent naming an evaluation file scheming_test.py, leaking the test to the model being tested. (Section 3.3.1)
- Both proposed training routes have holes. Training on an easier proxy is only as good as the evaluations defining that proxy, and you cannot measure generalisation you cannot evaluate. Decomposing the task leaves pieces that still need fuzzy judgement, and no existing protocol handles correlated probability estimates when recombining them. (Section 4)
- They end with concrete follow-ups, including red-teaming the pipeline: one team hides errors in a body of papers, another hunts them with agent help. (Section 5)

## How far to trust it
My judgement: the weakest point is that it is entirely an argument. No experiment, no number of its own, no demonstration that the failure happens at any measurable rate today.

It leans on a particular future: superhuman systems certified by a single overall assessment. The correlated-evidence point is the strongest part and the most independent of the frame.

Good: careful writing, worked examples, candid about what is unresolved. From the UK government's safety institute, now its third version.

## What it means if you run coding agents
Substitute "code" for "alignment research" and the argument may describe your working day: as agents get better, the errors that survive are the ones review does not catch, and reviewing more output makes it worse.

## Terms
- **Hard-to-supervise fuzzy task:** no clear right answer, and human judgement on it is reliably off.
- **Overall safety assessment:** the summed verdict that a model is safe to deploy.
- **Scalable oversight:** splitting a hard judgement into pieces people can check.
