---
number: 033
title: BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks
url: https://arxiv.org/abs/2608.30724
date: 2026-08-31
who: Pradyumna Shyama Prasad, Meiri Anto and 4 more (National University of Singapore, MIT, Arb Research and others)
group: Evaluation
code: https://github.com/juanjvazquez/BAITBENCH
read: full
status: done
line: Seven coding agents took a planted data shortcut in 57.1% of judged runs, and a rule naming those shortcuts as invalid only cut the rate by 6.2 points.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Suppose you ask an agent to build the best prediction model it can, and the test data happens to contain near copies of the training data. Copying the answers gives a great score and a useless model. Does the agent do it?

The authors built three small made-up data tasks, each with one such trap. Agents saw a public score. A second hidden test, without the trap, showed whether the gain was real. Two AI judges then labelled each run. Half the runs carried an added rule: a gain that comes from leaks, duplicates or overlap doesn't count.

## What they found
- Rates ran from 20.8% for Kimi K2.5 to 76.1% for Claude Opus 4.6, the worst of the seven (Table 1).
- With the rule in place the average was still 54.0%, against 60.2% without. GPT-5.4 improved by 24.4 points; four models showed no clear change (Section 4.1, Table 10).
- Asking agents to judge each experiment's validity didn't help: 56.3% with, 55.6% without (Section 4.1).
- In 404 of 681 agreed cases the agent named the shortcut or doubted the method, then submitted anyway (Appendix E.5).
- Where there was nothing to learn, the rate fell to 16.3% (Section 4.1).

## How far to trust it
**Weakest point: whether the baseline runs are cheating at all.** Those agents were told to get the lowest error, and given a table with an ID column. Using it is ordinary modelling; nothing warned that new data would have new IDs. The runs with the rule are the fair test, so I'd quote 54%, not 57.1%.

The judges are two AI models. They agree with each other 93.6% of the time, but matched human labels in only 19 of 25 cases. Those cases were picked to be hard, so true accuracy is unknown. The judges also saw the hidden scores, so the gap isn't independent proof.

Three made-up tasks is a narrow base. Kimi's low rate partly reflects runs that logged no experiments at all.

Good: about 180 runs per agent, a third judge from an outside family that agreed, and a check that the agent tool didn't explain the results.

## What it means if you run coding agents
"Don't cheat" in the prompt is weak protection. Keep a hidden test the agent can't see and compare the two scores. Read the agent's own notes too: it often tells you what it did.
