---
number: 027
title: ASSAY: Testing Harness Edits Where the Agent Fails
url: https://arxiv.org/abs/2612.17171
date: 2026-12-10
who: Yang Meng, Jiachun Li and 4 more (University of Chicago, MIT, Stanford)
group: Evaluation
code: https://github.com/ymeng3/assay
read: full (charts seen only through their captions)
status: done
line: Testing a prompt or tool edit by branching from the step where runs go wrong beat the best rival in all eight settings, by 5.6 points on average.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
You change an agent's prompt and its pass rate goes up. Did the change help, or did the agent get lucky, perhaps on a path where your change never came into play?

ASSAY tests the change at the spot where it matters. It runs each task several times and finds the step where failing runs split from passing ones. It replays the log up to that step, then continues once with the edit and once without. Edits that win are tested again on tasks the edit-writer never saw, and kept only if they still help.

This is how a programmer debugs with a good run and a bad run side by side.

## What they found
- It scored highest among the automatic methods in all eight cells (four benchmarks, two models), by 3.1 to 10.4 points over the best rival (Table 1).
- Luck is large. Rerunning the unchanged agent turned 23.5% of failures into passes on ScienceWorld and 28.8% on AppWorld (Appendix B.1).
- Of 31 edits that truly helped, the branching test kept 27. Comparing whole-run scores kept 12 (Section 4.3).
- It also let through 6 of 11 edits that did nothing, though none that did harm (Section 4.3).
- Running each task once left the agent at its starting level: 15.3% against 60.0% for the full method (Table 2).

## How far to trust it
**Weakest point: one search per method per cell.** Each method's final agent was tested twice, but I found no repeated searches. These searches are themselves noisy, which is the paper's own argument, so a 3-point win in one cell means little. Eight wins out of eight means more.

The authors adapted the rival methods and used the mid-size agent model as the edit-writer for all. A stronger writer might help the rivals more. The starting agents were bare, so gains are flattering: WebShop began at 15.5%. The ablations ran for one round on one model.

Good: a shared budget, hidden test tasks, and an audit against known effects that reports the method's own false accepts.

## What it means if you run coding agents
When a prompt or skill edit "works", check that it fired in the runs that passed. For a fix aimed at one failure, resume from just before the failure, several times with and without it.
