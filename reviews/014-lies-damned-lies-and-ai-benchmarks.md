---
number: 014
title: Lies, Damned Lies, and AI Benchmarks
url: https://hamel.dev/blog/posts/benchmarks/
date: 2026-12-17
who: Hamel Husain, Antaripa Saha
group: Evaluation
code: none stated (trace sources are listed in the post)
read: full (text; trace screenshots not visible)
status: done
line: Epoch AI rates 12 of 19 popular benchmarks flawed, and the authors found real faults in five of their own picks within an hour each by reading the runs.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
This is an essay, not a study. Its advice is in the subtitle: don't use somebody else's score to choose a model.

The first half collects a year of other people's audits. The second half is hands-on. The authors built simple viewers for five public benchmarks (coding, computer use, retrieval, long office work) and read the runs. They show what they found, one example at a time.

The best part is that you can repeat it. They list which runs to read first, and say a handful is enough.

## What they found
- Epoch AI's table has 12 benchmarks marked flawed and seven verified. DeepSWE v1.1, SWE-Bench Pro and Terminal-Bench 4 are on the flawed side (Background).
- One audit found 41 of 65 Terminal-Bench 4 tasks graded rules the prompt never stated. Fixing them raised Claude Sonnet 5.5 from 62.8% to 89.2% (footnotes).
- Running LiveMCPBench 23 times with the same agent and judge gave scores from 58% to 77% (Background).
- A DeepSWE task failed a good warning message because it lacked the word "invalid", which the prompt never asked for (Examples).
- On an impossible computer task, two models gave the same correct explanation. One scored 0 and the other 1, because of the exit word they used (Examples).
- Claude Opus 5.5 scored 0, 1.0 and 0.034 on three tries at one task. The published figure is the average, 0.345 (Examples).

## How far to trust it
My judgement: the weakest point is that this is a hunt for faults with no denominator. We see the bad tasks, not how many were read or how many were fine. Finding a fault in "the first trace I saw" is a good story and a sample of one.

Epoch's 12 of 19 leaves out benchmarks it had too little information on, and says nothing about how much each fault moves the score. Much of the rest is second-hand, though well linked.

The authors sell a course on building your own evals, which is where the essay sends you. They point out other people's conflicts at length and are quieter about that one, though the course advert sits at the top of the page.

Good: exact task names and versions are given, so each example can be checked. They also credit what public benchmarks are good for.

## What it means if you run coding agents
The best starting point among the papers on evaluation. The reading order is worth copying: near-full scores, read failures; then high-variance tasks; then where models disagree; then runs that hit a limit.
