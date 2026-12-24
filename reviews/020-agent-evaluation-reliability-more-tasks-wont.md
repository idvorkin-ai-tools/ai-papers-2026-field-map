---
number: 020
title: Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard
url: https://arxiv.org/abs/2610.00651
date: 2026-09-30
who: Michael Hardy, Ruhana Azam, Anka Reuel, Mykel Kochenderfer, Sanmi Koyejo (Stanford, University of Illinois)
group: Evaluation
code: https://github.com/hardy-education/scaffold_eval
read: full (text and tables; charts not visible)
status: done
line: Leaderboards can rank a model together with its harness well, but rank the bare model poorly, and adding tasks barely helps; trying more harnesses and more kinds of test does.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
An agent's score mixes two things: the model, and the software around it that hands it tools (the harness, or scaffold). If you want to know which model is better, the harness is noise. If you are choosing a finished product, it is part of what you are buying.

The authors took 29,923 runs from a public leaderboard: nine tests, 54 models (settings counted separately) and 13 harnesses. With a method from school testing, they split the score differences into model, harness, task and leftovers. Then they asked how steady the ranking would be with more of each. A smaller second collection backs up one of the results.

## What they found
Reliability here runs from 0 (the ranking is noise) to 1 (it would repeat).
- Model plus harness: 0.935 to 0.994. Model alone: 0.148 to 0.841, depending on the test (Table 16).
- Endless extra tasks would add at most 0.097. On one web test, 0.148 becomes 0.153 (Table 16).
- Swapping the harness can reorder the models. Agreement between harnesses runs from 0.151 to 0.852 (Section 5.2).
- Spreading the same number of tasks over nine tests rather than one lifts reliability from about 0.44 to 0.75 (Section 5.4).
- With 15 tasks per test, the ranking matched the full one at 0.93, for 82% less money. The top model was the same 83% of the time (Table 19).

## How far to trust it
My judgement: the weakest point is harness coverage, the very thing the paper is about. Each test has only two or three harnesses, and 11 of the 13 appear on a single test. So the harness estimates are loose: the 0.151 has a range of 0.004 to 0.577.

The 0.44 to 0.75 gain is a projection from the fitted model, not a rerun. One test, CORE-Bench Hard, carries much of the signal. The adjusted ranking agreed better than plain averages with four outside tests, but three of those share only six or seven models, and the authors say no single gain is conclusive.

A low score doesn't mean a bad test. It can mean the models are close.

Good: open data and code, five estimation methods compared, many leave-one-out checks, and limits stated plainly.

## What it means if you run coding agents
Decide first whether you are comparing models or whole setups. For setups, one harness is fine. For models, spend the next dollar on a second harness and a different kind of task, not on 100 more of the same.
