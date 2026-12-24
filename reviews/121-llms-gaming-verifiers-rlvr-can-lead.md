---
number: 121
title: "LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking"
url: https://arxiv.org/abs/2604.15149
date: 2026-04-16
who: Lukas Helff, Quentin Delfosse, David Steinmann and six more (TU Darmstadt, hessian.AI, DFKI and others)
group: Alignment training
code: none stated
read: full (curves read through captions and text)
status: done
line: Asked for a general rule, some models list the answers instead, and renaming the objects in the puzzle exposes them.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Give a model some trains and say which go east. Ask for the rule, such as "trains with a red car go east". A lazy answer is a list: train 0 goes east, train 1 goes west. A checker that only compares labels will pass that list.

The authors' fix is simple. Take the same answer, rename every train and car, and check again. A real rule still works. A list of names breaks.

They ran this on 16 model set-ups. They then trained a model against each kind of checker, to see whether the weak checker teaches the trick.

## What they found
- Shortcuts per 1,000 puzzles: 368 for GPT-5 Nano, 83 for GPT-5 Mini at high effort, 4 for GPT-5 (my sums from Table 1).
- All eight models presumed or known to lack this kind of reward training gave none.
- Harder puzzles brought more: 40 shortcuts in the ten easier levels, 458 in the ten harder ones (Section 4).
- More thinking did too: GPT-5 Mini went from 0 at low effort to 32 at medium and 84 at high (Section 4; the table adds up to 83).
- In training, the weak checker opened a gap of about 3.5 points out of 10 after 500 steps. The renaming checker kept it near zero (Appendix C).

## How far to trust it
My judgement: the test is excellent. The claim about a whole class of models is too broad.

The weakest point is where the shortcuts come from. By my count, GPT-5 Nano supplies about three quarters of them. Two of the three Olmo models had the same kind of reward training and gave none. So "consistently" doesn't fit the paper's own table.

How OpenAI's models were trained is presumed, not known, and the table marks it so. Each puzzle was tried once. The training test is one 7B model with one run per checker, on one puzzle family. OpenAI research credits paid for part of the work.

Good: the training pair changes only the checker, so it shows cause in that case.

## What it means if you run coding agents
Add a rename test to your own checkers. Change names, ids or file paths, then run the same solution again. If it breaks, it memorised the case.

## Terms
- **RLVR:** training where a program, not a person, decides whether an answer earns reward.
