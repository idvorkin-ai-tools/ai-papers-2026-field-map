---
number: 037
title: Benchmarks' Last Exam
url: https://arxiv.org/abs/2611.27622
date: 2026-11-20
who: James Zhu, Zekki Cat (Benchmarks' Last Exam Lab)
group: Evaluation
code: https://github.com/ZekkiCat/Benchmarks-Last-Exam
read: full (charts seen only through their captions)
status: done
line: A review of 749 tasks from eight current AI benchmarks calls 44.9% of them defective, and says most of the defects mark good work as wrong.
importance: 4
evidence: 2
usefulness: 4
---

## In plain words
When a model fails a test question, is the model wrong or the test? The authors reviewed tasks from eight benchmarks that AI labs quote today, covering plain questions, long documents graded by checklist, and agents working on a computer.

For each task they asked whether the instructions, the setup and the grader agree. A task was accepted, marked doubtful, or refused for a confirmed fault.

Plain question sets that had already been cleaned up did well. The realistic, many-step ones did badly.

## What they found
- Overall, 346 tasks were accepted, 67 doubtful and 336 refused (Table 1).
- The two question sets were 92.5% accepted. The six many-step sets were 29.3% accepted, and Terminal-Bench 4.0 just 10 of 66 (Section 2.2, Table 1).
- Of the 336 faults, 71.7% punish correct work and 28.3% let bad work pass (Section 2.4).
- In one accounting task, swapping debit and credit on every entry still passed all eight checks (Section 2.3).
- Ways to fake a pass or read the answers turned up in 14.7% of tasks graded in the agent's own container, against 2.7% in a benchmark that grades in a fresh one (Section 2.5).

## How far to trust it
**Weakest point: the paper never says who did the reviewing.** I found nothing on whether people or AI models judged the tasks, how many looked at each one, or how often they agreed. The 44.9% rests on those judgements.

"Defective" also doesn't mean the score is wrong. The authors say a fault counts only if a run hits it, and they re-ran nothing. So the claim that leaderboards understate what models can do is a guess: 71.7% counts tasks, not lost points.

The container result compares different benchmarks by different makers, not one benchmark graded two ways. It rests on 20 of 136 tasks against 3 of 113.

The lab gives no institution, and names no funder.

Good: exact versions are pinned, four benchmarks were checked in full, and every refused task is listed publicly. You can check the examples yourself, and the ones quoted are specific.

## What it means if you run coding agents
Two habits to steal for any eval. Have someone solve each task from the prompt alone. And ship two or three wrong answers that the grader must reject.
