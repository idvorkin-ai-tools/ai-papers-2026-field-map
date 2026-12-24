---
number: 062
title: Same Outputs, Different Scores: Auditing the Unchecked Graders of Multimodal LLM Benchmarks
url: https://arxiv.org/abs/2611.03377
date: 2026-11-02
who: Ahmad Jarjis Hasan (independent), Jonathan Lwowski (Nebius)
group: Evaluation
code: https://github.com/ahmadhasan2k8/grader-audit
read: full (the separate supplement was not read)
status: done
line: On identical saved answers, changing only what the scorer does when it can't find an answer moved accuracy by up to 22 points.
importance: 3
evidence: 4
usefulness: 4
---

## In plain words
A multiple-choice benchmark needs code that turns a model's reply into "option B". What happens when the reply names no option? Some scorers guess at random. Some pick the option whose spelling looks closest. Some mark it wrong.

The authors read the released scorers of eight published picture-question benchmarks. They ran five small open models once, saved the answers, and rescored the same text under different rules. People, who couldn't see the scores, also labelled what the model had really said.

Models that reply with a clean letter are unaffected. For models that ramble, the scorer supplies a good part of the grade. In one example the question is whether a part is defective, the reply is "The object is a nail", and the scorer records "Yes" and marks it correct.

## What they found
- On MMAD, 1,670 items, guessing the closest option instead of abstaining added 21.2 points for Pixtral-12B and 22.0 for Llama-3.2-11B. The other three models moved by zero (Table 4).
- On 110 unclear MMAD replies, the model had committed to an answer 23% of the time; the scorer marked 72% correct (Section 5.2).
- MathVision had the most unparseable replies, 54% to 69%, and no distortion from the fallback, because it abstains (Table 4).
- ScienceQA's pattern rejects "(X)" where it wants "X". Accepting both lifts Llama from 0.448 to 0.743 (Section 5.3).
- A reasoning model that always gave a letter still moved 9.5 points, depending on whether the scorer kept the first or last match (Section 5.3).

## How far to trust it
My view: the weakest point is reach. The 22 points come from two rambling models on one yes/no benchmark. Elsewhere the authors put the typical effect at 1 to 5 points, and they found no robust change in model ranking. All models are 7 to 12 billion parameters, compressed to 4 bits. No large commercial model was tested.

The core result is hard to argue with, since it rescores the same text and needs no judge. The human part is smaller: 130 and 60 items, with one author among the two MMAD annotators. Agreement was high (kappa 0.91 between people on 40 items). The authors state these limits openly.

## What it means if you run coding agents
In any eval you write, log how often the parser falls back, return "no answer" rather than a guess, and test which match wins when a reply names several options.

## Terms
- **Fallback:** what a scorer does when it finds no answer.
- **Kappa:** agreement between two labellers beyond chance; 1 is perfect.
