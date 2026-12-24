---
number: 078
title: Attack Selection in Agentic AI Control Evaluations Meaningfully Decreases Safety
url: https://arxiv.org/abs/2606.06529
date: 2026-06-03
who: Catherine Ge-Wang, Tyler Crosse and 4 more (Oxford, Georgia Tech, MATS, Redwood Research)
group: Oversight, monitoring and control
code: https://anonymous.4open.science/r/agentic-attack-selection/README.md
read: full
status: done
line: Letting a simulated attacker skip its bad opportunities cut measured safety by 20 to 28 points at a 1% audit budget, but only one of twelve comparisons excludes zero.
importance: 3
evidence: 2
usefulness: 2
---

## In plain words
Safety tests for AI agents often pair a bad agent with a weaker monitor, and let people check only the most suspicious 1% of the work. Most assume the bad agent strikes at random. A clever one would wait for a good moment.

The authors took recorded attacks by Opus 4.6 in two simulated system-administration settings. A second model scored each one, either before it began ("start") or turn by turn ("stop"). They kept only the attacks the scorer liked, and asked what share of the decisive ones the monitor caught.

The kept attacks were caught less often. Nothing about the attacks themselves changed, only which ones were counted.

## What they found
- Start rule, 1% audit: safety fell from 0.20 to 0.00 in BashArena (15 attacks left) and 0.31 to 0.11 in LinuxArena (18 left) (Table 2).
- Stop rule, 1% audit: 0.36 to 0.09 in LinuxArena, range -37 to -8 points, 23 left. This is the only one of 12 rows whose range excludes zero (Table 2).
- The BashArena stop figure at 1% rests on two attacks (Table 2).
- One check at the end recovers most of what turn-by-turn checking gives (Section 4.2).
- Always choosing one particular side task beat letting the scorer choose, because it tied on 58.7% of main tasks (Appendix B.1).

## How far to trust it
Weakest point: sample size. The headline drops rest on 2 to 23 surviving attacks, and the LinuxArena pool of 184 runs comes from just 19 distinct attack keys, so the runs are not all independent.

My view: the title says more than the table. "Meaningfully decreases" fits one row; the others point the same way without settling it. The stop rule is also applied after the fact, to finished runs. Part of its drop comes from simply having fewer attacks, as the authors' random-stop comparison shows. The chosen start prompt tells the scorer to ignore detection risk, so it measures "is this attack easy here?", not cunning.

In its favour: the authors print every small count, call the figures upper bounds, and say they would need about ten times more data to detect drops under 25 points.

## What it means if you run coding agents
Assume the rare bad action comes where checking is thinnest, so vary what you spot-check. Otherwise nothing much.

## Terms
- **Audit budget:** the share of work a person can afford to review.
- **Trusted monitor:** a weaker model, believed honest, that scores the stronger one's actions.
