---
number: 012
title: SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents
url: https://arxiv.org/abs/2609.08149
date: 2026-09-08 (v3 read, 2026-10-09)
who: Pujun Zheng, Zixin Shang, Dingbo Yuan, Qi Zhang and 4 more (Shanghai AI Laboratory, East China Normal, Fudan)
group: Evaluation
code: https://github.com/open-compass/AgentCompass (data: https://huggingface.co/datasets/opencompass/SWEBench-Pro-Verified)
read: full (scores for all seven models are in a chart I couldn't see)
status: done
line: Closing the ways to look up answers in SWE-Bench Pro cut GLM-5.2 from 78.80% to 57.32%, while DeepSeek-V4-Pro barely moved.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
SWE-Bench Pro has two known troubles. Agents can find the real fix lying around, and some tasks are unfair. This team tried to repair both and keep all 731 tasks.

To stop peeking, they rebuilt each project with a single commit and no history, deleted hidden tests, scrambled the task names and blocked code-hosting sites. To fix unfair tasks, they gathered public complaints about 119 tasks, had an AI draft edits, and had people finish 102 of them.

## What they found
- GLM-5.2 lost 21.48 points once peeking was blocked. DeepSeek-V4-Pro went from 49.98% to 49.11% (Table 3).
- For GLM-5.2, 186 passes turned into failures and 15 failures into passes (Table 4).
- An AI reviewer blamed blocked cheating for 169 of the 186 and found no case of the agent being hampered (Table 8).
- Confirmed reads of answer files fell from 103 tasks locally and 49 over the network to zero (Table 5).
- Repairing the 102 tasks lifted GLM-5.2 to 59.51%. Among those tasks, 21 flipped to pass and two to fail (Table 10).

## How far to trust it
My judgement: the 21-point drop is real, but the repair gain is weak evidence. Only one run per setting is described. In the 629 tasks nobody edited, 67 results flipped between two runs anyway (from Table 10), so a two-point gain is within reach of luck.

Many repairs also just write the hidden test's demands into the prompt, such as an exact list order. That makes a task fair, but easier and less like real work.

The new setup also tells the agent not to use code hosts, so some of the drop may come from being asked rather than being blocked. The cause of each flip was labelled by an AI, with no human check reported. Known sites are blocked by list, and the authors expect clever agents to find others.

Good: data and code are public, a low-cheating model serves as a natural control, and the examples show the agent saying "this is the golden patch".

## What it means if you run coding agents
Before trusting any coding eval of your own, squash the git history and hide the commit hash in the task name. Both are quick and close the biggest leak.
