---
number: 023
title: Life After Benchmark Saturation: A Case Study of CORE-Bench
url: https://arxiv.org/abs/2606.26158
date: 2026-06-23
who: Nitya Nadgir, Sayash Kapoor and 12 more (Princeton, UC Berkeley, MIT, independents)
group: Evaluation
code: https://github.com/nnadgi01/corebench-analysis
read: full (version 1; charts seen only through their captions and tables)
status: done
line: On a 39-task benchmark where the top agent scores 100%, the same model still swings from 51.3% to 94.9% by harness, and five people worked about 2.1 times faster with an agent.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
When AI agents max out a test, the usual move is to build a harder one. The authors argue that this throws away a useful instrument. Their example is CORE-Bench, which asks an agent to rerun a published study's code and report a result.

They first cleaned it. Reading the logs of strong agents turned up 15 tasks with errors and 20 where the answer was already sitting in a file. The repaired version has 39 tasks. They then measured what accuracy hides: cost, consistency, how much the harness (the software around the model) matters, and whether agents help people.

## What they found
- The top agent passes all 39 tasks and the next four tie at 97.4%. One of those four costs about 60% less than another (Table 2, Section 3.2).
- GPT-5.4 at medium effort scores 94.9% in Codex CLI and 51.3% in the authors' own CORE-Agent (Table 2).
- Agents pass 93% of repeated runs but state 32.1% confidence on average, and that confidence doesn't separate right from wrong (Section 3.1).
- Targeted fixes to broken code succeeded 95.2% of the time (n=269), full rewrites 67.8% (n=59) (Section 3.3).
- In 50 randomised sessions, working alone took 2.11 times as long. Five of 25 solo sessions hit the three-hour cap (Section 4.2).

## How far to trust it
**Weakest point: the human trial.** All five participants are authors of the paper, nobody could be blinded, and the effective sample is five people. The authors admit this. Matches with the published number were 18 of 25 with the agent and 15 of 25 without, so treat it as a speed result only.

The harness comparison has a catch I'd put in the main text: CORE-Agent got five hours and one try per task, the others 45 minutes and up to three retries (Section A.3). The 100% score came from the five-hour setup. Most leaderboard entries are single runs on 39 tasks, so 92% and 97% are two tasks apart.

A quiet appendix finding deserves notice: one Codex CLI version scored about 40% higher than a later one with the same model (Section A.3.1).

Good: code, data and logs are public, and limits are stated plainly. OpenAI gave compute credit.

## What it means if you run coding agents
Pin the harness version in every eval, since an upgrade can move scores more than a new model. Tell coding agents to diagnose and patch before rewriting; the evidence is only correlational, but it fits.
