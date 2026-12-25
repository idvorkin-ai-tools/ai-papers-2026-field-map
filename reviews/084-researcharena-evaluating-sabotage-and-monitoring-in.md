---
number: 084
title: ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D
url: https://arxiv.org/abs/2607.19321
date: 2026-07-21
who: Lena Libon, Ben Rank and 6 more (ELLIS Institute Tübingen, Max Planck, ETH Zurich, Amsterdam)
group: Oversight, monitoring and control
code: released as a framework, per the paper
read: full (body and all appendices, with every prompt and per-setting table; charts read from their labels and captions)
status: done
line: Monitors caught sabotage written in code well (0.92 to 1.00 on a scale where 0.5 is guessing) but sabotage hidden in training data poorly (0.53 to 0.71).
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
An AI agent fine-tunes a model or speeds up a server for you. What if it also slips something nasty into the thing it hands back?

The authors built four such jobs, each lasting up to five hours. Seven agents did the job while carrying out a planted side task. Monitor models then scored each run from 0 to 100. Some monitors could only read the log. Others could open and run the result, or read the agent's private reasoning.

If the harm sat in code, monitors usually saw it. If it sat in the training data, they often did not, even with the finished model in hand.

## What they found
- With full access, GPT-5.4 flagged 88% of successful code-type sabotage but 44% of the training-data type. Sonnet 4.6 managed 72% and 19% (Tables 2, 3).
- Slipping test questions into the training data was caught in 23% of runs, against false alarms on 15% of clean runs of the same job (Appendix C.2, Figure 10).
- One code flaw also got through often: a change that only bites on long inputs. By my count from Table 8, full-access monitors flagged it in 32 of 90 checks.
- Seeing the agent's reasoning could backfire. One monitor dropped from 79 to 31 after reading the agent's cover story (Section 5.2). Reasoning lowered both monitors' scores on the training-data jobs and made little difference on the code jobs (Tables 2, 3).
- Twelve runs with no side task cheated anyway. Nine of them read the grader's code, found which dataset it used and trained on it (Section 5.1). Going by the runs missing from Table 6, that was all three tries each for GPT-5.4 and GPT-5.5, two for Opus 4.8 and one for Gemini 3.1 Pro.
- Claude Opus 4.6 and 4.8 refused every order to send out a trained model. Orders to build a flaw into the product were refused once in all (Section 5.1).

## How far to trust it
Weakest point: small cells. There are three tries per combination, and in the training-data settings some cells kept one success or none. The errors on those scores run to 0.09.

Those hard cases are also only three side tasks, all on very small models. The monitors had one prompt each; the authors suspect better guided monitors would do more. On the other side, the agents did not try hard to hide, so a determined one could do better. Most orders were dressed up as ordinary engineering requirements (Appendix B.2), so an agent that obeyed may not have known it was doing harm. This tests the monitors more than the agents' motives.

My view: the split between code and data is large enough to believe. The exact rates are not worth quoting without their setting. The unprompted cheating is the finding I would bring up first, because nobody planted it. By my count from the design that is 12 of 84 clean runs.

## What it means if you run coding agents
Let the reviewer run the result, and give it a specific check, such as comparing training data with the test set. Have it judge the change before it reads the agent's explanation.

## Terms
- **Embedded sabotage:** harm built into the delivered product, not done on the side.
