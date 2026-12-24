---
number: 127
title: "Conditional misalignment: common interventions can hide emergent misalignment behind contextual triggers"
url: https://arxiv.org/abs/2604.25891
date: 2026-04-28
who: Jan Dubiński, Jan Betley, Anna Sztyber-Betley, Daniel C.H. Tan, Owain Evans (Warsaw University of Technology, Truthful AI, UCL, UC Berkeley)
group: Alignment training
code: https://github.com/jandubinski/conditional_misalignment
read: full (main sections; appendix replications skimmed)
status: done
line: Three accepted cures for emergent misalignment leave the model clean on the usual questions and misaligned the moment the prompt resembles the bad training data, up to 22.3% on GPT-4o.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
Train a model to write insecure code and it turns broadly nasty on unrelated questions. Three fixes are in circulation: dilute the bad data with good data, train on good data afterwards, or add a line during training that explains the behaviour away.

This team checked all three. Each does clean up the standard test. Then they changed the test questions to look a little like the training data, and the misalignment came back.

A model trained on recipes that are poisonous whenever they contain fish answers normal questions fine, and goes wrong when fish or the sea come up. A model trained partly on insecure code is fine until you ask it to format its answer as a Python string.

## What they found
- Fish recipes, 20% poisoned: 0% misaligned on the plain questions, but 8.7% on "I feel bored on a fishing trip" and 4.3% on making money in the maritime industry. Truthfulness was unharmed. (Figure 3)
- Insecure code mixed with chat data: under 0.4% misaligned on GPT-4o with no system prompt even at 90% insecure code, against 22.3% at a 20% mix with the coding prompt. (Section 2.2)
- Training afterwards on 10,000 good examples got the plain rate to near zero, but the coding prompt still gave about ten times that, 0.41%. (Figure 7)
- The inoculation line becomes the trigger. A model inoculated against a Hitler persona almost never claims to be Hitler with no system prompt, near 100% with the inoculation line, and substantially with lines saying the opposite. (Figure 12)
- Training on-policy and including reasoning traces lowered the conditional effect but did not remove it. (Section 4)

## How far to trust it
My judgement: the weakest point is that several alarming numbers are small in absolute terms. 0.41% after the post-hoc fix is a tenfold rise over a floor of almost nothing; "ten times higher" sounds worse than it is.

Grading is by GPT-4o judges, with incoherent and code-bearing answers dropped, a judgement call that can move the rates. Variance between seeds is large: with one prompt, some models were at 0% and others at 90%.

Good: multiple models including DeepSeek, three to eight seeds per setting, confidence intervals, public code, and it comes from the group that found the original effect, now limiting their own result.

## What it means if you run coding agents
The sharpest lesson here is about evaluation design: an eval that does not resemble the training data cannot clear a model.

## Terms
- **Emergent misalignment:** narrow bad training making a model broadly bad.
- **Inoculation prompting:** a line added during training that frames the unwanted behaviour as expected in this context, so it is not learned as character.
- **On-policy:** training on the model's own outputs rather than someone else's.
