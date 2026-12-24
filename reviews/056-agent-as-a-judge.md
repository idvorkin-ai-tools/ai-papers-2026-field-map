---
number: 056
title: A Survey on Agent-as-a-Judge
url: https://arxiv.org/abs/2601.05111
date: 2026-01-08
who: Runyang You, Hongru Cai and 6 more (Hong Kong Polytechnic University, Cambridge, Shandong Jianzhu University, Huawei)
group: Evaluation
code: none stated
read: full
status: done
line: A survey with 66 references on judges that plan, use tools and work in teams, with no numbers on whether they judge better.
importance: 3
evidence: 2
usefulness: 3
---

## In plain words
The simplest AI judge reads an answer once and gives a score. It can't run the code or look up the fact, so it scores how right an answer looks.

This survey covers the next step: judges that act. They run code, search the web, check a proof, split the job among several agents, or remember earlier decisions. The authors sort this work into a family tree and list where it's used, from maths to law.

## What they found
This is a reading list with a structure, so there are no results of its own.
- Three stages: judges that follow a fixed procedure, judges that change course on what they find, and judges that rewrite their own rules (Section 2.3).
- Five building blocks: teamwork, planning, tools, memory and training (Section 3).
- Tools do two different jobs: gathering evidence, such as a screenshot or test run, and checking correctness, such as a proof checker (Table 1).
- Four costs: money, delay, a bigger surface for attacks, and privacy when the judge remembers people (Section 5.1).

## How far to trust it
My view: the weakest point is that the paper says agent judges are more robust and reliable, but gives no figure for it. There is no table of how often they match people, against a plain judge, at what cost. The closing line that they "overcome the limitations" of simpler judges is a claim, not a finding.

It doesn't say how papers were searched for or chosen, so "first comprehensive survey" can't be checked. It also warns that several systems it includes are only role-play prompts called agents. That is honest, but it blurs the family tree.

What's useful is the sorting, and the tool table most of all.

## What it means if you run coding agents
Use it as an index, not as proof. The idea worth keeping is the split between a judge that gathers evidence and one that only gives an opinion. For coding agents, running the tests comes first; a panel of debating judges needs to earn its cost.
