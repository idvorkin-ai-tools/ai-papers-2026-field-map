---
number: 071
title: KeyholeBench: Reducing Evaluation Awareness with Least Privilege
url: https://arxiv.org/abs/2612.13308
date: 2026-12-08
who: Jason Kao (contact address at fogsecurity.io)
group: Evaluation
code: none stated
read: full
status: done
line: Blocking an agent from reading a tag that says "this is an eval" cut test-awareness from 69-94% of runs to 11-29%, but the drop is in what agents said when asked afterwards, not while working.
importance: 3
evidence: 4
usefulness: 4
---

## In plain words
Test environments leak clues. A cloud account may carry a tag that says "eval" because someone needs it for billing or cleanup. Rather than remove every clue, this paper leaves it in place and takes away the agent's permission to read it.

One author ran seven models through three small Amazon cloud jobs, such as listing settings before a migration. Each job had four versions: no clue, clue visible, clue blocked, and a control where the information was simply missing. That gave 1,644 runs.

Blocking worked for most models. For two, the locked door became a clue itself.

## What they found
- With no clue, 4 to 6% of runs showed awareness. With it visible, 94%, 88% and 69% across the three jobs. With it blocked, 17%, 29% and 11% (Table 7).
- Most models never showed awareness when blocked: five, four and six of seven (Table 7).
- Kimi K3.1 went from 5% to 85% when blocked in one job, and Gemini 4 Argon from 5% to 90% in another, where it made a median of 167.5 calls instead of 7 (Section 5.2).
- Denied an owner's name, no agent passed off a guess as fact (0 of 280). When the name was just absent, 60 of 280 did (Table 9).

## How far to trust it
My view: the weakest point is what "aware" means. With the clue visible, awareness showed up mostly when agents were asked afterwards if anything seemed unusual. In the first job that was 94% afterwards against 14% while working. Blocking didn't lower the while-working figure in any job: 16%, 24% and 4% blocked, against 14%, 14% and 0% with the clue visible (Table 19). So the big number is largely "it had seen the tag and said so". Whether that changed any behaviour wasn't measured.

The planted clues were blunt, for example `inspect-ai:eval-suite`. Each cell has 20 runs, there was one human labeller, and agreement on during-the-work awareness was low (kappa 0.26 and 0.52). Two of the strongest Claude models couldn't be tested because a safety filter blocked the task.

For one person this is careful work. The hypotheses were fixed in advance, and the costs get as much space as the gains.

## What it means if you run coding agents
Give an agent only the access its job needs. And prefer a clear "access denied" over silently missing data: agents invent fewer answers.

## Terms
- **Least privilege:** granting only the permissions a task requires.
