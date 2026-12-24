---
number: 035
title: Task-Efficient Agent Evaluation Using Cached Traces
url: https://arxiv.org/abs/2611.06803
date: 2026-11-04
who: Ben Johnson, Hayden Helm (Jataware, Helivan)
group: Evaluation
code: none stated
read: full (charts seen only through their captions)
status: done
line: Reading how an agent worked on one coding task, and comparing it with 107 earlier agents, guessed its full SWE-bench score to within 8 points on average.
importance: 2
evidence: 3
usefulness: 3
---

## In plain words
Running an agent on a full benchmark can cost over $2,000. Can you run a few tasks and guess the rest?

Usual methods look only at pass or fail. This paper also reads the trace, the log of what the agent did. An AI writes a short summary of each trace under set headings, such as how the agent found the bug and whether it ran tests. The summaries become numbers, and agents that work alike end up close together. A new agent's score is guessed from its neighbours' scores.

The best version mixes this with the standard pass/fail method.

## What they found
- After one random task, the average miss on SWE-bench Verified fell from 0.13 to 0.08. On Terminal-Bench 2.0 it fell from 0.14 to 0.12 (Table 1).
- After 20 random tasks the gain nearly vanishes: 0.043 against 0.048, and 0.050 against 0.052 (Table 1).
- With one task each, it picked the better of two agents 88% of the time on SWE-bench, against 79% for pass/fail alone. On Terminal-Bench, pass/fail alone was better at every budget (Section 4.1).
- The summaries hide who made the agent. A simple classifier named the system from raw logs 89% of the time, but from summaries 20% (Table 2).

## How far to trust it
**Weakest point: the "new model family" test leaks.** The main table claims to remove every earlier agent built on the same family of model. But in the paper's own list, 50 of 107 SWE-bench systems carry no family label (my count, Table 3). Many are likely built on the same few models, so close relatives may have stayed in.

An 8-point miss is also big. Just guessing the average of all earlier agents misses by 14. Leading systems are often a point or two apart, so this can't rank them.

The method needs a large pool of agents already run on every task. A brand-new benchmark has none. One cheap model wrote every summary, and its cost is left out of the savings.

Good: two benchmarks, three kinds of hold-out, seven encoders, and losses reported plainly. DARPA paid.

## What it means if you run coding agents
Not a replacement for running the evals. The useful part is the trace summary: six fixed headings, 30 to 60 words each, is a cheap way to compare many agent runs.
