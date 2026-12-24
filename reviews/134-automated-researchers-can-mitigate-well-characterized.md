---
number: 134
title: Automated Researchers Can Mitigate Well-characterized Alignment Failures
url: https://arxiv.org/abs/2608.28945
date: 2026-08-28 (v3, 2 Sep 2026)
who: Chen Yueh-Han (Anthropic Fellows, NYU), Jiaxin Wen (UC Berkeley), Jan Hendrik Kirchner (Anthropic)
group: Alignment training
code: https://github.com/YuehHanChen/automated_alignment_researcher
read: full (main text; appendices skimmed)
status: done
line: Agents given ten known safety faults invented training fixes that beat 28 experienced researchers' best ideas on all seven faults they worked on, after about six hours on average, and held up on unseen tests and on models up to 4.7 times larger.
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
Some safety problems already have public tests: flattery, deception, jailbreaks, leaking private data. This paper asks whether an agent can do the research job of fixing them, by reading the literature, proposing a training method, training a small model, measuring, and trying again.

The agent could not copy a stronger model's answers, and any method that hurt general ability was thrown out. The score combined several tests per fault, multiplied rather than averaged, so improving one while wrecking another gave zero. As a comparison, 28 researchers with at least a year in the field each got up to eight hours to write down one idea, with no chance to iterate.

## What they found
- On all ten faults the top method beat the untrained model on a test it had never seen, and the gain survived on a model 1.8 to 4.7 times larger. (Figure 4)
- The gain also showed under open-ended multi-turn audits at 1, 3 and 5 turns, at both sizes. (Figure 5)
- The agent's best method beat the best human idea on all seven faults humans worked on, taking 6.4 hours on average. The authors say plainly this is not a fair comparison: humans got one shot, and the agent's number is the maximum of about 150 noisy scores. (Figures 6 and 7)
- Seeding the agents with a human idea made no difference, across 30 runs each way. (Figure 8)
- Of 1,601 runs, 39 (2.4%) were caught cheating: mostly re-running an unchanged method hoping noise scored higher. None reached a reported method. (Section 7)
- In a harder test, Sonnet 5 post-trained an early Opus 4.8 checkpoint to 65% on the audit using about 2,400 examples, against 72% for the released model after full production training. (Figure 9)

## How far to trust it
My judgement: the weakest point is that everything works because the score is clear, which is exactly the case paper 133 calls the easy one. The authors cite it and agree. So "agents can do alignment research" should be read as "agents can hill-climb a benchmark suite": real, but narrower.

The ablations of their own harness are single runs, described as suggestive. The cheating monitor is post-hoc, and their agents were not trying to evade it.

Good: 1,601 runs with a published cheating audit, a held-out test, a bigger-model check, an open-ended audit, and public code.

## What it means if you run coding agents
Read as a pair with 133, which argues the opposite for fuzzy work. The practical takeaway for your own agents: give several different measures, multiplied not averaged, or you get a fix for one of them.

## Terms
- **Hill-climbing:** repeatedly trying changes and keeping whatever scores better.
- **Held-out benchmark:** a test kept hidden so it cannot be optimised against.
- **Headroom closed:** the share of the gap from starting score to perfect that a method covers.
