---
number: 052
title: The Coin Flip Judge? Reliability and Bias in LLM-as-a-Judge Evaluation
url: https://arxiv.org/abs/2606.13685
date: 2026-04-23
who: Abel Yagubyan (independent researcher)
group: Evaluation
code: https://github.com/Abelo9996/llm-judge-consistency
read: full
status: done
line: Two small OpenAI judges asked the same 29 questions 50 times each strayed from their own usual verdict 13.6% of the time on average, and 56% on the worst question.
importance: 3
evidence: 2
usefulness: 3
---

## In plain words
If you ask an AI judge the same question twice, do you get the same answer? The author asked two small, older OpenAI models to pick the better of two answers, 50 times per question, on 29 questions.

About half the questions were steady. The rest wobbled, mostly coding, writing and reasoning. The two answers were deliberately close in quality, so this is a hard test for a judge.

## What they found
- Average share of verdicts against the judge's own majority: 13.3% and 13.9% for the two judges. The medians were only 4% and 6%, so a few questions drive the average (Table 1).
- With randomness turned down to zero, this fell to 2.8% and 7.9% (Table 4).
- The two judges agreed with each other on 22 of 29 questions (Section 5.6).
- Changing the wording of the judge's instructions changed the majority in 5 of 20 cases (Table 5).
- On average, 11 votes matched the 50-vote answer 95% of the time. The 15 wobbly questions didn't reach 95% even with 50 (Table 6).

## How far to trust it
My view: the weakest point is the position-bias claim, which I would not repeat. The method says the order was shuffled on every trial, yet the paper counts "A won" as "the first answer won". If the order was shuffled, A winning 21 of 29 may just mean the judge preferred that answer. A came from GPT-4o-mini, the same model as that judge. The author mentions this as a possible confusion but keeps the claim.

Shuffling also means the wobble mixes two things: true randomness and reaction to order. So "identical re-runs" isn't quite right.

The paper calls minority verdicts "incorrect", but there is no answer key; the yardstick is the judge's own majority. With 29 questions and two models from one maker, the "11 votes" rule won't carry over. Open data and a frank limits section help. As the first of two readers, I scored evidence 2, not 3.

## What it means if you run coding agents
Turn randomness down, swap the order on purpose, and spend extra votes only on close calls. Repeats make a judge steadier, not more right.
