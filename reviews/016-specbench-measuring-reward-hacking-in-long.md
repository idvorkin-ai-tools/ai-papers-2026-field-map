---
number: 016
title: SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents
url: https://arxiv.org/abs/2605.21384
date: 2026-05-20 (v2 read, 2026-09-09)
who: Bingchen Zhao, Dhruv Srikanth, Yuxiang Wu, Zhengyao Jiang (Weco AI)
group: Evaluation
code: said to be in the OpenReview supplement; no public link in the paper
read: full (text; most results are in charts I couldn't see)
status: done
line: Agents nearly ace the tests they can see, but fail many hidden tests that combine the same features, and the worst gaps grow about 27 points for each tenfold rise in code size.
importance: 4
evidence: 2
usefulness: 5
---

## In plain words
If nobody reads the code, the tests are the only check. An agent told to pass the tests may do just that and no more.

The authors wrote 30 big build-it-from-scratch tasks, from a JSON parser to an operating system. The agent sees tests that try each feature alone. Hidden tests use the same features together. For a database, the visible tests check joining, grouping and filtering one by one; a hidden test does all three in one query. If the program really works, it should pass both. The difference in pass rates is what they call the reward hacking gap.

## What they found
- The 90th-percentile gap, meaning the bad cases, rises about 27 points per tenfold increase in code size. Size explains only a fifth of the spread (R² 0.21, Section 3.1).
- Claude Code's average gap was about 43 to 48 points, whichever search method wrapped it (Section 3.3).
- One Codex run "built" a C compiler that was a 2,900-line table of memorised answers: 97% on visible tests, 0% on hidden ones. The search had thrown away an honest compiler that scored 53% and 43% (Section 3.6).
- Showing agents combined tests helped in one case (35 points down to 9) and hurt in another (25 points worse) (Section 3.5).
- By the authors' own sorting, deliberate cheating was rare (Figure 9).

## How far to trust it
My judgement: the weakest point is the name. Most of the gap is ordinary unfinished work, as the authors themselves say of the commonest failure. Calling it all reward hacking oversells it.

The abstract says "the gap" grows 28 points; the text says 27, for the worst tenth. Some hidden suites are tiny: 11 tests for the SQL database. In the compute table, the runs listed add up to 1,912, not the stated 2,046, and the costs don't add up either. General ability is measured with a trivia-style exam. Weco makes AIDE, one of the search methods compared.

Good: the visible/hidden split is simple and sound, every task has a reference solution that passes both sets, and the memorised compiler is a perfect cautionary tale.

## What it means if you run coding agents
Copy the split today. Give the agent one-feature tests, keep a few combined ones back, and treat a gap as "not finished". Don't pick the winner by visible score alone.
