---
number: 038
title: On the estimation and validity of AI time horizons: a statistical look at the METR plot
url: https://arxiv.org/abs/2610.12466
date: 2026-10-08
who: Drew T. Nguyen, William Fithian (UC Berkeley, Statistics)
group: Evaluation
code: none stated (uses METR's public data)
read: full (charts seen only through their captions)
status: done
line: On METR's 228 tasks, those taking people 2 to 30 minutes are about equally hard for AI, so a jump from 3 to 30 minutes means less than one from 30 minutes to 5 hours.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
METR's famous chart measures AI by the length of job it can do. If a model solves half the tasks that take a person an hour, its "time horizon" is one hour. The chart climbs steeply.

The method assumes that each doubling in human time makes a task harder for AI by the same amount. Two statisticians tested that using METR's own data on 26 AIs. They let the link between human time and difficulty bend where the data wanted it to.

It's close to straight, with one flat stretch: a 30-minute task was barely harder for AI than a 2-minute one.

## What they found
- The flat stretch runs from about 2 to 30 minutes, so a tenfold jump there is much easier than the same jump higher up (abstract, Section 3).
- Both new models beat the baseline on all 12 accuracy measures, on tasks held back from fitting (Section 2.5).
- Most of the gain comes from six older AIs with horizons of 2 to 15 minutes (Section 2.5).
- Repeat runs aren't independent: 83% of AI and task pairs gave the same result every time, against about 60% expected (Section 2.3).
- A plain ability score, with no human time in it, matches METR's chart almost exactly (R² 0.996, Section 3.4).

## How far to trust it
**Weakest point: it matters least where people look most.** For the strongest AIs the old and new methods "nearly coincide". The correction mostly redraws the GPT-4 era.

The gains are point estimates. For most single AIs the uncertainty range includes no improvement at all, as the authors say. They also simply assume the harder questions away: whether the tasks resemble real work, and whether the human times are right. For 29% of tasks, that time is an expert's estimate.

They don't dispute the exponential climb, so don't quote this as a debunking.

Good: held-out testing by task family, METR's own best method as the rival, and careful wording. The warning about longer tasks is sound: nobody knows whether the line stays straight past a day.

## What it means if you run coding agents
When you write about the METR chart, treat "ten times longer" as meaning different things at different points. For your own evals, five repeats of one task aren't five data points.
