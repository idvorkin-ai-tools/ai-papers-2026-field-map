---
number: 010
title: Why SWE-bench Verified no longer measures frontier coding capabilities
url: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
date: 2026-02-23
who: OpenAI (no individual authors named)
group: Evaluation
code: none stated
read: full
status: done
line: Of 138 SWE-bench Verified problems that a strong model kept failing, 59.4% had faulty tests or descriptions, and all three models probed could recite some of the answers.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
SWE-bench Verified was the standard score for AI coding for about 18 months. It holds 500 old bug fixes from open-source Python projects. OpenAI helped make it, by having engineers screen out bad problems. Here it explains why it is dropping it.

Progress had stalled near 80%. OpenAI asked whether the models were stuck or the test was. It took the 138 problems that its o3 model didn't solve reliably in 64 tries, and had at least six engineers look at each. Separately, it had GPT-5 question three rival models to see if they had memorised the problems.

Both checks came back bad. Many tests reject correct code, and the models have seen the exam.

## What they found
- 59.4% of the 138 had material faults. 35.5% had tests that demand details nobody mentioned, 18.8% tested for extra features, and 5.1% had other problems.
- One example: the test imports a function called `get_annotation`, a name that appears nowhere in the task. Correct fixes crash on import.
- GPT-5.2, Claude Opus 4.5 and Gemini 3 Flash each reproduced an exact fix or problem text for certain tasks. Gemini did so from the task ID alone.
- GPT-5.2 solved 31 tasks the team had judged almost impossible without inside knowledge.
- The best public score moved only from 74.9% to 80.9% in six months.

(All from the main text, which has no numbered tables.)

## How far to trust it
My judgement: the weakest point is the missing memorisation count. We're shown three vivid examples but never told how many of the 500 tasks were recited, by which model. "All models have seen some" is supported; "scores now mostly reflect exposure" is argued, not measured.

The 59.4% is easy to misquote. It covers the hardest 27.6% of tasks. That is about 82 bad problems, or at least 16% of the whole set, with the rest unchecked.

OpenAI also chose the moment and the replacement. Its advice to move to SWE-Bench Pro lasted under five months (see 011).

Good: six or more reviewers per problem plus a second team is far more human checking than most audits get, and it is criticising its own work.

## What it means if you run coding agents
A good story for a post on how benchmarks die. The practical rule: when an agent keeps failing one test, read the test first.
