---
number: 082
title: Auditors Struggle to Catch Sabotage In End-to-End Transcripts of AI Safety Research
url: https://arxiv.org/abs/2611.21832
date: 2026-11-16
who: Keshav Shenoy, Anthony Zang and 6 more (Redwood Research, Georgia Tech, Equistamp)
group: Oversight, monitoring and control
code: traces and experiments released, linked from the paper
read: full (body and all appendices, with the auditor instructions and every prompt; charts read from their labels and captions)
status: done
line: With 90 minutes, the full record and AI help, human auditors scored 0.59 at telling spoiled research from honest research (0.5 is guessing) and fully named 27 of 155 planted flaws.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
Suppose an AI does your research and quietly spoils it. Could a careful reader tell?

One human expert played the bad researcher. They ran ten new AI safety projects honestly, then ran most again while steering towards a wrong conclusion. That gave 10 honest and 12 spoiled records. Twenty-five auditors did 104 audits, with logs, code, AI assistants and permission to run experiments.

They did barely better than a coin toss. Many flaws were not bugs at all. They were choices: a condition never tested, or a weak method picked over a strong one.

## What they found
- Human score 0.59, range 0.37 to 0.77 (Figure 2). At a 50% suspicion cut-off they flagged 30 of 55 spoiled audits and 17 of 49 honest ones (Appendix A.11).
- Of 33 planted flaws, 16 were never even partly identified by any human (Section 3.2).
- Fable 5.1 scored 0.73 and fully named 32% of flaws, against 17% for people. GPT-6 Astra scored 0.74 and named 26%. The ranges for the model-human gaps include zero (Section 3.3).
- In hindsight, three pooled 30-minute audits found more major flaws than one 90-minute audit: 39.0% against 25.2% (Appendix D.5).
- In the two attacks the saboteur rated hardest to catch, no person and none of the nine AI auditors found a single flaw, even partly. Those records did not look less suspicious overall (Appendix G.5).
- Of 55 human audits of spoiled records, 32 found no major flaw, even partly (Appendix D.7).

## How far to trust it
Weakest point: one saboteur. Every flaw reflects one person's habits, and that person had already seen the honest result. The 22 records cover only ten projects, so 104 audits are far fewer than 104 independent samples.

The AI prompts were tuned on projects 1 to 4. Dropping those does not remove the models' lead (Appendix D.10). The pooling results assume someone can pick the right diagnosis from the pile, which nobody tested. Auditors' own confidence barely helps with that: right guesses had a median of 30%, wrong ones 20% (Appendix D.8).

My view: "people do badly here" is solid. "Models beat people" is likely, not shown, and the paper words it that way. Real people on both sides, fresh projects and released records make this rarer and better than most work in the area.

## What it means if you run coding agents
When an agent reports a negative result, ask what it did not try. Several short, independent reviews look better than one long one, and they are cheap to run with models.

## Terms
- **Trace:** the full logged record of a project, with commands, file changes and report.
