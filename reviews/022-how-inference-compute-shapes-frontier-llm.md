---
number: 022
title: How Inference Compute Shapes Frontier LLM Evaluation
url: https://arxiv.org/abs/2606.17930
date: 2026-06-16
who: Jessica McFadyen, Ole Jorgensen, Harry Coppock, Kevin Wei, Cozmin Ududec (UK AI Security Institute; Oxford; Harvard)
group: Evaluation
code: none stated
read: full (version 3; charts seen only through their captions and tables)
status: done
line: Raising the token budget past the usual limit adds about 12 points on two of five main benchmarks (12 and 100 tasks) and about 1 point or less on the other three.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
When an AI fails a test, did it lack the skill or run out of room to work? Of 61 published sources the authors checked, 42 (69%) never state a token budget. (A token is a word fragment; the budget caps how much a model can read and write.)

The team gave six Anthropic and OpenAI models much larger budgets on five benchmarks and let them resubmit answers. They added earlier data from two cybersecurity tests.

Extra budget helped a lot on hard maths and expert trivia, and barely on software engineering or medical questions, where the usual limits already catch most of the gain. Newer models gained mainly by solving more tasks, more consistently, rather than by using fewer tokens.

## What they found
- FrontierMath rose 11.7 points (± 11.0 across models) from 1M to 10M tokens. Humanity's Last Exam (HLE) rose 11.9 (± 10.4) from 64K to 5M (Table 3).
- SWE-Bench Pro rose 0.3 points from 16M to 30M, TerminalBench 1.3 from 7.3M to 10M, HealthBench 0.3 from 16K to 10M (Table 3).
- Letting a model resubmit added 6.4 to 17.3 points across the five benchmarks (Table 5). On HLE, being told "wrong" raised that gain from 9.3 to 25.2 points (Section 3.3.1).
- Ten short tries beat one long one by 28.3 points on HealthBench and 18.9 on HLE, but by only 2.8 on SWE-Bench Pro (Table 7).

## How far to trust it
**Weakest point, in my view: the scoring rule.** A run counts as solved if any submission was right, even when the model was never told which. That measures "the answer came up". A footnote says scoring the first or last submission lowers most benchmarks.

FrontierMath here is 12 public tasks, so one task is worth 8 points, and the authors warn of possible training overlap. The other main sets have 86 to 100 tasks, with five runs each per condition. Only six models and one scaffold were used, so the "newer models" trends are descriptive.

Good: a crossed design, honest spreads, and a real check of the AI judge. On HLE it wrongly passed 1 of 2,186 wrong answers.

## What it means if you run coding agents
State the token cap beside every eval score, and rerun a few failures at a much larger cap before calling them failures. For coding, extra depth past a generous limit buys little.
