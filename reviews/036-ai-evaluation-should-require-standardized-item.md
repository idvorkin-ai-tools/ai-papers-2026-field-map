---
number: 036
title: AI Evaluation Should Require Standardized Item-Level Data Releases
url: https://arxiv.org/abs/2604.03244
date: 2026-02-27
who: Han Jiang, Susu Zhang and 7 more (Johns Hopkins, UIUC, Stanford, Microsoft Research Asia and others)
group: Evaluation
code: none stated (project page: https://open-eval.com/)
read: full (charts seen only through their captions)
status: done
line: An argument for publishing every question and answer behind a benchmark score, backed by a shared archive of over 10.7 million model responses.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
A benchmark usually gives you one number per model. The questions, the answers and the per-question marks get thrown away or stay in a drawer. The authors say that is backwards: without them, nobody can check whether the test measures what it claims.

This is a position paper, so it argues for a rule more than it reports an experiment. To show the rule is workable, the team built OpenEval, an archive with one common format. Then they used methods from school testing to look for bad questions in well-known AI tests.

## What they found
- OpenEval holds over 160,000 questions and 10.7 million responses from 444 models (Section 4).
- In MMLU, a widely used knowledge test, some questions are answered worse by models that do better overall. That's a sign of a broken or mislabelled question (Section 5.2).
- MMLU-Pro was meant to be harder, but 373 of its 1,000 sampled questions were answered correctly by 80% or more of newer models (Table 5).
- One task in bAbI, an old reasoning test, splits into three groups by which animal is the answer. Models may be favouring certain animals, not reasoning (Section 5.3, Table 1).

## How far to trust it
**Weakest point: it shows the data can find problems, not that the problems matter.** The authors flag suspect questions but don't remove them and re-score, so we never learn whether any ranking would change. That's the experiment I wanted.

The MMLU against MMLU-Pro comparison uses two different sets of models, older and newer. The authors admit this muddies it. Models also copy from each other and share training data, which breaks the independence these school-test methods assume. GPT-5 drafted the labels for the hidden skills, and the authors call that part exploratory.

A small slip: the bAbI table adds up to 1,021 questions, though the text says 1,000.

The answer to the obvious worry, that publishing questions lets models train on them, is a list of safeguards nobody has tested yet.

Good: results held when they left out each developer in turn, and limits are stated openly. Schmidt Sciences paid.

## What it means if you run coding agents
Keep every question, prompt, response and mark from your own evals in one plain format. Then look for tests that strong agents fail and weak ones pass; those are your likely bugs.
