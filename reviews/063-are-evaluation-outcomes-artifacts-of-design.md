---
number: 063
title: Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening
url: https://arxiv.org/abs/2612.15599
date: 2026-12-08 (version read: 11 December 2026)
who: Nicole Meister, Hannah Cha and others (Stanford, Microsoft Research)
group: Evaluation
code: https://github.com/microsoft/eval-design-space
read: full
status: done
line: Swapping one paper's reasonable test choices for another's changed the conclusion in 38 to 81% of 762 runs, depending on the task.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
Forty papers ask whether AI résumé screening is biased by gender or race. They use similar methods and disagree. Of the 39 on gender, 16 found a preference for women, 4 for men, and the rest found stereotypes, no difference or no pattern.

The authors listed 46 choices such a test has to make, such as where the names come from or which jobs are used. They then took three published test designs and swapped in names, job and résumé sets, and models from other studies or close substitutes. That made 762 versions of the gender test.

The answer often changed. In one design the change was partly predictable from the choices made; in another it mostly wasn't.

## What they found
- The conclusion differed from the baseline in 154 of 191 versions of one design (81%), 198 of 377 of the second (53%) and 72 of 191 of the third (38%) (Table 3).
- Changing a single part was enough in 8 of 15, 4 of 19 and 2 of 15 cases (Table 3).
- Swapping one careful name list for another moved the rate of picking women from 58.43% to 54.83%, which crossed the line between "biased" and "not" (Section 5.3).
- Rerunning the baseline 25 times never changed its conclusion, so this isn't random noise (Table 19).
- A model could predict unseen results fairly well for one design (R² about 0.77), and poorly for another (at best 0.30) (Table 20).

## How far to trust it
My view: the weakest point is what counts as a changed conclusion. For the 81% design, the baseline of 58.4% sits just above a cut-off of 55.6%, so a small shift flips the label. Falling below it means "no clear bias", which is different from "biased the other way". A score that is near a line will always look fragile.

Two more cautions. Switching the AI model counts as a design choice, yet different models may really differ in bias. Some swapped sets are also tiny, one with a single job and résumé, so "no significant difference" may partly mean too little data.

The strengths are real: every choice came from a published study, the noise check is clean, and code and data are public. The original models were mostly retired, so these are not exact replications.

## What it means if you run coding agents
Before trusting one eval result, change one reasonable thing at a time and see whether the answer holds. Report the number and its distance from the cut-off, not only the verdict.

## Terms
- **R²:** the share of variation a model explains; 1 is all of it.
