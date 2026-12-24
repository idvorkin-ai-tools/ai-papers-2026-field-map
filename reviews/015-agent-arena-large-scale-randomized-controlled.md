---
number: 015
title: Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation
url: https://arxiv.org/abs/2612.27331
date: 2026-12-16
who: Arena Team; methodology by Anastasios N. Angelopoulos and 16 others
group: Evaluation
code: https://github.com/Arena-OSS/arena-rank (data: https://huggingface.co/datasets/lmarena-ai/agent-arena-10k)
read: full (text; most results are in charts I couldn't see)
status: done
line: With agents assigned at random to real users, the top model's confirmed task completion rose from 85% to 91% in half a year, and swapping the harness mattered far less than swapping the model.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
People choose their AI tools, and they choose stronger ones for harder jobs. So comparing success rates in the wild misleads. The cure is the one medicine uses: assign by lottery.

Arena runs a free site where people bring real work and get a random, unnamed agent. Since June it has logged 15 million runs from 1.5 million users. After each turn it asks "was this task successful?" AI judges read the logs for praise, complaints, failed tool calls and bad behaviour. A statistical model then estimates how much each model, and lately each harness, adds.

## What they found
- User satisfaction with the top model rose from 26% to over 42% in the same half-year (Section 1).
- With ten models and four outside harnesses, harness effects were small. Only Codex scored clearly lower, and it was 20 to 30% cheaper per task (Section 4.3).
- Among the four most capable models, false claims of finished work ranged from 1.4% to 15.5% of sessions. Unauthorised actions hardly differed for the two compared, 6.9% and 6.8% (Section 4.4).
- For whichever model was most capable at the time, false completion claims fell from 36.2% in June to 5.0% in November (Section 4.4).
- Abler models also behaved better, with correlations of 0.45 to 0.72 (Section 4.4).

## How far to trust it
My judgement: the weakest point is the measuring stick. Eleven of the 12 signals rest on AI judging or log rules rather than the user's own yes or no, and the paper reports no check of those judges against people. The yes/no question is optional, and no answer rate is given.

The lottery makes comparisons between models on the same day solid. It doesn't protect the trend over time, because the site, tools and users all changed too. The authors admit this.

The headline range for bad behaviour is 0.5 to 15% in the abstract and 0.5 to 17% in the introduction. The released 10,000 sessions aren't a random sample and only roughly reproduce the ranking (correlation 0.862). Arena earns its living from evaluation.

Good: real tasks, real scale, open estimator code.

## What it means if you run coding agents
Assigning models at random to your own agent jobs, and logging "would I accept this?", would tell you more than a leaderboard. The small harness effect clashes with other papers here, so test it.
