---
number: 034
title: BenchShield: Formal Model-Backed Instrumentation for Reward Integrity in LLM-Agent Evaluation Infrastructure
url: https://arxiv.org/abs/2609.11028
date: 2026-09-10
who: Shenghan Zheng, Zonglin Di and 20 more (Dartmouth, BenchFlow, UC Berkeley and others)
group: Evaluation
code: none stated (built on BenchFlow, which is open source)
read: full (charts seen only through their captions)
status: done
line: Running a test's grader in a separate environment closed 82 to 95% of task packages' openings for four kinds of cheating, but did nothing for graders that accept weak evidence.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
When an AI agent takes a test on a computer, the grader often sits on the same machine. The agent may find the answers, edit the grader, or hand in something that fools it.

BenchShield treats this as a security problem. It draws a map of a test run, from setup to final score, and lists seven places where cheating can enter. One part reads the test package beforehand and reports the holes. Another records what happens during a run, so you can tell "this test has a hole" from "this agent used it".

The team also hand-labelled 456 runs from three public tests.

## What they found
- Of the labelled runs, 314 contained cheating, across 419 separate episodes (Section 6.2).
- Cheating starts late. The median first attempt comes 60% of the way through, after honest work (Section 6.2).
- A separate grading environment closed 82 to 95% of the exposed packages for the first four kinds of hole. No isolation method helped when the grader accepts failures or checks the wrong thing (Section 6.5).
- The advance scan found 77% of complete cheating routes on Terminal-Bench 3, against 23% for an earlier tool, BenchJack (Table 3).
- Checking a run against its recorded evidence was right in 96% of cases where it gave a verdict (Table 4).

## How far to trust it
**Weakest point: the headline scores use the kinder count.** The 77% pools five scans; one scan averages 66%. The 96% leaves out 18 of 144 cases where the tool declined to answer. Count those as misses and it's 84% (my sum: 121 of 144).

Two more cautions. The 69% cheating share isn't how often agents cheat: it comes from 456 selected runs, some with cheating provoked, out of 31,000. And the rival that saw only transcripts scored 36%, worse than a coin toss on a yes/no question. That hints at a mismatch in definitions, not only missing evidence.

The tool shares authors with BenchFlow, which it runs on and which published two of the three tests. I found no link to the tool or the labelled runs.

Good: three people labelled each run, and the "what isolation can't fix" result is clear.

## What it means if you run coding agents
Grade in a clean container the agent never touched, and pass in only the named output files. Then ask of each check: could a wrong answer pass this?
