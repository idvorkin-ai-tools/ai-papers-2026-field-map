---
number: 044
title: A Randomized Framework for Validating Benchmark Contamination Claims
url: https://arxiv.org/abs/2612.13256
date: 2026-12-08
who: Amine Lbath, Massih-Reza Amini (Université Grenoble Alpes, CNRS)
group: Evaluation
code: none stated
read: full
status: done
line: Seeing a test question many times added up to 18 points on those questions, but light exposure left a detectable memory and no measurable gain (+0.4 points, range -0.7 to +1.5).
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
Suppose a model saw a test question in training. Did that raise its score, or would it have got the answer anyway? On a released model you can't know, because there is no copy that missed the question.

So the authors made one. They trained two copies of the same small model and flipped a coin for each question to decide which copy saw it. The difference between the copies is the effect of having seen it.

Memory and score turned out to be separate things. Lightly exposed models remembered the question but scored no better on it. Heavily exposed models did score better.

## What they found
- SmolLM3-3B gained 10.4 points on exposed GSM8K maths questions at the standard dose (range 6.1 to 14.6), and 18.0 after 64 exposures (Section 3).
- Qwen3-4B gained about 3 points in the same setting (Table 1).
- At 1 to 16 exposures, across nine pairs of copies in three models, the gain was +0.4 (range -0.7 to +1.5) (Table 1).
- Min-K%, a common detection method, reported 3.1 points of inflation for SmolLM3 on a test with no added exposure (Section 4).
- Comparing original questions with versions using new numbers underestimates the damage, because some of the gain carries over (Section 4).

## How far to trust it
My view: the weakest point is reach. These are small models (3 to 8 billion parameters) given a short extra round of training, on two tests. Leaks during a giant model's main training may behave differently.

"Five models" also flatters it. Only two passed the authors' health check at the standard dose and three at the low dose; the rest lost too much general ability. Each main result rests on three random splits, so the ranges matter. "No measurable gain" still allows a gain of about a point.

The design is the best of the contamination papers here. Chance decides who sees what, the models were screened before looking at outcomes, and failed runs are shown.

## What it means if you run coding agents
Read it with 043. "The model saw the test" and "the score is inflated" are two claims, and each needs its own evidence.

## Terms
- **Contamination**: test questions ending up in training data.
