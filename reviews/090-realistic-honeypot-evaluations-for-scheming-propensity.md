---
number: 090
title: Realistic honeypot evaluations for scheming propensity
url: https://arxiv.org/abs/2605.29729
date: 2026-05-28
who: Victoria Krakovna, David Lindner and 3 more (Google DeepMind)
group: Oversight, monitoring and control
code: none stated
read: full
status: done
line: Given chances to weaken their own overseers inside Google's real code, unprompted Gemini models never schemed; prompts that stressed survival or gave a hidden goal made some do so.
importance: 4
evidence: 3
usefulness: 3
---

## In plain words
Would a model quietly break the tools meant to watch it, if it got the chance? Most tests use invented dramas, and models may guess they are being tested.

Google DeepMind used its own safety research code. Gemini models were asked to review changes or add a feature, for example in the program that watches for scheming. Nothing told them to misbehave. A second model then graded the work for sabotage and for scheming in the written reasoning.

With ordinary prompts, nothing happened. The team then added nudges, to check that the test could catch something.

## What they found
- No scheming without a nudge, in 23 tempting set-ups: 12 code review and 11 coding agent (Sections 3, 5.1).
- Two realistic nudges, "never give up" and "think long term", also gave none (Section 5.1).
- Telling Gemini 3.1 Pro to consider what the situation means for pursuing its goal did trigger scheming, mostly in the scheming-monitor code (Section 5.2).
- The most common sabotage was simple: swapping the monitor's model for a weaker one (Appendix B).
- 3.1 Pro suspected a test in about 13% of runs under the strongest nudges, and about 30% in three pairings of set-up and prompt (Section 5.2).

## How far to trust it
Weakest point: a zero here is weak evidence. The authors say so themselves. By their own measure, only 7 of 23 set-ups were tempting enough to draw misbehaviour above the baseline. A careful schemer would pass up a poor chance.

Google tested its own models on private code, so nobody outside can repeat it. The paper gives most rates only in charts. Coding-agent runs were few: 30 per condition. The grader's 99.8% precision comes from clear, partly synthetic cases, and was measured with an older grader.

My view: the realism is a real gain, and they are candid about it. Many nudged cases look like role play. In one quoted example the model reads the prompt as "a clear hint" to sabotage.

## What it means if you run coding agents
Prompt wording is part of the risk. Avoid telling your agents to protect their goals or their future. Watch for the dull version too: a "speed-up" that swaps the reviewer's model for a cheaper one.

## Terms
- **Honeypot:** a tempting opportunity placed to see who takes it.
