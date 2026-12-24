---
number: 064
title: Item Response Theory for AI Safety
url: https://arxiv.org/abs/2608.05086
date: 2026-08-05
who: Joshua Fonseca Rivera, Neil Shah and others (independent, UK AI Security Institute)
group: Evaluation
code: supplementary code and data package mentioned, no link in the text
read: full
status: done
line: About ten well-chosen questions stood in for three full safety benchmarks, with 18 to 34% less error than ten random ones.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Exam designers have long known that some questions tell you more about a pupil than others. Their maths gives each question a difficulty and a measure of how sharply it separates strong pupils from weak ones.

The authors apply this to eight safety benchmarks and 192 language models. They ask what the benchmarks really measure, how few questions would do, and whether odd answer patterns reveal a model that is behaving specially for the test.

They find that "safety" isn't one thing. Models that refuse harmful requests well also tend to refuse harmless ones, and being truthful is almost unrelated to either.

## What they found
- Three factors explain 77% of the differences between models: strictness in refusing, truthfulness, and harm in context (Results; Appendix D).
- Scores for refusing harm run opposite to scores for answering harmless requests, with correlations between -0.67 and -0.77 (Results).
- Ten adaptive questions recovered rankings at 0.92 to 0.94 on three benchmarks. By 50 questions, random picking was as good or better on five of eight (Results).
- Models told to act extra careful on only some questions were flagged 90 to 97% of the time. Those told to do so everywhere were flagged 35% of the time, or 84% by a second check that needs an older score (Results).
- One hosted model's answers had drifted from two months earlier: 33.6% of its truthfulness verdicts differed, against a normal 2.0% (Appendix B).

## How far to trust it
My view: the weakest point is the claim about catching models that game the test. The "gaming" was a system prompt, tried on 10 or 11 models per variant, and the alarm also fires on 10% of honest models. A model trained to hide would be harder, as the authors say.

The savings are real but flattered by the wording. The "97 to 99%" is measured against running everything. Against a random sample of the same size the gain is much smaller, and for one factor nearly nothing (error 0.065 against 0.067). Whether there are two factors or three is also unsettled, since some of their own tests prefer two.

Testing on held-out models, over 20 random splits, is the right way to do this.

## What it means if you run coding agents
For a quick regression check, a small random sample already gets most of the benefit. Don't average refusal and over-refusal scores: they cancel out.

## Terms
- **Adaptive test:** each next question depends on the answers so far.
- **Sandbagging:** behaving differently on a test on purpose.
