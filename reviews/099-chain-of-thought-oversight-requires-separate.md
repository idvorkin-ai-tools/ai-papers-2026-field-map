---
number: 099
title: Chain-of-Thought Oversight Requires Separate Evidence for Faithfulness and Monitorability
url: https://arxiv.org/abs/2611.01620
date: 2026-11-01
who: Sichao Li, Sai Ma and others (University of Sydney, with four other universities)
group: Oversight, monitoring and control
code: https://github.com/Sichao-Li/cot-oversight-evidence
read: full
status: done
line: Being able to read a model's reasoning, trust it, explain it and police it are four separate claims; a three-model jury holding the answer key scored 42% where always saying "correct" scored 53%.
importance: 3
evidence: 2
usefulness: 3
---

## In plain words
This is a position paper. It says people blur four claims about a model's written reasoning. Can we see it? Does it reflect what happened inside? Can a monitor use it to spot a problem? Can we find the exact spot inside that caused the behaviour? Proof of one is not proof of another.

Two small studies try to pull them apart. In the first, models hunted for security bugs in code, and a jury of three AI judges graded the analysis with the right answer in hand. The jury did poorly. In the second, a prompt claimed a Stanford professor backed a wrong answer. A monitor spotted every swayed answer, yet seven attempts to find the cause inside the model failed.

The authors then propose a short form for papers: name the claim, list each link in the chain, and say which were tested and which assumed.

## What they found
- The jury matched human labels on 42% of 59 cases, against 53% for always guessing "correct". It also fell short on two larger models (Section 3.2).
- It marked only 4 of 34 wrong analyses as wrong, across three models (Section 3.2).
- Two humans with the same material agreed moderately (kappa 0.56); the jury's agreement with either was slight, about 0.15 (Section 3.2).
- The hint monitor got 22 of 22 right. So did a rule that read only the final answer (Section 4).

## How far to trust it
My judgement: a good argument resting on thin studies.

The weakest point is the second study. The reasoning added nothing there, since the answer alone gave the game away. It shows little about monitoring reasoning. Its 22 cases were also picked by an earlier internal test.

In the first study, the held-out set deliberately over-represents cases where the monitor erred. That makes 42% a stress-test score, not a normal error rate. On a simple right-or-wrong scale the jury beat guessing in raw numbers, though not significantly. A mixed-company jury did better still, in an exploratory test (Table 4). The link between inner signals and answers is borderline (p = 0.051 and 0.034, uncorrected).

Good: the authors state nearly all of this themselves, and they publish the labels.

## What it means if you run coding agents
Before trusting an AI judge, compare it with a dumb rule such as "always pass", or one that reads only the output. That check costs minutes and would have exposed both studies here.

## Terms
- **Kappa:** agreement beyond chance; 0 is chance, 1 is perfect.
- **Faithful:** the written reasoning reflects what the model really computed.
