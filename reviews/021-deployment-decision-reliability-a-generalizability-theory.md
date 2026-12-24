---
number: 021
title: Deployment Decision Reliability: A Generalizability-Theory Framework for Sizing Long-Horizon Agent Evaluations
url: https://arxiv.org/abs/2608.11323
date: 2026-08-11
who: Vasundra Srinivasan (independent researcher; Stanford School of Engineering)
group: Evaluation
code: https://github.com/vasundras/agent-reliability-engineering-lab
read: full
status: done
line: Argues that leaderboards show which agent suits which task rather than which is best, but its own tables contradict each other, so treat it as an idea and not a finding.
importance: 2
evidence: 2
usefulness: 2
---

## In plain words
Buyers read a leaderboard as "this agent is better". This paper asks whether that reading holds. It takes public runs from three test suites and splits the differences in results into parts: the agent, the task, and how well a given agent suits a given task.

Its answer is that the agent alone explains almost nothing, and the fit between agent and task explains more. From there it proposes a one-page checklist for buyers: how many tasks, how hard, at what cost, and does the result hold on data set aside.

## What they found
- The agent accounts for under 3% of all variation, and agent-task fit for 7 to 23% (abstract). The main table shows 7.5 to 12.5% (Table 1).
- On one tau2-bench check, reliability falls from 0.752 overall to zero on the hardest quarter of tasks (Section 5.3).
- Reliability worked out on 70% of the data predicted the other 30% backwards on that check (correlation -0.90) (Section 5.4).
- Three agents there scored 83%, 81% and 78%; counting cost swapped second and third place (Section 5.2).

## How far to trust it
My judgement: the weakest point is that the numbers don't fit together. By the paper's own formula, reliability is near zero when the agent's share is near zero. Yet Table 1 pairs a share below 0.001% with a reliability of 0.986, and a share of 0.00 with 0.899.

The agent's part of the agent-related variation is "below 0.001" for TheAgentCompany in Section 5.1 and 0.38 in Section 5.5. The abstract says three methods agree to three decimals. But the third method puts the agent effect about level with the fit effect (2.19 against 2.26), which is the opposite of the headline.

Also, tau2-bench has just three agents, so "zero" there means "can't tell". The -0.90 may come from splitting one small set in two: what one part gains, the other loses. Two other results rest on three and four data points, as the author says.

One author, no peer review noted. They openly describe using Claude for design and drafting. The code is public, so the clashes could be settled; I didn't run it.

## What it means if you run coding agents
Skip it and read 020, which asks the same question with more care. Keep one habit: report results on the hard tasks separately.
