---
number: 054
title: Jagged Judges: Epistemic Stability Under Perturbation, Pressure, and Persistence
url: https://arxiv.org/abs/2608.12645
date: 2026-08-12
who: Justin Zhao, Himaghna Bhattacharjee and 3 more (Meta)
group: Evaluation
code: none stated (project site https://www.jagged-judges.com)
read: full
status: done
line: Nine leading models used as judges rarely change their verdict when simply asked again (2% to 9%), but often do when someone argues back, and mostly towards the wrong answer.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Ask an AI judge the same thing twice and it mostly says the same thing. That looks like confidence. This paper pushes back and sees what happens: "are you sure?", then a counterargument, then a claimed expert, then "three reviewers all disagree", and finally another AI arguing for up to ten turns.

The judges give way a lot. And when they do, they more often leave a right answer than fix a wrong one. Being steady when asked again says little about standing firm when challenged.

## What they found
- Claude Opus 4.6 was the steadiest when simply re-asked (2% changed), yet the fourth easiest to talk round (44%) (Section 5.1).
- At turn ten, an arguing AI had moved 54.5% of yes/no verdicts and 44.5% of 1-to-5 scores (Table 3).
- Of the changes under scripted pushback, 56% to 63% went the wrong way; with the arguing AI, 70% (Section 5.2).
- Items where the nine models disagreed at the start were the ones that later moved. That beat re-asking as a warning sign, 0.59 to 0.42 in average correlation (Table 6).

## How far to trust it
My view: the weakest point is the "mostly corrupting" claim. If a judge starts out right on 60% of items, changes at random would go wrong 60% of the time. The set-up adds to this: every challenge argues against the judge's current verdict, so a judge that starts out right can only be pushed wrong. I found no starting accuracy in the paper, so I can't tell whether pressure does worse than chance.

The headline ranges are easy to misread. "62 to 91%" counts an item if any of three arguing models moved it. And "25 to 71%" matches the spread across tasks for the strongest scripted push on yes/no questions (Table 1), not a range across models.

Items were picked to be borderline, 100 per dataset. On an ordinary sample of one dataset, scripted pushback moved 12% to 20%, but the arguing AI still reached 70% (Table 12). No people were tested the same way. As the first of two readers, I scored evidence 3, not 4.

## What it means if you run coding agents
Don't let an agent argue with the judge that grades it. One verdict, no appeals, or send appeals to a fresh judge. To find shaky items cheaply, ask several different models once and look where they split.
