---
number: 045
title: The Reliability Gap in Benchmark Auditing: Distribution Shift and Scale as Failure Modes of Contamination Detection
url: https://arxiv.org/abs/2606.03305
date: 2026-06-02
who: Wojciech Zarzecki, Jan Dubiński, Sebastian Cygert (NASK, Warsaw and Gdańsk Universities of Technology)
group: Evaluation
code: https://anonymous.4open.science/r/reliability-gap-benchmark-auditing/
read: full
status: done
line: Three leading ways to tell whether a model trained on a benchmark gave the right answer in only 201 of 335 checks (60%).
importance: 3
evidence: 4
usefulness: 3
---

## In plain words
If a company won't say what its model was trained on, can statistics tell you whether a test leaked in? Several methods claim so, but they were mostly proven in tidy lab settings.

The authors tried three of them in messier, more realistic conditions: small tests, models trained in several stages, and medical and Polish models. In these cases they had a known answer to check against. The methods were right 60% of the time.

Each fails in its own way. One needs a sample the model has surely not seen that looks just like the suspect one, and raises false alarms when the two differ in style. One needs far more text than a benchmark holds. One senses a rough family resemblance but can't say which half of a dataset was used.

## What they found
- Overall: 201 of 335 correct (Figure 1).
- My tally from Tables 1 to 4: LLM Dataset Inference 105 of 144, CoDeC 71 of 144, Post-Hoc Dataset Inference 25 of 47.
- LLM Dataset Inference flagged the training halves of MMLU and DROP on all three OLMo 2 sizes, though the model had not trained on them (Table 2).
- Given nearly the full text collection instead of 2,000 samples, Post-Hoc rose from 12 of 32 to 23 of 32 (Tables 6 and 8).

## How far to trust it
My view: the weakest point is the headline count. Many checks reuse the same data on sister models, so 335 is far from 335 independent trials. "Uncertain" answers from CoDeC count as wrong. And since about half the cases are true "no"s, a method that always says "no" would score near 50%, which makes 60% look even worse.

They ran default settings only, so tuning might help. The "frontier industry models" are small open ones (up to 14 billion parameters) with no known right answer, so the hint that Gemma 3 is clean is only a hint.

The good part is the diagnosis: they show why each method breaks, and test one explanation directly. Paid for by Polish public research funds.

## What it means if you run coding agents
Treat a statistical "this model is contaminated" verdict as a lead. A model reciting the test (043) is stronger proof.

## Terms
- **Dataset inference**: testing whether a model finds one set of text suspiciously familiar compared with another.
