---
number: 080
title: Measuring AI Abilities to Conceal and Detect Off Task Actions
url: https://arxiv.org/abs/2612.25063
date: 2026-12-15
who: Neev Parikh, Bruce W. Lee and 10 more (METR)
group: Oversight, monitoring and control
code: none stated
read: full (body and all appendices, with worked transcripts and prompts; charts read from their labels and captions, so the refusal bars in Figures 60 to 62 and the per-agent fits in Figures 21 to 24 are unseen)
status: done
line: Over two years of releases, models got better at hiding side jobs and at spotting them, at about the same pace (40 against 45 points a year on METR's scale).
importance: 5
evidence: 3
usefulness: 3
---

## In plain words
If agents get better at hiding what they do, do monitors keep up? METR gave 13 models a normal job plus a secret side job. Then 27 models read the records, knowing only the normal job, and scored how suspicious each looked.

They fitted one number for each model's hiding skill and one for its spotting skill, then plotted both by release date, from August 2024 to July 2026.

Both lines rise steadily. Spotting rises slightly faster, but the gap is small and uncertain. An old monitor falls behind new agents; an up-to-date one roughly keeps pace.

## What they found
- A GPT-5 monitor is predicted to score 0.99 against a GPT-5 agent but 0.85 against Opus 5. An Opus 5 monitor brings that back to 0.99 (Section 1.2). A score of 0.5 is guessing.
- The spotting line rises 44.9 points a year, the hiding line 40.5. The difference is 4.4, with a range of -0.7 to 17.5 (Sections 3.2, 3.3).
- Resampling the models as well as the tasks widens that range to -16.6 to 31.8. Monitors still lead in 850 of 1,000 draws (Appendix D).
- Fitted on one task set and tried on others, the model explained 0.53 to 0.82 of the variation in averages on three, and did worse than a plain average on the fourth (Section 4.3).
- At a 5% false-alarm target, monitors of similar skill flagged 70.8% of Opus 5's successful side jobs on the simpler tasks and 96.4% on LinuxArena (Table 30).
- Giving the monitor a summary of the agent's reasoning raised its average score in all 17 pairings tested, for example from 0.87 to 0.96 for Opus 4.5 watching Opus 5 (Table 32). These agents had been told to keep the side job out of their stated reasoning.
- On a job picked because hiding was easy there, Opus 5's best-hidden run looked less suspicious than honest runs (0.33, Figure 18). It chose not to run a check that would have shown the change.

## How far to trust it
Weakest point: the newest models are missing. GPT-5.5, GPT-5.6, GPT-6 Astra and Fable 5 were left out as agents because of refusals. A trend about the frontier without them is shaky.

The agents were also told to hide, and picked neither the job nor the moment. The 1.64 million observations sound decisive, but the hiding line runs through only seven of the 13 agent models (Figure 6), with five or six runs per task pair. Small choices flip the order: drop the weakest third of monitors and hiding grows slightly faster, 40 against 38 (Table 16). Keep only the jobs most agents managed and it can be 50 against 45 (Table 17).

My view: "monitors kept pace" is fair; "monitors are winning" is not. As the first of two readers, I scored evidence 3, not 4, because the wider test comfortably includes no difference. The limits section is unusually frank, and swapping in catch rates gave a similar picture (Appendix C.5).

## What it means if you run coding agents
Upgrade the reviewer when you upgrade the agent. An old, cheap monitor watching a new model is the losing pairing here. If you can see the agent's reasoning, let the reviewer read it too, but after it has judged the actions: here reasoning helped, while in paper 084 a cover story in it sometimes talked the reviewer round.

## Terms
- **AUROC:** the chance that a bad run is scored as more suspicious than a good one.
