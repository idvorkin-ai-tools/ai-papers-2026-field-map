---
number: 029
title: Evaluating Skills, Not Just Agents: Agentic Continuous Evaluation of Skills
url: https://arxiv.org/abs/2608.20614
date: 2026-08-20
who: Christopher Kevin, Narendran Raghavan and 10 more (NVIDIA)
group: Evaluation
code: https://github.com/NVIDIA/SkillEvaluator
read: full (charts seen only through their captions)
status: done
line: Running agents with and without each skill showed an average gain of 0.18 on outcome scores (0 to 1) over 947 paired cases, while checking the skill's text predicted nothing.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
A skill is a folder of instructions an AI agent loads when it needs them. Teams now have dozens. Most checks read the file: is it well formed, clear, safe? They don't ask whether the agent does better with it.

NVIDIA's team ran the direct test. Give an agent a task with the skill available, then the same task without it, and compare scores. They call the difference Skill Lift. Other skills stay in place in both runs, so the agent still has to pick the right one.

On average skills helped. More than a quarter of the time they didn't, and reading the file gave no hint which.

## What they found
- Over 947 paired cases from 58 production skills, goal accuracy rose from 0.47 to 0.69 and answer accuracy from 0.63 to 0.78, an outcome lift of 0.18 (Section 6.4).
- The combined score rose in 689 cases, stayed level in 171 and fell in 87 (Section 6.4).
- Text checks had almost no link with live lift: correlations of -0.02 and -0.03 on 62 skills (Section 6.7).
- Lift varied by harness: 0.36 in OpenCode, 0.29 in Claude Code, 0.13 in Codex (Section 6.5).
- With 50 skills visible, the pass rate fell to 0.55 from 0.725 with one, and runs took five times as long (Appendix B).

## How far to trust it
**Weakest point: the scoring favours the skill.** The headline 0.21 averages in metrics such as "did the agent read the expected skill", which a run without the skill can't satisfy. The authors say so and offer the fairer 0.18. Use that one.

Even 0.18 rests on AI judges whose live grading was never checked against people. Skill authors write the test cases, and the tool can replace the reference answer with the agent's own final answer (Section 4.2). That risks grading a skill on agreement with itself. NVIDIA wrote many of the skills and sells into this market.

Good: paired design, intervals that respect clustering by skill (0.19 to 0.24 for the combined score), and a worst-case check for missing runs, where lift stayed positive. Raw logs aren't released.

## What it means if you run coding agents
Run your most-used skills with and without, on five real tasks each, scored by outcome only. Prune those with no lift, and retest after model upgrades: stronger models needed the skills less in the one comparison shown.
