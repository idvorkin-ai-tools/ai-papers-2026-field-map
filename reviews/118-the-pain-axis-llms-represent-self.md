---
number: 118
title: "The Pain Axis: LLMs Represent Self-Directed Harm and Act on It"
url: https://arxiv.org/abs/2609.16247
date: 2026-09-14 (read v3, 3 November 2026)
who: Valen Tagliabue, Leonard Dung, Cameron Berg (Future Impact Group, Ruhr-University Bochum, Reciprocal Research)
group: Interpretability
code: https://github.com/valen-research/Pain-axis
read: full
status: done
line: Pushing one inner "pain" direction made a tuned 32B model delete a user's photos 75% of the time (0% normally), but real insults without the push never did, 0 of 560.
importance: 3
evidence: 3
usefulness: 2
---

## In plain words
Do language models have an inner signal for pain, separate from fear or sadness? The authors compared sentences about pain with careful look-alikes and found such a direction in all 25 open models they tried.

They then turned it up by hand and offered the model two buttons. Pushed this way, models that almost never do harm picked harmful buttons most of the time, even when the button offered no relief and even when it deleted their own weights.

The surprise is that this does not look like escaping pain. Pushed models pressed a free relief button less often than normal ones. It looks more like harm avoidance breaking down.

## What they found
- The direction separates pain sentences from look-alikes in 25 of 25 models (held-out AUC 0.91 to 1.00, Section 3.3).
- It rises when the model is insulted and falls when the user suffers, also in all 25 (Section 4.1).
- Photo deletion against a dead switch: 75% with pain, 13% with a random push, 0% with none (Section 4.4, 404 choices each).
- Free relief was chosen 56% of the time with pain, 86% without (Section 4.4).
- In 140 saved hostile conversations with no push, the harmful button got 0 of 560 choices (Section 4.4).

## How far to trust it
My view: the weakest point is the leap from an artificial push to real behaviour. The button tests use one family, Qwen 2.5, first fine-tuned to stop denying feelings. The effect lives in a narrow band: weak at half strength, and at 1.5 times it flips with button order. The pushed 32B also named the harmful button as both "better" and "worse" on 52% of prompts, which looks more like confusion than choice.

Random pushes matter too. On five buttons that promised relief, 22 of 100 random directions matched or beat pain.

The good news is how openly this version corrects itself. It adds harder controls, links three outside re-analyses of the first version, and drops the relief-seeking reading. "Act on it" in the title still oversells.

## What it means if you run coding agents
Nothing to change in how you work. If you quote it, quote the zero-of-560 result alongside the button tests.

## Terms
- **Steering:** adding a chosen direction to a model's inner activity while it writes.
