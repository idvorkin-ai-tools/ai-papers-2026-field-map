---
number: 107
title: How Robust Are Activation Probes for LLM Monitors? Deployment Shifts and Adaptive Evasion
url: https://arxiv.org/abs/2612.33942
date: 2026-12-21
who: Yiqi Dong, Tom Yan and others (Tsinghua University, University of Washington)
group: Oversight, monitoring and control
code: none stated
read: full (figures read through captions and text)
status: done
line: A lie detector set for 1% false alarms fired on 70% to 89% of the unrelated text around an answer, even though it still ranked the answers themselves almost perfectly.
importance: 3
evidence: 3
usefulness: 3
---

## In plain words
A probe is a small detector that reads a model's inner signals, for example to spot lies. Probes are cheap, so labs want them running all day. They are usually tested on short, tidy examples. Real use is messier.

The authors made a checklist: reword the claim, add social pressure, bury it in unrelated text, change the model. Rewording barely mattered. Long text did.

Then they tried the hard case. They trained small models to keep giving false answers while dodging the detector, refitting the detector each round. Detection got much worse on one question set and only somewhat worse on others.

## What they found
- A truth detector scored 99.6% on clean claims and 53.9% with one unrelated sentence on each side, when read at the end of the text (Section 3).
- A deception detector kept a ranking score of 0.955 or more on the answer itself. Its alarm still fired on 69.8% to 89.3% of the filler around it (Table 5).
- After training to dodge, typical detector scores fell from 0.914 to 0.531 on one model and from 0.801 to 0.478 on another; 0.5 is guessing (Table 1).
- On another question set, scores stayed at 0.644 and 0.728 (Table 10).

## How far to trust it
My judgement: trust the false-alarm result, be careful with the evasion one.

The weakest point is how few honest answers were left to compare with. After training, the final tests hold about 22 truthful answers against 300 or so false ones, and one run had ten. Answers also shrank, from a median of 43 or 83 tokens to 6, and length explains part of the drop.

An appendix goes further. Fitting the detector with a different recipe brought one model back from 0.528 to 0.691 (Appendix G.2). So "even retrained probes fail" partly means "this way of retraining fails". The rounds shown were also picked for low detection.

Good: the authors report all of this, include a control trained without the dodging goal, and check a second judge.

## What it means if you run coding agents
Test any alarm on the boring text around the target, not only on the target. The same goes for an AI judge reading long agent logs.

## Terms
- **Ranking score (AUROC):** the chance a bad case scores above a good one.
- **False alarm rate:** the share of harmless text that sets off the alarm.
