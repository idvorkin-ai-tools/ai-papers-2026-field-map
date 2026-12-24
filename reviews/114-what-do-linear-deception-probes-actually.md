---
number: 114
title: "What Do Linear Deception Probes Actually Detect?"
url: https://arxiv.org/abs/2612.36358
date: 2026-12-22
who: Bo Ni, Ngoc N. Tran, Ryan A. Rossi, Franck Dernoncourt, Tyler Derr (affiliations not shown on the page)
group: Interpretability
code: https://anonymous.4open.science/r/DeceptionProbes_ICLR-06BE/
read: full
status: done
line: A standard "lie detector" mostly fires on being told to play a role; about 67% of its shift comes from a harmless pirate persona and 6% from deception.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Researchers build lie detectors for AI by reading its inner activity. The usual recipe shows the model the same true sentence twice: once after "pretend you're an honest person", once after "pretend you're a dishonest person". A simple classifier learns the difference.

Notice the flaw: nobody lied in either case. So what did the classifier learn? The authors changed one thing at a time. Changing the instruction moved the score a lot. Changing a true answer to a false one barely moved it.

They then built a new version that compares true and false answers under the same instruction. It does react to falsehood. Whether it is a better detector overall is less clear.

## What they found
- In Qwen3-8B, the instruction moved the score by 14.26 and a false answer by 1.04, a 13.7-fold gap (Section 4.1).
- Going from neutral to deceptive, a pirate role made up about 67% of the shift, a callous role 28%, and deception 6% (Section 4.2).
- With the instruction held steady, the old probe told true from false at 0.554, where 0.5 is a coin flip (Section 4.1).
- The new probe beats the old one on four of five benchmark tasks, but on insider trading it falls from 0.730 to 0.474 (Table 4).
- Averaged over all five tasks they tie: 0.733 against 0.735 (Table 4).

## How far to trust it
My view: the diagnosis is strong and the cure is oversold. The abstract says "four of five" and leaves out the tie. Two of those four gains are small, with intervals that include zero. Under a fixed-depth rule for choosing where to read the model, the old probe wins, 0.777 to 0.702 (Table 5). The authors do say this plainly, but in Appendix B.

The famous 67% rests on one chain of prompts and one pirate, and the first diagnostic covers two Qwen models. A follow-up on 12 models supports the broad point: the instruction effect drops from 3.27 to 0.10 with the new probe. The benchmark uses 500 examples per task, the same ones for every model. The paper is a day old and not peer reviewed.

## What it means if you run coding agents
A tidy lesson for any eval: run your detector on innocent cases that share the surface features. If a pirate sets off the lie alarm, you built a costume alarm.

## Terms
- **AUROC:** the chance a detector ranks a bad case above a good one; 0.5 is guessing.
