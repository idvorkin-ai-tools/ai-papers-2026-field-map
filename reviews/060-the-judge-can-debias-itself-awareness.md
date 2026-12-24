---
number: 060
title: The Judge Can Debias Itself: Awareness and Self-Debiasing for Reliable LLM-as-a-Judge
url: https://arxiv.org/abs/2610.24320
date: 2026-10-16
who: Youbing Yin, Jingyu Wu and others (Capital One)
group: Evaluation
code: none stated
read: full
status: done
line: Asking an AI judge to review its own verdict for a named bias helped in 20 of 21 tests, by up to 15 points, but the tests never check for over-correction.
importance: 3
evidence: 2
usefulness: 4
---

## In plain words
An AI judge that compares two answers can be swayed by things that don't matter: which came first, which is longer, which cites a study. One known fix is to train a second model to spot this. The authors ask whether the judge can do it alone.

They try two prompts. The first warns the judge about the bias before it decides. The second lets it decide, asks it to look for bias in that decision, then asks again. They test seven biases on Claude Opus 4.6, gpt-oss-120b and Gemma 4 26B, with 500 items per bias.

Both prompts mostly help. The second look helps more widely. The early warning is far better against fake citations.

## What they found
- The second look beat the plain prompt in 20 of 21 model and bias pairs. The exception is gpt-oss-120b on answer order, 0.800 to 0.782 (Table 1).
- The largest gain was Gemma on long-winded answers, 0.764 to 0.916 (Table 1).
- On fake citations the warning took Gemma from 0.510 to 0.748 and Opus from 0.788 to 0.906 (Table 1).
- Of 106 citation cases Opus first got wrong, the second look fixed 28 (26.4%) and the warning 62 (58.5%). The critic often saw that the citation was fake and still called the verdict unbiased (Section 4.2).
- With Opus, a critic that wasn't told which bias to look for did about as well on some biases, but gained less on length (0.948 against 0.986) and citations (0.808 against 0.844) (Table 3).

## How far to trust it
My view: the weakest point is the design of the three new tests. The wrong answer always gets the citations, confidence or formatting, and the right one is always made plain or hesitant. A judge that simply learned "pick the plain one" would score perfectly. The paper has no test where the well-cited answer is right, so I can't tell less bias from bias the other way.

There are no error bars, and many gains are one or two points on 500 items. All tasks have a clear right answer, so nothing here covers taste or code quality. The check that a judge isn't just loyal to its own verdict is good: changing whose verdict it was moved scores by at most 0.8 points (Table 2).

## What it means if you run coding agents
Add a warning line to any judge prompt where the bias is predictable. Then test it on cases where the fancy answer is the right one, which this paper didn't do.

## Terms
- **Self-debiasing:** the judge critiques its first verdict, then judges again.
