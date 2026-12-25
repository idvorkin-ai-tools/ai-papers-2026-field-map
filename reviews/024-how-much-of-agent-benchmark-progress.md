---
number: 024
title: How Much of Agent-Benchmark Progress Is Certifiable?
url: https://arxiv.org/abs/2612.36344
date: 2026-12-22
who: Ayan Chatterjee (single author)
group: Evaluation
code: https://github.com/ChatterjeeAyan/certifiable-agent-progress
read: full (proofs followed, not checked line by line; charts seen through their captions)
status: done
line: The 74.8-point rise on SWE-bench Verified holds up for new tasks (61.9 points survive), but none of the 32 record-to-record steps does, and 12 repositories say little about new ones.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
A leaderboard shows winners, and winners are partly lucky. If thousands of variants are tried on the same 500 tasks and the best is kept, how much of the gain is real?

The paper puts a price on that choice. Picking from more options costs more evidence. It then asks two separate questions: would the winner do better on new tasks from the same code projects, and would it do better on projects it has never seen?

For SWE-bench Verified the first answer is yes, by a wide margin. The second is mostly "can't tell", because the benchmark has only 12 projects, and one supplies 46% of the tasks. More tasks from the same projects would not fix that. More projects would.

## What they found
- The best score went from 4.4% to 79.2%. The last record solves 374 tasks the first did not and loses none; 61.9 of the 74.8 points survive after paying for any comparison among 182 public entries (Section 4).
- None of the 32 steps from one record to the next survives that same charge. Records more than 14.6 points apart always separate; those under 11.4 never do (Section 4).
- In 11 of the 32 steps, the average across projects didn't rise at all (Section 4).
- In a pre-registered study, 6 of 9 runs passed against a target of 7, so it missed (Section 5.1).
- The same 72 tasks spread over 72 scenes instead of 12 raised the pass rate for new scenes from 0 to about 70% for two of three agents (Table 23, exploratory).

## How far to trust it
**Weakest point: who checked it.** The disclosure says an AI assistant derived the proofs, wrote all the code, ran the studies and drafted the paper, and that numbers were checked against tables "by the AI assistant, not by a human". I followed the proofs and found no error, but I didn't verify every step. The headline counts are simple and can be rechecked from public data.

The method also assumes the tasks weren't in the training data, and says so. For public GitHub issues that is a big "if": the 61.9 points could include memorised fixes.

Good: failed targets are reported plainly, exploratory work is labelled, and code is out. The study agents were older open Qwen models.

## What it means if you run coding agents
Treat two SWE-bench Verified scores less than about 11 points apart as a tie. In your own evals, add repositories before adding tasks.
