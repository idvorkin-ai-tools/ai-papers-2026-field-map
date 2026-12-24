---
number: 026
title: When the Gain Is in the Ruler: Criteria, Sampling, and Models: Quantifying Measurement Sensitivity in Post-Training and Agent Evaluation
url: https://arxiv.org/abs/2612.16742
date: 2026-12-10
who: Jiawei Xin, Minjie Chen (independent; PetroChina Southwest Oil & Gasfield)
group: Evaluation
code: none stated (documents confidential)
read: full (related work skimmed; charts seen only through their captions)
status: done
line: Moving to a new grading rubric flipped 46.8% of 760 AI-judge verdicts, against 11.1% for swapping the judge model, but a later table shows the rubric text alone flips only 19 to 23%.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
A company runs an AI agent that checks bundles of documents. The team kept reaching conclusions about which model was better, then finding that the measuring stick had moved. This paper writes up four such reversals.

One was a parser that marked good answers wrong because of their formatting. One was a log label that credited the wrong model. One was a training curve that looked like progress only if you stopped at step 200. The biggest was the grading rubric, which went through three revisions in two weeks.

They then trained small models on labels from the old and new rubrics. The models absorbed the rubric's bias, and smaller ones exaggerated it.

## What they found
- Looser scoring of the same 213 outputs raised hits from 127 to 168. Training differences moved them by 0 to 4 (Section 4.2).
- Across 15 checkpoints, a looser parser moved one from 13th place to 1st (Section 4.4).
- On 396 matched items, verdicts changed 39.4% of the time with a new rubric version, 13.1% on a rerun and 12.1% with another model family (Section 7.3).
- Of 11,508 quotations required to be verbatim, 30.5% weren't (Section 7.6).
- Two small models trained on old and new labels disagreed on 98 of 131 items; changing the random seed moved 6 (Table 18).

## How far to trust it
**Weakest point: the headline bundles two changes.** Section 7.2 says only the rubric version changed. Section 7.8.8 splits that step and finds rubric text flips 18.7 to 23.1% of votes, while a separate policy prompt flips 30.0 to 31.1%. So "wording beats the judge three to one" is too strong for the rubric text alone. This is my reading, from the paper's own tables.

There is no ground truth: no human expert signed off a single label, which the authors stress. So we learn that verdicts moved, not which were right. The data come from one private product, and the 131 test items were all contested ones.

Good: paired tests, unusually frank error reports, and a check on a public benchmark, where the choice of official scoring rule mattered 2.7 to 4.4 times more than the checkpoint.

## What it means if you run coding agents
Version the rubric and the judge's instructions separately, and rerun the baseline whenever either changes. Check quotes with code, never with a judge.
