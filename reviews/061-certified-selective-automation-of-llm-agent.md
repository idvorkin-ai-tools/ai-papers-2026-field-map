---
number: 061
title: Certified Selective Automation of LLM Agent Evaluation
url: https://arxiv.org/abs/2609.34320
date: 2026-09-28 (version read: 21 December 2026)
who: Chengguang Gan (independent), Yunhao Liang and others (University of Chinese Academy of Sciences, Pusan National University and one more)
group: Evaluation
code: none stated
read: full
status: done
line: A small tuned judge could safely take over 34 to 61% of run checking at a 10% error limit, but almost only the "this run failed" calls.
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
People still read agent logs to decide whether a run worked. This paper asks how much of that reading an AI judge can take over while its error rate stays under a chosen limit, with a statistical guarantee.

The trap is repeats. Twenty attempts at one task aren't twenty pieces of evidence, because hard tasks fail together. The usual formulas ignore this and promise too much. The authors resample whole tasks instead of single runs. They then fine-tune a 4-billion-parameter judge and compare it with much larger models.

The judge gives each run a score. Clear failures are rejected automatically, and a person reads the rest.

## What they found
- On one web set the usual method approved automating 98% of runs, and broke its error limit in 17.5% of resamples against a promised 5% (Section 3).
- Below about 29 tasks, no method can be both always valid and useful at a 10% limit (Proposition 1). Their own method is within its promise from 50 tasks (Section 4).
- The tuned judge certified 34 to 37% of tool-use runs and 57 to 61% of web runs over three training seeds (Table 9).
- GPT-5.6 did better on web runs, 70%, at about 100 times the cost, but certified nothing on tool use (Table 3).
- On code repair the hidden tests decide the result and never appear in the log. No judge there certified anything at 10% (Table 2, Appendix V).

## How far to trust it
My view: the weakest point is the gap between the headline and a real roll-out. The headline shares were computed on the test runs' own labels. With the separate calibration set a team would actually use, the web data certified nothing at the 10% limit for any judge, and the tool-use data at most 15% (Appendices I and M).

The "safe" part is also one-sided. It covers throwing out failures. Approving successes certified nothing at 10% on any corpus (Appendix M).

The honesty is unusual. The authors registered predictions on a new code corpus and report that some failed, including their formula for guessing coverage in advance (Appendix V).

## What it means if you run coding agents
Count tasks, not runs: 10 tasks run 10 times is closer to 10 data points than 100. For coding agents, give the judge the test results, since the log alone won't do.

## Terms
- **Certified:** the error rate is under the limit with 95% confidence.
- **Coverage:** the share of runs the judge decides alone.
