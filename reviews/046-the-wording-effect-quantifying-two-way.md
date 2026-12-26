---
number: 046
title: The Wording Effect: Quantifying Two-Way Drift in LLM Benchmark Performance
url: https://arxiv.org/abs/2608.11694
date: 2026-08-12
who: Shailja Thakur, Sungeun An, Chad DeLuca, Hima Patel (IBM Research)
group: Evaluation
code: https://github.com/IBM/BenchDrift/tree/demo-ui
read: full
status: done
line: Phi-4 scores 93.4% on GSM8K as published, 38.2% if it must be right under every rewording, and 99.2% if any one wording will do.
importance: 3
evidence: 2
usefulness: 4
---

## In plain words
A test asks each question one way. The authors reworded each question about 20 ways, with the right answer unchanged, and watched whether models still got it.

Often they didn't. Some right answers turned wrong and some wrong answers turned right. Strong models mostly lost, because they had more right answers to lose. The models largely agreed on which kinds of rewording hurt most, such as splitting the problem into many smaller questions.

## What they found
- Averaged over eight models and three tests, "right under every wording" and "right under at least one" are 74.7 points apart (Section 4.1).
- Turning a problem into a string of smaller questions broke 48.9% of right answers; adding blank space broke 11.7% (Section 4.4).
- Among answers the model was most confident about, 18.5% still broke (Section 4.6).
- Checking five rewordings finds 74% of the unstable problems; one finds 30% (Section 4.7).

## How far to trust it
My view: the weakest point is that no person checked anything. One AI rewrote the questions, another ruled that the meaning held, a third marked the answers. The authors admit this. Swapping those AIs cut the average share of broken answers from 45.9% to as low as 34.0% (Table 3), which is not small.

The range is also partly arithmetic. "Right every time" can only fall as you add tries, and "right at least once" can only rise. A model with 95% has little to gain and much to lose, so the "strong models are most fragile" finding is close to guaranteed.

There is no baseline for how often answers flip with harmless changes, beyond the 11.7% for blank space. Qwen3-8B's 48.0% on easy school maths looks low to me and hints at a set-up problem. The comparison with prompt optimisers uses 15 questions, so ignore it.

Useful parts: 500 problems per test, ranges given, everything released. As the first of two readers, I scored evidence 2, not 3.

## What it means if you run coding agents
Ask each of your own eval questions about five ways and report how often the answer holds. Don't quote the 38.2% as Phi-4's "real" score.

## Terms
- **Drift**: here, an answer changing between right and wrong when only the wording changes.
