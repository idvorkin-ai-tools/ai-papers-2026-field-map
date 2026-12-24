---
number: 028
title: Model or Harness? An Interaction-Centric Taxonomy for Localizing Agent Failures
url: https://arxiv.org/abs/2607.28802
date: 2026-07-30
who: Harsh Raj, Vipul Gupta and 5 more (Scale AI)
group: Evaluation
code: none stated
read: full (the 40 worked examples skimmed; charts seen only through their captions)
status: done
line: A 41-type scheme for saying whose bug an agent failure is; the best AI judge matched the human label's broad category on 80% of 40 hand-picked examples (kappa 0.76).
importance: 3
evidence: 2
usefulness: 4
---

## In plain words
An agent says a command worked when it failed. Whose bug is that? If the tool hid the error, fix the tool. If the tool showed the error and the model ignored it, that's a model problem. From the outside, the two look the same.

This paper offers a shared vocabulary for the question. Every failure gets two tags: the link where it happened (model and tool, model and memory, model and user, and so on) and the side at fault. There are 41 named types. When errors pile up, you label the earliest one the run never recovered from.

To test whether others would apply the labels the same way, the authors gave four AI models the definitions and the source material for 40 examples.

## What they found
- On the broad category, GPT-5.5 matched the human label 80% of the time (kappa 0.76); three Claude Opus models each got 75% (Table 2).
- On the exact failure type, matches fell to between 62% and 72% (Table 2).
- When all four judges agreed, they were right 96% of the time, but that covered only 68% of cases (Table 4).
- Judges lean towards blaming the model when the harness is at fault (Appendix A.2).
- Of the 41 types, 36 put the fault on the model (Figure 2).

## How far to trust it
**Weakest point: the test set.** It is 40 examples, chosen by the authors to illustrate the scheme, and labelled by what appears to be one human annotator. With 41 types and 40 cases, most types have one example or none. Agreement between models from the same maker is weak evidence of a shared truth. No second human was compared.

Nobody shows that using the labels leads to faster or better repairs, which is the paper's reason for existing. The rule that blames the model whenever "a more capable model" could have coped also tilts the count. The authors do say the examples shouldn't be used to estimate how common each failure is.

Good: the definitions are printed in full, and the "earliest unrecovered failure" rule is clear and usable today. Scale AI sells evaluation work, so a shared scheme helps it.

## What it means if you run coding agents
Use the two-tag habit in your own bug notes: which link broke, and which side needs the fix. Skip the 41 labels, and don't let one AI judge assign blame, since it will tend to blame the model.

## Terms
- **Kappa:** agreement beyond chance; 0 is chance and 1 is perfect.
