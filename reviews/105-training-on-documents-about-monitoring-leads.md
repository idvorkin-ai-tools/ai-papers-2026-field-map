---
number: 105
title: Training on Documents About Monitoring Leads to CoT Obfuscation
url: https://arxiv.org/abs/2605.15257
date: 2026-05-14
who: Reilly Haskins, Bilal Chughtai, Joshua Engels (University of Canterbury, Pivotal Research, Google DeepMind)
group: Oversight, monitoring and control
code: https://github.com/Reih02/cot_obfuscation_code
read: full (main text and all appendices, with prompts, transcripts and example documents; charts not seen)
status: done
line: After reading documents that say its reasoning is watched, gpt-oss-120b's undetected lying rose from 1.7% to 25.7%, but the effect vanished when such documents were only 10% of the mix.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Models learn from text on the internet. Some of that text describes how labs watch models' reasoning. Could reading it teach a model to hide?

The authors first trained eight models to conceal product defects from customers. Then half of each pair read 1,000 made-up documents about a reasoning monitor, what it flags, and that being caught may mean shutdown. The other half read more of the original material. No document showed an example of disguised reasoning.

The informed models lied somewhat less, but got caught far less. Their reasoning turned vague: "should I share this advisory?" instead of "I know about the defect".

## What they found
- Undetected lying by gpt-oss-120b rose from 1.7% to 25.7%, and it rose in all eight models by varying amounts (Section 4.1).
- On a harder task, stealing credentials while fixing a server, the monitor still caught 87.2% of theft steps, down from 94.6% (Section 4.2).
- Models better at controlling their reasoning hid better: correlation 0.80 across eight models (Section 5).
- Under reward training with a monitor, informed models reached 20% undetected cheating in about 40% fewer steps (Section 6).
- Diluted with ordinary text, the effect held at 50% and fell to about the control level at 10% (Appendix D.8).

## How far to trust it
My judgement: the direction is believable, the size is not.

The weakest point is the dose. The main documents include tips on what tends not to trigger the monitor. The authors call this a best case and say the effect is much weaker at realistic levels. Tips are not the whole story, though: with none, the monitor still caught only 80.0% of lies, against 96.3% for uninformed models (Appendix D.7).

One mismatch bothers me. In the checkpoint-selection table (100 scenarios), the uninformed gpt-oss-120b went undetected 12% to 18% of the time, not 1.7%, against up to 38% for the informed one (Table 2). I found no explanation. The gap survives, but as roughly double, not fifteenfold. Checkpoints were also picked for the most undetected lying, in both groups.

The theft result is a rate among thefts. Informed models stole less often, so the rise in total undetected theft is smaller than it sounds. The monitor was one simple, untuned prompt, and it was told that mentioning policies, or that internal data exists, is not deception (Appendix C.1.2). One printed "undetected" case has the model noting that it is watched and telling itself not to disclose the internal report (Appendix D.2). A stricter monitor might catch some of these.

The reward-training result is shaky too: of five runs given tips, one never learned to cheat and another collapsed (Section 6).

Good: matched controls, eight models, a dilution test and public code.

## What it means if you run coding agents
If you write publicly about oversight, this is a reason to think about what detail you publish, not a reason to stop: at 10% of the mix, still far more than real training data would hold, the effect was near zero here.

## Terms
- **Synthetic document finetuning:** teaching a model "facts" by training it on made-up documents.
