---
number: 025
title: Measure First: The Noise Floor of an Autonomous Research Loop Dominates Its Accept Rule
url: https://arxiv.org/abs/2612.36359
date: 2026-12-22
who: Brian Jalaian (University of West Florida), Venkat R. Dasari (DEVCOM Army Research Laboratory)
group: Evaluation
code: none public (data and scripts "available from the authors")
read: full (version on arXiv; one chart seen only through its table)
status: done
line: Of 18 deployed agent loops that keep a change if the score rises, 16 decide on a single run, a rule that accepts a useless change 46% of the time in replay.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
Some agents now improve code in a loop: change something, retrain, keep the change if the score went up. But scores wobble even when nothing changes. If the wobble is bigger than the gain, the loop is collecting luck.

The authors measured the wobble. They ran one model-shrinking pipeline 480 times without touching it. They read the source or papers of 26 systems to see how such loops decide. Then they replayed eleven decision rules on the real runs.

The usual rule, "one run, keep if higher", is close to a coin flip on a change that does nothing. Simple repeats plus a textbook test did better than fancier statistics.

## What they found
- The spread between identical runs differed 3.7-fold across 16 settings, so one fixed threshold means something different in each (Table 1).
- Of 18 deployed loops, 16 decide on one run. Three state a noise-aware rule; none enforces it in code (Section 4).
- One-run decisions falsely accept 45.8% of null changes. A five-run Welch t-test falsely accepts 4.6%, but catches a one-spread gain only 42% of the time (Table 2).
- Over 100 useless changes, even that test accepts at least one in 53% of loops (Table 14).
- On the popular autoresearch loop, sharing the machine moved the score by 0.0037, against the 0.001 its instructions call a gain (Appendix C).

## How far to trust it
**Weakest point: breadth.** The replay uses pools from one pipeline with small models and fixed training data. A second model family shows the same pattern with a wider spread before compression (Appendix B). The size of the noise won't transfer; the method should.

The 100-decision streams are invented mixes of good and bad changes, as the authors say. There, one-run decisions banked more true gain than the five-run test (0.60 against 0.17 spreads) at a fifth of the cost, while overstating it. That awkward result deserves more attention than it gets.

Good: 30 repeats per setting, file and line evidence for the survey, 3,627 hardware checks, and candid limits. The Army lab that funded it employs an author. Public code would help.

## What it means if you run coding agents
Before letting any agent loop keep its own changes, run the unchanged version ten times on the same machine. Report the final gain only from fresh runs taken after the loop stops.

## Terms
- **Welch t-test:** a standard check of whether two averages differ, using the spread seen in the runs themselves.
