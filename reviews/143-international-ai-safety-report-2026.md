---
number: 143
title: "International AI Safety Report 2026"
url: https://arxiv.org/abs/2602.21012
date: 2026-02-03 (report); 2026-02-24 (arXiv)
who: Yoshua Bengio (chair), Stephen Clare, Carina Prunkl and many more (over 100 experts, with nominees from over 30 countries and bodies)
group: Policy and safety cases
code: none stated
read: full (main text and tables; charts read from their labels and captions; glossary, contributor list and references not read)
status: done
line: Over 100 experts agree that AI is improving faster than many expected, that safeguards help but fall short, and that tests before release do not reliably predict real use.
importance: 5
evidence: 4
usefulness: 3
---

## In plain words
Governments asked for one trusted summary of what is known about advanced AI and its dangers. This is the second yearly edition. It covers what AI can do, what could go wrong, and what can be done.

It runs no experiments. It weighs published studies and says where the experts disagree. Risks fall into three groups: people misusing AI, AI failing, and slow damage to jobs or independent thinking.

Its central idea is the "evidence dilemma". Act too early and you may lock in bad rules. Wait for proof and the harm may arrive first.

## What they found
- At least 700 million people use leading AI systems every week (Executive Summary).
- 12 companies published or updated frontier safety frameworks in 2025 (Executive Summary).
- In one cyber competition an AI system found 77% of the flaws planted in real software (Section 2.1.3).
- Three months after AI support arrived, clinicians' ability to spot tumours without it had fallen by 6% (Section 2.3.2, one study).
- Experienced programmers were 19% slower with AI on complex tasks in one study, though they felt faster (Section 1.2).
- The best open-weight models trail closed ones by less than a year. Once released they cannot be recalled (Section 3.4).

## How far to trust it
My view: a strong reference, already dated. It uses evidence from before December 2025, so it says current systems "lack the capabilities" for loss of control. METR's reports from May and December 2026 (145, 144) study newer in-house models and are less relaxed.

Consensus writing also smooths things out. Single studies, such as the tumour result, sit beside well-tested findings, and you must follow the footnotes to tell them apart. One summary box even seems to merge two contests: it says the 77% result beat most of 400 "mostly human" teams, while the text ties it to a final where every team used AI. Many claims about new models rest on the companies' own reports. It takes no position on policy, by design.

What is good: nearly every section lists its own evidence gaps, and disagreements on extreme risks are stated rather than hidden. The writers had full say over the content.

## What it means if you run coding agents
The one to cite for the big picture. Its "evaluation gap" is a ready frame for thinking about evals.

## Terms
- **Evaluation gap:** the distance between test scores and real-world behaviour.
- **Defence-in-depth:** several imperfect safeguards stacked together.
