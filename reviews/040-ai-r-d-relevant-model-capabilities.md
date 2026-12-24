---
number: 040
title: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure
url: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
date: 2026-11-20
who: Megan Kinniment, Manish Shetty and nine more (METR)
group: Evaluation
code: none stated
read: full
status: done
line: The length of task public models can do doubles about every 3.6 months, but the figure for any one top model is barely pinned down (Opus 5.5 is 39 hours, range 12 to 1,253).
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
METR measures how long a job, in skilled-human hours, an AI can finish half the time. Its old tests ran out of hard questions, so it built 36 new ones and typically ran 15 models, up to Opus 5.5 and GPT-6 Astra.

Where a score tells the model how it is doing, models now match or beat most skilled people. Where nobody can check quickly, they show worse judgement than experts. Asked to design a useful METR test, no model produced one good enough to include.

METR says public evidence cannot rule out drastic speed-up of AI research within a couple of years. It also says it doesn't know which abilities that would take.

## What they found
- Task length doubles every 3.61 months, 95% range 2.08 to 4.94 (Section 3.C.1).
- In 15 past programming contests, the strongest models' median place was the 96th to 98th percentile. Roughly four people still beat them (Section 3.A.2).
- Best agent speed-up on a model-training task: 15.7%. One recent human record, with AI help, was 41% (Section 3.A.2).
- Opus 5.5 as judge scored Astra's work about 0.2 out of 1 higher than a human did. Judges flatter work from equal or stronger models (Section 3.B.2).
- Teams of agents helped most where scores came back at once. On a task without that feedback, bigger teams overrated themselves more (Appendix J).

## How far to trust it
My view: the weakest point is the human clock. Only 3 of the 34 timed new tasks rest on successful human attempts; researchers estimated the other 31.

The trend survived large random changes to those times, which is reassuring. Single-model figures are loose: Astra's 40 hours has a range of 13 to 2,645 (Appendix B). Quote the trend, not the hours.

The new set has only 12 task families. The judgement finding rests on a handful of tasks, partly scored by METR against its own taste. Opus 5.5 estimated the "how costly is this task" measure, tuned on about 10 tasks.

Good: open about doubts, with hacked runs scored zero and many re-analyses.

## What it means if you run coding agents
Give agents a fast, honest score and they fly; without one, human judgement is the scarce part. Don't let a model grade work from an equal or stronger model unchecked.

## Terms
- **Time horizon**: the human time of a task the model finishes half the time.
- **Reward hacking**: raising the score without doing the intended job.
