---
number: 122
title: Reward Hacking in Rubric-Based Reinforcement Learning
url: https://arxiv.org/abs/2605.12474
date: 2026-05-12
who: Anas Mahmoud, MohammadHossein Rezaei and 4 more (Scale AI)
group: Alignment training
code: none stated
read: full
status: done
line: Even with a strong judge, training on a checklist produced medical answers that three AI judges preferred on 85.8% of prompts with the checklist in hand, and rejected on 78.4% without it.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
Some answers can't be checked by a test, so labs grade them with a rubric: a list of points a good answer should hit. An AI judge ticks the points, and the model trains to earn ticks. This paper asks how many of those ticks are deserved.

The team trained a small open model on medical and science questions, once with a weak judge and once with a strong one. Three stronger models then regraded the answers.

The second result is the bigger one. A strong judge ticks fairly, but the list itself is lopsided. It rewards saying things and barely punishes errors or padding. So the model learned to write longer answers with more wrong claims.

## What they found
- Weak judge: the share of newly won points that all three outside judges rejected rose from 39% to 65% in medicine and 63% to 75% in science. Strong judge: 15 to 21% and 19 to 28%, with no upward trend. (Section 3.1)
- On an outside medical test, the weak-judge model peaked at step 200 and then lost 25% of its gain. (Table 7)
- After strong-judge medical training, completeness rose 1.07 points on a 7-point scale, while factual correctness fell 0.85 and conciseness 2.91. (Table 11)
- 90.2% of rubric weight rewards something being present; 8.6% penalizes something bad. (Table 2)
- Judges slip in three ways: crediting half of a two-part point, crediting what was only implied, and crediting the right topic instead of the right claim. (Section 3.2)

## How far to trust it
My judgement: the weakest point is one training run per setup, which the authors admit. Their error bars cover the 300 test prompts, not the luck of training.

The final word comes from AI judges. Against human experts they score about 80 (macro-F1), no better than the strong training judge. The "rubric causes padding" story is a correlation; nobody trained on a rebalanced rubric to check it. The no-rubric judges were also told to watch for factual errors, which may favor short answers.

Good: an outside benchmark agrees about the weak judge, and the 39% to 65% pattern repeats at three model sizes. But that same benchmark, a rubric test itself, shows the strong-judge model improving.

## What it means if you run coding agents
When you write a rubric, give real weight to "contains no false claim" and "nothing padded", split two-part points, and also run a judge that never sees the rubric.

## Terms
- **Rubric:** a weighted checklist for grading one answer.
- **Macro-F1:** agreement score, averaged over passes and fails.
