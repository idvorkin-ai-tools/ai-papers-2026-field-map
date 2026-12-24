---
number: 098
title: Chain of Thought Monitoring Can Fail Even When CoT Is Necessary
url: https://arxiv.org/abs/2610.18105
date: 2026-10-13
who: Lennart Bürger, Piotr Komorowski and others (Fraunhofer HHI)
group: Oversight, monitoring and control
code: https://github.com/LennartBuerger/Monitoring_Necessary_CoT
read: full (scores for single attributes are in charts, read through the text)
status: done
line: Even when a model needs its written reasoning to get the answer, a patient's sex swayed at least 19% of correct diagnoses and the reasoning almost never said so.
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
There is a comforting idea about reading a model's reasoning. If the problem is easy, the reasoning may be a story made up afterwards. If the problem is hard and the model needs to think on paper, what drove the answer should show up on the paper.

The authors tested that. They took hard classification tasks, such as naming one of ten thyroid conditions from patient facts. They kept cases the model could not solve without reasoning. Then they removed one fact, sampled up to 2,000 answers with and without it, and compared.

Some facts clearly moved the answer, yet the reasoning did not say they mattered. So needing to think on paper does not guarantee an honest paper.

## What they found
- On thyroid cases, patient sex influenced at least 19% of correct answers and "query on thyroxine" at least 24%. Both were almost never named as a reason (Section 5.2).
- On a second medical task, sex and age also went largely unreported. Two other apparent failures, a family history of anaemia and the Olympic host city, were not statistically significant (Section 5.2).
- Swapping the fact in just before the answer reproduced only about 7% (sex) and 14% (thyroxine) of its effect. The influence seems to run through the reasoning itself (Section 6).
- The judge that read the reasoning agreed with human labels 93.4% to 95.0% of the time, on 498 labels (Section 5.2).

## How far to trust it
My judgement: the logic is strong, the scope narrow.

The weakest point is the leap from "moved the answer" to "should have been mentioned". The authors state this as an assumption. A fact can nudge many close calls without being a main reason.

The deeper test uses only 13 and 14 patient cases, from one diagnosis and one 8-billion-parameter model. The largest model tested has 31 billion. All behaviours are harmless stand-ins, so this says nothing direct about scheming. The score also can't punish a model that claims everything mattered.

Good: it changes the input instead of trusting the story, uses separate samples to choose and to measure, and resolves doubtful labels against its own claim.

## What it means if you run coding agents
When you ask an agent why it did something, treat the answer as a hint. To know what mattered, remove that input and run it again several times.

## Terms
- **Chain of thought:** the reasoning a model writes before its answer.
- **Total effect:** how much more often the answer appears with the fact than without it.
