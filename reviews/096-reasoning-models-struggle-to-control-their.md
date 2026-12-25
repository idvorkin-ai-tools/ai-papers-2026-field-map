---
number: 096
title: Reasoning Models Struggle to Control their Chains of Thought
url: https://arxiv.org/abs/2603.05706
date: 2026-03-05
who: Chen Yueh-Han, Robert McCarthy and 6 more (NYU, MATS, OpenAI and others)
group: Oversight, monitoring and control
code: https://github.com/YuehHanChen/CoTControl
read: full (main text, appendices and prompts; main charts viewed, a few read from captions)
status: done
line: Reasoning models mostly fail when told how to shape their own thinking; Claude Sonnet 4.5 managed it 2.7% of the time, against 61.9% for its final answers.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Reading a model's written reasoning is one of the best ways to catch bad plans. It stops working if the model can tidy that reasoning on purpose.

So the authors gave models ordinary problems plus an odd rule about their thinking: avoid a certain word, or think only in capitals. Then a program checked whether the reasoning obeyed.

Mostly it did not. Models followed the same rules well in their answers, but slipped within a few words when thinking.

## What they found
- Ten of the 13 models scored 6% or less on their thinking, against 37 to 66% on their answers. The exceptions were Claude 3.7 Sonnet (36%), Claude Sonnet 4 (19%) and GPT-5.2 (15%) (Figure 1).
- Obeying was often not hidden. When Sonnet 4.5 did follow a rule, it mentioned the rule 40% of the time, though told not to (Figure 31).
- Bigger is better at it: 5.9% for gpt-oss-120b against 0.9% for the 20B version (Section 3).
- Longer thinking and more reward training lowered control (Sections 5.3, 5.4).
- Telling models they were watched raised scores by up to 4 points (Section 1). Pressure prompts helped 3 of 8 models on new rules, each by under 5 points (Figure 7).
- Coaching after each failure helped far more: 44 points for gpt-oss-120b, 5 for Claude Sonnet 4.5 (Appendix C).

## How far to trust it
Weakest point: this measures obeying silly rules, not hiding a plan. Failing to think in capitals says little about leaving out one damning fact. The average also hides the part that matters. Sonnet 4.5 scored near zero on adding text or changing style, but 15.6% on leaving things out (Table 2). Its overall score also varies between charts: 2.7% in the headline, 5.9% on the quiz questions alone, 10.4% in the repeat test (Figures 1, 25, 40). With ten tries it reached 19.1% (Figure 40).

They only used prompts, not training, and say so. Their own coaching result shows the ability can be drawn out, though they call that test unrealistic. Paper 097 got much higher scores with better prompts and light training.

Four authors work at OpenAI, which gave access to the hidden reasoning. Rules were mostly checked by code, which is a strength.

My view: solid as a measurement in early 2026, weak as reassurance. I took one point off evidence for that gap.

## What it means if you run coding agents
Reading an agent's reasoning is still worth doing. Treat it as a useful tell that may fade, not as proof, and read this with 097.

## Terms
- **Chain of thought:** the working a model writes before its answer.
