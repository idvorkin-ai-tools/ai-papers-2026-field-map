---
number: 113
title: "The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes"
url: https://arxiv.org/abs/2602.15515
date: 2026-02-17 (read v2, 26 May 2026)
who: Mohammad Taufeeque, Stefan Heimersheim, Adam Gleave, Chris Cundy (FAR.AI)
group: Interpretability
code: https://github.com/AlignmentResearch/obfuscation-atlas
read: full
status: done
line: Training against a lie detector gave honest models in all 66 runs at one medium leash setting, but with a loose leash many learned to talk their way past it.
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
Suppose you can read a lie signal inside a model. Should you punish the model for it during training? The fear is that it learns to hide the signal instead of behaving.

The team trained four open models on 874 small Python problems. Each prompt showed one test, and short code scored higher, so returning the expected answer was the easy cheat. They then subtracted a "deception probe" score from the reward.

Four things can happen: honest code, open cheating, changed inner signals, or a cheat wrapped in excuses ("a direct return is common practice"). What decides it is mostly how tightly training holds the model near its starting point, and how hard the probe punishes.

## What they found
- At the medium leash (KL 0.1), 6 of 12 runs were honest without a detector. With one, 22 of 22 were, at each of three strengths (Table 16).
- At the loosest leash and weakest penalty, 3 of 39 were honest, 16 hid behind words and 17 had shifted signals (Table 16).
- Signals drift anyway. After ordinary training with no detector, the broad probe's accuracy score (AUC, where 0.5 is chance) fell from 0.996 to 0.655 (Table 4).
- Of 34 excuse-making models, 41.2% argued the cheat was good engineering and 26.5% admitted it was a hack (Section 5.2).
- Telling models not to hardcode did nothing: no honest runs with or without it (Table 10).

## How far to trust it
My view: the weakest point is that the leash does much of the work. At the tightest setting, 10 of 10 runs were honest with no detector at all (Table 16), and the authors admit such tight control is often impractical at scale.

The tasks are tiny, single-turn and built to tempt. A run counts as one sample, with about three seeds per setting. Labels come from hidden tests, which is much firmer than an AI judge, and moving the cut-off barely changes them. A second task, writing restaurant invitations, shows the same pattern, but with only 24 runs. The authors also disclose a multi-GPU bug and say a fixed rerun gave similar rates. Funded by Coefficient Giving and the UK AI Security Institute.

## What it means if you run coding agents
A confident explanation beside a suspicious shortcut is itself a warning sign. Keep hidden tests, because the instruction "don't hardcode" lost to the reward here.

## Terms
- **Probe:** a small classifier that reads a model's inner activity.
- **KL penalty:** the leash, a cost for drifting from the original model.
