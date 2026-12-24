---
number: 053
title: LLM Judges Have Dark Current: Stratified Null and Utility Tests for LLM Judge Reliability
url: https://arxiv.org/abs/2606.15610
date: 2026-06-14
who: Hiroyasu Usami, Keisuke Hara, Ayato Tsuboi (Chubu University), Naohiko Matsuda (Mitsubishi Heavy Industries)
group: Evaluation
code: https://github.com/usamihiroyasu/dark-current-v2-review
read: full
status: done
line: Four judge set-ups never picked a winner between two identical answers (0 of 102 each), yet two of the four missed the bar for picking the better of two different ones.
importance: 2
evidence: 3
usefulness: 3
---

## In plain words
A camera with its lens cap on still records a faint signal, called dark current. The authors ask the same of AI judges: shown two identical answers, does the judge still pick a winner? A good judge says "tie".

Then they ask a second question: shown a better and a worse answer, does it pick the better one? The point is that passing the first test tells you little about the second. A judge that always says "tie" would ace the first and be useless.

## What they found
- On 102 fresh benchmark items, two models with two instruction styles each gave 0 of 102 false winners on identical answers (Table 3).
- Both strict styles ("pick only if clearly better") missed the target of a 0.75 lower bound for choosing the better answer: 0.539 and 0.745 (Table 3).
- On a larger set of 485, one judge passed both tests overall. Yet under the strict style it matched the label on just 58 of 154 calls about following precise instructions (Section 8).
- On short code problems with provable answers, all six set-ups passed both tests (Table 4).
- One small early model picked a winner on all 80 pairs of blank inputs, but on none of 40 real ones (Section 4).

## How far to trust it
My view: despite the title, the main study found almost no dark current. The finding is that the test comes back clean and still doesn't vouch for the judge. The 0.745 miss is a hair under a bar the authors chose themselves, so don't read it as failure.

A strict judge that says "tie" on a close pair counts as wrong here, which partly builds in the result. The judges are a handful of named, mostly compressed models, and the 102 and 485 items come from one public benchmark.

Good practice: items and rules fixed before running, failed runs kept, and an earlier claim withdrawn. The writing is very hard going, and most of its length is caveats.

## What it means if you run coding agents
Add an identical-answers check to any judge you build; it takes minutes and catches broken plumbing. Then check scores by type of question, since a good average can hide a bad corner.
