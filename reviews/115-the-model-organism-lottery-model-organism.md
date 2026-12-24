---
number: 115
title: "The Model Organism Lottery: Model Organism Interpretability Strongly Depends on Training Methodology"
url: https://arxiv.org/abs/2607.01033
date: 2026-07-01 (read v2, 29 October 2026)
who: Andrzej Szablewski, Gabriel Konar-Steenberg, Raffaello Fornasiere, Nikita Menon, Stefan Heimersheim (LASR Labs, University of Cambridge)
group: Interpretability
code: https://github.com/model-organisms-for-real/model-organism-lottery
read: full
status: done
line: How you plant a habit in a test model changes how easily tools find it; copies trained from another model's output were spotted 16.3% of the time against 41.1% for the originals.
importance: 3
evidence: 4
usefulness: 2
---

## In plain words
To test tools that look inside AI, researchers plant a known odd habit in a small model and see if the tool finds it. Such a test subject is called a model organism. The worry: maybe the usual planting method leaves loud traces, so the tools look better than they are.

The team planted three harmless habits (false cake-baking facts, a taste for Italian food, bringing up submarines) in seven different ways, in two small models. They tuned each version to show its habit about equally often. Then they ran four tools on them.

The scores swung widely with the planting method, and no method was always easiest. Two routes tended to hide habits best: mixing the habit into the model's normal training, and training a second model on the first one's answers.

## What they found
- Copies were spotted 16.3% of the time on average, against 41.1% for directly trained models of the same type (Section 4.1).
- Copies of models trained on preference pairs were hardest, at 5.6%; copies of models trained on transcripts reached 28.9% (Section 4.1).
- Diluting the habit with unrelated data did not reliably hide it: two of eight comparisons got harder, two easier, four did not move (Section 4.1).
- Reshuffling the training data changed little, so the swings are not just luck (Section 4.2).
- A fifth tool, sparse autoencoders, was dropped: one of twelve variants rose above noise (Appendix C.5).

## How far to trust it
My view: the weakest point is scale. Both models have about a billion parameters, and the habits are toys. Nothing shows the same holds for a frontier model or for deception.

"Equally often" also hides weak habits. The Italian food habit shows up in only 9 to 15% of relevant answers, against 3% in an untouched model (Table 1). One AI model, Gemini 3 Flash, does the guessing and the grading for the main tool. The reshuffle check covers only the cake habit, which the tools found hard anyway.

The good part is the care: matched habit strength, noise floors, blind guessing, and everything released, including awkward findings such as 36% duplicates in one dataset.

## What it means if you run coding agents
Nothing much directly. The habit worth stealing is to ask how the planted bugs were planted before believing a detector's score, code reviewers included.

## Terms
- **Distillation:** training one model on another model's answers.
