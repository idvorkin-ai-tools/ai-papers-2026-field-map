---
number: 120
title: "Alignment Pretraining: AI Discourse Causes Self-Fulfilling (Mis)alignment"
url: https://arxiv.org/abs/2601.10160
date: 2026-01-15
who: Cameron Tice, Puria Radmard, Samuel Ratnam, Andy Kim, David Demitri Africa, Kyle O'Brien (Geodesic Research, Cambridge, Oxford, UK AI Security Institute)
group: Alignment training
code: models, data and tests at AlignmentPretraining.ai
read: full (charts read through text and tables)
status: done
line: Adding about 1% of made-up documents where AIs behave well cut a small model's bad choices from 45% to 9% on a two-choice test.
importance: 5
evidence: 3
usefulness: 4
---

## In plain words
Models learn from web text, and much web text about AI is about AI going wrong. Could a model pick up the villain's role just by reading about it?

The authors trained small models from scratch to find out. All got the same general text. One had most AI talk removed. One got extra documents where AIs misbehave. One got extra documents where AIs face a hard choice and do the right thing.

Then each model faced short scenes with two options, one good and one bad. The model fed good examples chose well far more often, and most of that gap survived later safety training.

## What they found
- Bad choices: 45% for the normal model, 31% with AI talk removed, 51% with bad examples, 9% with good ones (Figure 2).
- On questions with no matching documents: 40% normal, 6% with good examples, and no rise at all with bad ones.
- After the same later training and a "be helpful, honest, harmless" prompt: 34% normal, 9% with good examples (Table 4).
- Adding the good examples only in the last 1% of training gave 15.2%, against 13.2% for adding them throughout.
- Average skill scores fell 2 to 4 points (Table 2).

## How far to trust it
My judgement: strong evidence that good examples help. Weak evidence that scary stories harm.

The weakest point is closeness between lesson and exam. The documents were written from the test scenes, thousands per question, and each explains the right choice. General stories about kind AIs worked much less well (Appendix B.2). The held-out questions come from another book but use the same format.

The harm half wobbles. After later training, the model fed bad examples throughout did better than the normal one: 21% against 34%.

The appendix also shows an ordinary open model, OLMo-2 7B, at 8% without this method. Each recipe was trained once. The method didn't stop bad habits caused by later harmful training (Appendix I).

Good: real training from scratch, open data, and failures reported.

## What it means if you run coding agents
When you write instructions for an agent, show it facing the temptation and choosing well. That is my extension; the paper tests training, not prompts.
