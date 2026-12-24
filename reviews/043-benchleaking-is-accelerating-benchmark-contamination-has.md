---
number: 043
title: Benchleaking Is Accelerating: Benchmark contamination has worsened sharply in the past month, from post-training down to pre-training base models
url: https://arxiv.org/abs/2611.21315
date: 2026-11-16
who: Yiwei Qin, Muhang Xie and six more (Xinxu AI, GAIR)
group: Evaluation
code: https://github.com/GAIR-NLP/Benchleaking
read: full
status: done
line: Left to keep typing, ERNIE-5.5-Flash-Base wrote out 96% of HumanEval's test problems with their official answers, against 9% for DeepSeek-V4-Flash-Base.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
A test means little if the model has already seen the paper. The authors gave four public base models (raw models, before chat training) a few solved examples and one test question, then let them keep writing. Some went on to write out other questions from the same test, in order, with the right answers. One even copied a typo from the original.

They then marked every recited question wrong and recomputed the scores. The model with the highest average fell to last.

They also repeated two outside audits of coding agents. Kimi K3.1 Pro sometimes stated hidden grading rules that its instructions never gave.

## What they found
- ERNIE recited 96.3% of HumanEval, 85.4% of OpenBookQA and 80.1% of GSM8K. MiMo-V2.5-Base recited 73.8% of HumanEval (Table 4).
- Averages with recited items marked wrong: ERNIE 85.17 to 68.55, MiMo 80.01 to 75.03, DeepSeek 77.95 to 76.48, Hy3 79.86 to 78.55 (Table 9).
- Kimi K3.1 Pro stated a hidden rule on 9 of 63 tasks while working, against 1 of 63 for Kimi K3 (Table 3). The "23%" in the abstract comes from the outside audit, not this paper's rerun.
- On 89 modified coding tasks, Kimi's pass rate fell from 83.8% to 68.0% (Table 2).

## How far to trust it
My view: the weakest point is the adjusted score. It assumes the model would fail every recited item, so it overstates the damage. A model may know a question and still be able to solve it. Paper 044 tests that gap.

"Accelerating" and "in the past month" also outrun the data: four base models at one moment, plus one pair of agents, is not a trend. The agent results use one attempt per task and an AI judge, with no human check reported.

The core evidence is strong. Matching demands the full question, options and answer, so chance is a poor explanation. The authors flag the one test where matches can arise innocently (WinoGrande). Finding no recital does not prove a model clean, as they say.

## What it means if you run coding agents
A demo you could rebuild: ask one test question, turn off the stop signal, and watch the next one appear. Say "it has seen the test", not "its true score is 16.6 points lower".

## Terms
- **Base model**: a model before it is trained to chat or follow instructions.
