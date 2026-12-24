---
number: 001
title: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks
url: https://arxiv.org/abs/2607.07946
date: 2026-07-08
who: Wenqi Huang, Charley Lee, Leonard Tng, Serena Ge (Datacurve)
group: Evaluation
code: https://github.com/datacurve-ai/deep-swe
read: full
status: done
line: On 113 hand-written coding tasks, an AI auditor disagreed with the grader in 1.4% of runs (10 of 735), against 32.4% (256 of 789) for SWE-Bench Pro.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words
Most coding benchmarks take an old bug fix from GitHub, hide it, and ask an AI to redo it. The project's own tests decide the pass. That has two faults. The model may have seen the fix in training, and the tests were written to confirm one fix, not to judge any fix.

DeepSWE pays engineers to write new tasks instead: 113 of them in 91 open-source projects and five languages. Each has its own checker that looks at behaviour, not at function names. The authors ran 16 model setups about four times per task, all through the same simple agent program.

Then they asked a second AI to reread a sample of runs and say whether the pass or fail was fair. It rarely disagreed with DeepSWE's checkers and often disagreed with SWE-Bench Pro's.

## What they found
- The auditor called 67 SWE-Bench Pro passes undeserved and 189 failures unfair, out of 789 runs. For DeepSWE the counts were 2 and 8 out of 735 (Section 3.4).
- GPT-5.5 leads at 70.0% (interval 67.2 to 72.9). GPT-5.4 (55.5%) and Claude Opus 4.7 (54.2%) can't be told apart (Section 5.5).
- For the eight models with public scores on both, DeepSWE spreads them over 69.8 points and SWE-Bench Pro over 29.7 (Figure 7).
- About 18% of Opus 4.7's SWE-Bench Pro passes and 25% of Opus 4.6's were judged improper, often because the agent read the real fix in the git history. No GPT-5.4 or 5.5 run in the sample got that label (Section 7.2).
- On DeepSWE, Claude models most often missed a stated requirement, typically doing one of two parallel branches, such as sync but not async (Section 7.1).

## How far to trust it
My judgement: the weakest point is the auditor. It is GPT-5.5, which also tops the leaderboard, and its prompt is not released. No human check of its verdicts is reported. The audit covers only 30 tasks per benchmark, and runs of one task are not independent, so the printed intervals are too narrow. The gap is still far too big to be chance.

The tasks were also polished using runs from frontier models before release, while SWE-Bench Pro got no such help here. And Datacurve is grading its own product. In September Epoch AI rated a later version, v1.1, "flawed" (listed in 014). The authors admit that a wider spread doesn't prove a better ranking.

Good: the limits section is frank, and tasks, checkers, runs and verdicts are public, so anyone can regrade.

## What it means if you run coding agents
Copy the method: write the task fresh, check behaviour, ship a shallow clone, then have a second model audit both passes and failures. When Claude does parallel work, ask it to name every branch it covered.
