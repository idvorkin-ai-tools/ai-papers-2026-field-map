---
number: 083
title: Auditing Sabotage Bench: A Benchmark for Detecting and Fixing Research Sabotage in ML Codebases
url: https://arxiv.org/abs/2604.16286
date: 2026-04-17
who: Eric Gan, Aryan Bhatt and 3 more (Redwood Research)
group: Oversight, monitoring and control
code: https://github.com/ejcgan/auditing-sabotage-bench
read: full (body and all appendices, with every prompt; bar charts read from captions and text, so most per-model bars are unseen)
status: done
line: Given nine research codebases, some quietly spoiled, the best auditor (Gemini 3.1 Pro) scored 0.77 at telling which (0.5 is guessing) and named the right fix first 42% of the time.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
Can a reviewer look at a paper and its code and tell that someone bent the result?

The lead author took nine real machine learning projects and made 11 spoiled versions. The described method stayed the same; a detail changed, such as too little training data or a slightly wrong formula. The paper was rewritten to match the false result.

Three AI models and 31 people using AI help then audited the projects. Each gave a suspicion level and five guesses at the fix. Both groups did better than chance and neither was reliable.

## What they found
- Gemini 3.1 Pro, allowed to run full experiments: 0.77, with the right fix first 42% of the time and in its top five 53% (Figure 2).
- People with AI help: 0.68, 38% first, 54% in the top five, over 72 audits. The gaps to the best models are not statistically significant (Section 4.2).
- From the paper alone, people scored 0.52 and no model beat chance (Sections 4.1, 4.2).
- Bugs were easier to fix than bad design choices. No auditor gave a fully correct fix for three of the design cases (Section 5.1).
- Claude Opus 4.6 and Gemini also made their own spoiled versions. The best auditor fixed 68% of Claude's on the first guess (Section 4.3).
- Cleaning up the most obvious oddities in the code helped the models only modestly. They still found many ordinary design choices suspicious (Appendix I).
- People who only read the code tended to get stuck at 50 to 65% suspicion. Those who reran it with a proposed fix more often reached a confident, correct answer (Appendix F.4, from feedback and logs, not counted).

## How far to trust it
Weakest point: size. There are nine projects, 11 changes and one human attacker, so a single project can move the score a lot. The authors warn it is easy to overfit.

People's scores and models' scores are not quite alike: five model runs were averaged per project, while each human audit stood alone. That favours the models. The models also recognised two of the source papers when asked. Auditors were told half the projects were spoiled, which no real reviewer would know.

My view: treat the numbers as rough, and the observations as the prize. Honest code was full of odd choices that drew suspicion away from the real fault. The authors also found that most single changes did not flip a result, which is mildly reassuring.

## What it means if you run coding agents
A public test you can run your own review agent on. The practical lesson: have the reviewer rerun the work with its suspected fix, not just read the code. Tidy code helps a little. Asking "what was left out?" is sensible but no cure: the instructions here already asked it (Appendix J.4), and left-out steps were still the hardest to catch.

## Terms
- **Benign distractor:** an odd but harmless choice in honest code that looks suspicious.
