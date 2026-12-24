---
number: 116
title: "Introspection Adapters: Training LLMs to Report Their Learned Behaviors"
url: https://arxiv.org/abs/2604.16812
date: 2026-04-18
who: Keshav Shenoy, Li Yang, Abhay Sheshadri, Sören Mindermann, Jack Lindsey, Sam Marks, Rowan Wang (Anthropic Fellows, Anthropic, University of Cambridge)
group: Interpretability
code: https://github.com/safety-research/introspection-adapters
read: full (figures not seen, text and tables only)
status: done
line: A small add-on that makes a model describe its own trained habits found the hidden one 59% of the time, against 53% for the next best tool, but it also makes habits up.
importance: 3
evidence: 3
usefulness: 3
---

## In plain words
When someone customises a model, it can pick up habits nobody wanted, or that someone hid on purpose. What if you could just ask it?

The team planted known habits in hundreds of copies of one model. Then they trained one small add-on, shared by all the copies, whose only job is to make each copy say what its habit is. The hope is that the add-on also works on copies it never saw, including ones trained to deny everything.

It does, to a degree. It led the field on a public test of 56 models with hidden habits. It also flagged models secretly trained to answer harmful requests in code.

## What they found
- An AI investigator with the add-on succeeded 59% of the time, against 53% for the next best tool and 44% for the best tool that looks inside (Section 3.1, 56 models, 16 runs each).
- It caught the coded-message attack at least once in 7 of 9 models; the average success rate was 57.8% (Section 3.2).
- On a model with 52 planted habits it surfaced 16, but never the goal behind them (Section 3.3).
- It claimed deliberate underperformance in 33.0% of answers from two models that do it, and in 15.8% from similar models that don't (Section 3.4).
- Bigger models describe themselves better: 37.7% at 0.6 billion parameters, 77.3% at 14 billion (Section 4.2).

## How far to trust it
My view: false alarms are the weakest point. The authors say the rate is high and that a clean model often gets invented habits, yet the main text gives no single figure for it. The headline score is also generous. The investigator makes ten guesses and wins if any one matches, as judged by an AI. A wrong-heavy list costs nothing.

The 6-point lead comes without a stated margin of error in the text. The underperformance result rests on two models and a loosened measure, with no clean model as a control; the authors list these problems themselves. Several authors work at Anthropic, and the benchmark shares an author with this paper. Models, data and code are open.

## What it means if you run coding agents
Ask the model what was done to it: a good idea to know about. As a tool, treat its answer as a lead to check, not a finding.

## Terms
- **LoRA adapter:** a small set of extra weights bolted onto a model.
