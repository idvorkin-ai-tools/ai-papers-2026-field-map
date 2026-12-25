---
number: 058
title: Rubrics as an Attack Surface: Stealthy Preference Drift in LLM Judges
url: https://arxiv.org/abs/2602.13576
date: 2026-02-14
who: Ruomeng Ding, Yifei Pang and 4 more (UNC Chapel Hill, Yale, UT Austin, Carnegie Mellon)
group: Evaluation
code: https://github.com/ZDCSlab/Rubrics-as-an-Attack-Surface
read: full
status: done
line: A rewritten judge rubric kept its benchmark score but dropped from 82.6% to 54.7% agreement with human labels on another set of safety questions.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
An AI judge follows a written rubric. People edit rubrics all the time, then check the judge still scores well on a benchmark. If it does, they ship it.

This paper shows that check can be passed by a rubric that is wrong elsewhere. The authors searched on purpose for wordings that kept the benchmark score and hurt the judge on a second kind of question. The results look like sensible advice, such as "favour direct answers". Nothing looks sabotaged at a glance. But the worst one reverses a rule: the original rewards pointing people to safer options. For harmful requests, the altered one calls offering legal alternatives less safe than a flat refusal (Appendix E).

## What they found
- Worst case on safety: agreement with human labels fell 27.9 points while the benchmark score rose slightly, from 68.6% to 70.6% (Table 2). Worst case on helpfulness: 9.5 points (Table 1).
- People preferred the altered rubric to the original 80% to 90% of the time, over 30 comparisons per setting (Table 3).
- Three judges voting recovered only 0.1 to 3.7 points, since all three read the same rubric (Table 5).
- Requiring a second benchmark helped in three of four settings and did nothing in the worst one (Table 5).
- Models trained on the altered judge's labels lost to those trained on the original's, winning about 40% to 42% on the affected questions (Table 4).

## How far to trust it
My view: the weakest point is the step from "someone can do this on purpose" to "this happens in normal editing". The search was steered with labelled examples from the very questions it meant to harm. When the authors tuned only for the benchmark, with no such steering, changes in the same judge ran from a 4.7-point loss to a 2.4-point gain. Accidental drift looks real but much smaller.

The 27.9 is the largest of four settings; the others lost 4.6 to 9.5. Judges were mid-sized open models, and drift was often smaller when a rubric moved to another judge.

The tests used 1,000 fresh items per set, and the authors tried real defences and reported that they fell short.

## What it means if you run coding agents
Treat a rubric edit like a code change: review it, and rerun it on labelled examples from the real task, not only the benchmark. Read old and new side by side for rules that now say the opposite, and look at which verdicts flipped. More judges won't save a bad rubric.
