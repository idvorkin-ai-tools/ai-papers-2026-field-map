---
number: 041
title: We are Changing our Developer Productivity Experiment Design
url: https://metr.org/blog/2026-02-24-uplift-update/
date: 2026-02-24
who: Joel Becker, Nate Rush, Tom Cunningham, David Rein, Khalid Mahamud (METR)
group: Evaluation
code: none stated (the post links the data)
read: full
status: done
line: A repeat of the "AI slows developers by 19%" trial now points to a speed-up (18% for returning developers, range 38% faster to 9% slower), but METR calls its own number unreliable.
importance: 4
evidence: 2
usefulness: 4
---

## In plain words
In early 2025 METR ran a trial where chance decided whether experienced open-source developers could use AI on each task. Tasks took 19% longer with AI.

METR started again in August 2025 with newer tools and more people. The trial broke in an interesting way: developers liked the tools too much. Some refused to join. Others joined but kept back tasks they didn't want to do by hand.

So the new figures lean towards a speed-up, and METR warns against leaning on them. It is redesigning the study.

## What they found
- Returning developers (10 people): tasks took 18% less time with AI, range 38% less to 9% more (opening section).
- New developers (47 people): 4% less time, range 15% less to 9% more (opening section).
- In a survey, 30% to 50% of developers said they held back some tasks because they did not want to do them without AI.
- One developer finished none of the tasks assigned to "no AI".
- The data covers 57 developers, 143 repositories and 800+ tasks (study details).

## How far to trust it
My view: the weakest point is who and what is missing. Keen AI users and the tasks AI helps most left the trial, so the true gain is probably larger. That is METR's reasoning too, drawn from surveys and interviews, not a measured correction.

Both ranges include zero, so neither group shows a clear effect. Pay also fell from $150 to $50 an hour, which may have driven people away for reasons unrelated to AI. Timing is shaky for anyone running several agents at once. Finished work may also differ in quality between the two arms.

The post is short, with no full methods or tables. Its strength is candour: METR undercut its own earlier result and published the data. As the first of two readers, I scored the evidence 2, not 3, because the authors themselves call it "only very weak evidence" for the size of the change.

## What it means if you run coding agents
Stop quoting "19% slower" as current, and don't replace it with "18% faster". The better story for a post: a tool people won't give up can no longer be tested by taking it away.

## Terms
- **Selection effect**: the people or tasks left in a study differ from those that dropped out.
