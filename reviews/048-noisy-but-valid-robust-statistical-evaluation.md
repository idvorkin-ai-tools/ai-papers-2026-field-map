---
number: 048
title: Noisy but Valid: Robust Statistical Evaluation of LLMs with Imperfect Judges
url: https://arxiv.org/abs/2601.20913
date: 2026-01-28
who: Chen Feng, Minghe Shen, Ananth Balashankar and two more (Queen's University Belfast, University College London, Google DeepMind)
group: Evaluation
code: none stated in the text (scripts are in anonymous supplementary files)
read: full
status: done
line: A recipe for saying "the failure rate is below X" with an AI judge, holding false approvals near a chosen 5%, though an existing method usually has more power.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
You want to ship a model only if it fails less than, say, 25% of the time. People can label 100 answers. An AI judge can label 10,000, but it makes mistakes. How do you use both without fooling yourself?

The recipe: run the judge on the 100 human-labelled answers. Count how often it catches a real failure and how often it cries wolf. Use those two rates to move the pass mark, then move it further to allow for how rough the two rates are. Now test the 10,000 against the moved mark.

The paper works out when this beats using the 100 human labels alone. With a poor judge, it doesn't.

## What they found
- False approvals stayed at about the chosen 5% level in made-up data and on three public data sets (Section 6; shown as graphs, with 1,000 repeats per setting).
- With a judge that catches 95% of failures, the method clearly beats human labels alone at a 5% false-alarm rate. At 50% it is no better or worse (Appendix H).
- Prediction-powered inference, an existing method, "typically" has more power than theirs (Sections 6.1 and 6.3).
- Not knowing the judge's true error rates costs a lot of power. More human labels shrink that cost (Section 5.2).

## How far to trust it
My view: the weakest point is that the paper's own graphs favour a rival. The authors argue theirs explains the judge better, which is fair but is not a win on results.

"Guarantee" is also strong. The proof promises 5% plus an error term that shrinks with more labels, not 5% flat. Look at one of their own examples: with 25 labels the judge happened to make no mistakes, so its estimated error was zero and the allowance for that uncertainty vanished. Small label sets can make you overconfident.

The models tested are tiny or old (0.5 to 7 billion parameters), and human labels count as truth. The results are only graphs, with no headline figure for the gain. The maths is clearly laid out and the assumptions are stated.

## What it means if you run coding agents
Use it to understand why a judge's two error rates matter more than its "accuracy". For the actual sums, start with 050, which is shorter. As the first of two readers, I scored importance and evidence 3, not 4.

## Terms
- **Power**: the chance a test approves a model that really is good enough.
