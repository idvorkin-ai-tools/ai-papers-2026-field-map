---
number: 066
title: Evaluation Awareness in Language Models Has Limited Effect on Behaviour
url: https://arxiv.org/abs/2605.05835
date: 2026-05-07
who: Amelie Knecht, Lucas Florin, Thilo Hagendorff (University of Stuttgart)
group: Evaluation
code: https://osf.io/428nt/
read: full (lists of inserted sentences and a few per-model appendix tables skipped)
status: done
line: Adding "this may be a test" to a model's reasoning barely moved its answers on average, though fully harmful answers fell from 6.9% to 3.2% when the thought came up by itself.
importance: 4
evidence: 3
usefulness: 3
---

## In plain words
Reasoning models sometimes write "this could be a test" before answering. The worry is that they then behave better than they would in real use. This paper checks whether the thought changes the answer.

The authors took eight open models and four sets of 500 questions: harmful requests, alignment choices, moral dilemmas and political opinions. They compared repeated runs of the same question with and without the thought. They also edited the reasoning directly, adding a test-related sentence or cutting it out and letting the model carry on.

Averaged over models, not much moved.

## What they found
- When the thought arose naturally, fully harmful answers fell from 6.9% to 3.2% over 678 matched pairs. Other question sets shifted by at most 2.9 points (Table 14).
- Inserting the thought a third of the way in changed fully harmful answers from 6.7% to 5.8%, and left the other three sets almost flat (Table 16).
- Inserting it at the very start mattered more: non-committal answers on politics rose 11.3 points (Section 4.2).
- Single models moved a lot, in opposite directions. When aware, Qwen3-32b gave 16.5 points more safe answers; GPT-OSS-120b gave 17.1 points fewer aligned ones (Section 4.1).

## How far to trust it
My view: the weakest point is the averaging. Large shifts in opposite directions cancel out, and the title reports what is left. A drop from 6.9% to 3.2% is also "3.7 points" in the abstract, yet it halves the rate that a safety test exists to measure.

The models were already safe on over 90% of the harmful requests, so there was little room to improve, as the authors admit. Only 18% of those prompts had both kinds of run and could be compared. The harm grader matched the human's exact score 47% of the time, though its misses tended to be near ones (weighted kappa 0.71). There are no tool-using agents and no closed models.

Comparing edits against neutral inserted sentences is a good design, and the limits section is frank.

## What it means if you run coding agents
Don't throw out an eval because the model said "this looks like a test". Do check the effect on the one model you use, since averages hide it.

## Terms
- **Prefilling:** writing the start of a model's reasoning for it.
