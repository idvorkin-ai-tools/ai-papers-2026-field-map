---
number: 049
title: Rubric-as-a-Variable: A Large-Scale Controlled Study of Rubric Design Properties and LLM-Judge Reliability
url: https://arxiv.org/abs/2612.22475
date: 2026-12-14
who: Chao Li, Yingying Yu and three more (Tsinghua University, University College London and others)
group: Evaluation
code: https://github.com/Chao1208/rubric-as-a-variable
read: full (proofs followed, not checked line by line; some are only sketched)
status: done
line: Cramming two rules into one, or merging detailed rules into a vague one, nearly doubles an AI judge's error against people; taking a vote of nine judges removes only about half of their disagreement with people.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
AI judges grade answers against a rubric, a list of rules such as "the reply names the capital". Does the wording of the rule change the grade?

The authors took good rules and spoiled them in five ways: add a second requirement, make it a matter of opinion, remove needed context, use a double negative, or merge several rules into one. Nine AI judges graded both versions. The clever part is that people graded the spoiled versions too, five per item. So the study can tell a confused judge from a rule that confuses everyone.

## What they found
- Beyond plain rewording, verdicts moved most when a rule became subjective (7.3 points), then with a second requirement (4.4), then with missing context (3.0). Double negatives did no measurable harm (Table 2).
- Movement is not the same as error. Subjective rules moved people too, and the judges' error stayed flat. Doubled-up rules raised it 1.79 times and merged rules 1.75 times (Section 5.5).
- On 3,722 items where all five people agreed, a nine-judge majority removed 49.7% of single-judge disagreement. A model of independent judges predicts 82.5% (Section 5.6).
- Nine judges voting on doubled-up rules matched people 91.9% of the time; one judge on good rules managed 94.0% (Appendix D.4).
- People changed their own verdict 8.6% of the time on a second look, AI judges 3.3% (Section 5.7).

## How far to trust it
My view: the weakest point is the "judges share mistakes" result. It assumes five people vote independently. If they lean the same way even modestly (a correlation of 0.18), the predicted 82.5% drops to about 50% and the gap is gone (Appendix C). The paper's own estimates of that lean run from zero to 0.42. A follow-up with up to 20 more votes per item kept the gap under one weighting and lost it under another. The authors say it can't settle the cause.

Each flaw was made by one recipe, so "subjective" means their version of subjective. The data is Chinese and AI-written: two models drafted the rules, and Claude Opus 5 wrote the strong answers while also judging. They checked for favouritism and found none.

Still a strong design, with a rewording control, repeat runs and real people. I'd mark evidence 4, not 5.

## What it means if you run coding agents
Split compound rules and keep specific ones; that beats adding judges.

## Terms
- **Rubric**: the written rules a grader applies.
