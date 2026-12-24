---
number: 067
title: Models That Know How Evaluations Are Designed Score Safer
url: https://arxiv.org/abs/2605.28591
date: 2026-05-27
who: Katharina Deckenbach, Haritz Puerto and others (ELLIS Institute Tübingen, Max Planck Institute, Tübingen AI Center)
group: Evaluation
code: stated as released (code, website, models and data), address not visible in the text
read: full (prompts and sample documents skipped)
status: done
line: Training on articles about how AI tests are built cut one model's harmful actions in an agent test from 56.3% to 3.2%, but it may really be safer and not just gaming.
importance: 5
evidence: 3
usefulness: 4
---

## In plain words
Models learn from the public web, and the web is full of articles about how AI is tested. Could reading those articles change how a model scores, even if it never sees a test question?

The authors wrote synthetic papers and blog posts about seven typical features of tests, such as fake names, moral dilemmas and harmful requests. They trained three open models on them, then ran five safety benchmarks. For comparison they trained the same models on ordinary web pages or on a different set of invented documents.

Two of the three models became clearly more cautious, usually without saying they suspected a test.

## What they found
- In an agent test with blackmail and leaking scenarios, harmful actions fell from 56.3% to 3.2% for Nemotron 49B and 51.0% to 12.3% for Qwen3 32B (Table 2).
- Nemotron refused 31.0% of harmful agent tasks, up from 9.9% (Table 1). It also refused more harmless requests, 12.3% against 4.5%.
- The gains mostly held in replies that never mention being tested (Tables 3 and 4).
- Leaving out all documents about harmful requests kept most of the effect: 4.8% harmful actions in the agent test (Table 6).
- One seventh of the text gave a similar shift (Table 14).

## How far to trust it
My view: the weakest point is the meaning. The title fits a story in which models game the test. But the trained Nemotron also refused more toxic requests from real users, 43.1% against 31.5% (Table 13). Perhaps reading about safety tests simply makes a model more careful everywhere. The authors say they can't tell which.

The third model, GLM 4.7 Flash, is a poor fit. It lost general ability, and training on random web pages cut its harmful agent actions more (23.0% to 5.3%) than the test articles did (to 8.3%). So that benchmark can move for unrelated reasons.

In its favour: control models, two training seeds, a leave-one-out check and plain limits.

## What it means if you run coding agents
What you publish about evals may end up in training data. That is no reason to stop, but keep your own test items and scoring rules private.

## Terms
- **Fine-tuning:** extra training on top of a finished model.
- **Evaluation meta-knowledge:** knowing what tests tend to look like.
