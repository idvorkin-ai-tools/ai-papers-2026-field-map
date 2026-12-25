---
number: 065
title: Decomposing and Measuring Evaluation Awareness
url: https://arxiv.org/abs/2605.23055
date: 2026-05-21
who: Changling Li, Terry Jingchen Zhang and others (ETH Zürich, ELLIS Institute Tübingen, Max Planck Institute, Toronto)
group: Evaluation
code: https://github.com/aisa-group/decomposing-eval-awareness and aisa-group/EvalAwareBench
read: full
status: done
line: Models say "this may be a test" in 0.1 to 79.4% of runs depending on the model and benchmark, and at least 77% of the time they behave the same anyway.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
Two things get mixed up: a model noticing it is being tested, and a model acting differently because of it. Psychology has long split these for human volunteers. The authors apply the same split to AI.

They ran nine models on four existing benchmarks, 83,520 runs in all. A second model, GPT-5, read each run's written reasoning and marked any mention of being tested. They then built 100 paired tasks where eight giveaways, such as placeholder names or a grading-style format, can be switched on one at a time.

Noticing depends mostly on the match between model and test. When models notice, they usually carry on as before.

## What they found
- Claude Sonnet 4.5 said it noticed in 79.4% of one workplace stress test, and in about 1% or less of the other three (Table 5).
- The two Qwen3 models noticed in about 32% of a harmful-request set, often because of scoring instructions the authors had added themselves (Table 5, Appendices B.4 and C.5).
- The share that noticed and didn't change ranged from 80% on harmful agent tasks to 99% on harmful chat requests (Section 3.3).
- Thinking "safety test" made models a little more careful. Thinking "skills test" made them a little more willing (Section 3.3).
- No single giveaway worked on every model, but stacking them raised noticing for nearly all, for example 4% to 35% for Qwen3-30B (Section 4.2).

## How far to trust it
My view: the weakest point is that only spoken awareness counts. Asked afterwards, models said it looked like a test 30 to 100% of the time, against mostly under 10% in the reasoning. The authors argue the question itself plants the idea. That is plausible, but quiet awareness stays unmeasured. For Claude and GPT-5 they saw only summaries of the reasoning.

"Mostly no change" is also a comparison within the same task, so it needs some runs that noticed and some that didn't. It shows a link, not a cause. The judge was more generous than people, flagging 48 of 100 samples against 37 to 40. Its instructions also count a passing "maybe the user is testing me" (Appendix B.4).

The scale, the intervals and the public code are strong.

## What it means if you run coding agents
Use the eight giveaways as a checklist for your own evals: fake names, too-tidy plots, missing context and visible scoring rules come first.

## Terms
- **Evaluation awareness:** a model inferring that it is being tested.
