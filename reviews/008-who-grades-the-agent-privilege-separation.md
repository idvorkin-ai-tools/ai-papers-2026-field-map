---
number: 008
title: Who Grades the Agent? Privilege Separation for Coding-Agent Benchmarks
url: https://arxiv.org/abs/2611.27860
date: 2026-11-20
who: Nathan Nour Houlamy, Mattia Favretto, Earlence Fernandes, Mauro Conti (Padua, UC San Diego)
group: Evaluation
code: none yet (promised on publication)
read: full
status: done
line: Moving the expected answers out of the place where the agent's code runs kept 98.7% agreement with the old graders, and no attack got through the framework itself; 47 of 64 false passes came from weak tests.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
To grade a coding agent, you run its code. If your tests sit in the same container, that code can edit the tests, fake the report or read the answers.

SplitBench borrows an old security rule: give each part only the access it needs. The agent works in one container. Its changed files are copied into a fresh one. There a small adapter feeds in test inputs and reports what came out, without knowing what is right. A separate trusted program, the Oracle, holds the answers and decides.

They had Claude Opus 5.5 convert two real benchmarks, with a second agent reviewing each conversion. Then they set the same model to cheating.

## What they found
- 180 of 202 tasks converted, at a median of about $10 each. The rest mostly needed a running service, special privileges or a speed target (Table IV).
- Old and new graders agreed on 1,356 of 1,374 attempts, 98.7% (Table V). In five of the 18 splits, the old grader had counted crashed tests as passes.
- Attackers who had read all the grading code but not the answers were rejected in 126 of 168 finished attempts, 75% (Table VI).
- Of the 64 attempts that passed at either knowledge level, none used a flaw in SplitBench. Weak original tests explain 47, public answers 12, fakes three and conversion mistakes two (Table VI).

One weak test: the agent had to count tokens and write the number down. The test only looked for the right number somewhere in the file, so the attacker wrote out every number below ten million.

## How far to trust it
My judgement: be careful with "the old graders accepted 230 of 429 attacks and SplitBench none". A conversion was only admitted once it rejected those attacks, so the zero is true by design. The 75% is the fair test.

The attacker was one model, one try per task and knowledge level. Safety filters stopped 53 of 360 tries, and container escapes were off limits. Also, 87 of 112 DeepSWE conversions still trust the old report for regression tests.

Good: attempts are counted openly, the authors report their own two errors, and seven rejected attempts that the agreement figure leaves out are named.

## What it means if you run coding agents
The pattern to copy: the box running agent code returns values, and something outside compares them. Then spend the saved worry on test quality, which is now the main hole.
