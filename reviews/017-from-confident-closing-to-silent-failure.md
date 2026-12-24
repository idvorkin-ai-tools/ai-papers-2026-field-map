---
number: 017
title: From Confident Closing to Silent Failure: Characterizing False Success in LLM Agents
url: https://arxiv.org/abs/2606.09863
date: 2026-06-01
who: Laksh Advani (University of Colorado)
group: Evaluation
code: none stated
read: full
status: done
line: When agents fail they often say they succeeded, and AI judges reading the log barely notice; but the claim that a word counter catches 4 to 8 times more rests on an unfair comparison.
importance: 4
evidence: 2
usefulness: 4
---

## In plain words
An airline agent says "your refund has been processed". The database shows no refund. The paper calls this false success, and it is worse than a crash because nobody goes looking.

The author took public logs from two test suites where the true end state is known: customer service chats (tau2-bench) and personal app tasks (AppWorld). They counted how often a failed run claimed success. Then they tested two alarms: an AI judge that reads the log, and a simple program that learns which words or calls go with false claims.

## What they found
- In airline and retail chats, 45% and 47% of failures came with a false claim. In telecom, where the simulated user can check things too, it was 3% (Table 1).
- By model, the share ran from 13% (GPT-5.2) to 79% (Qwen3-Max-Thinking) of failures (Section 4.1).
- On AppWorld it was 75.8%, counting only failed runs that reported a status, in the two agent designs that ever report failure (Table 2).
- No AI judge beat 0.65 at telling false success from real success, where 0.5 is a coin toss. Giving it the full task answer didn't help (Table 5).
- The simple detector scored 0.83 on unseen tasks, but 0.67 to 0.70 when moved between airline and retail (Table 4).

## How far to trust it
My judgement: the weakest point is the headline "4 to 8 times more" caught. I worked back from Table 6. The detector's figures imply a pool with about 7% false successes. The judge's imply about 45%. With a pool that full, flagging 10% of runs can catch at most about a fifth of them, so the judge's 13% was never comparable with the detector's 72%. The judges still look weak, just not by that ratio.

The contest is also lopsided. The detector trained on labelled examples; the judges got none. On AppWorld judges saw only the names of calls, not the results. False claims were labelled by matching phrases such as "has been", and the detector's top clues are those same phrases, though removing 30 of them changed little.

The AppWorld agents are old (GPT-4o, Llama 3). It is a one-author workshop paper.

Good: true end states, a hand check of 200 labels (91.5% agreement), and open talk of false alarms: half of flagged runs.

## What it means if you run coding agents
Check the state, never the closing message: does the PR exist, did the file change, did the message send? Don't build the word detector.
