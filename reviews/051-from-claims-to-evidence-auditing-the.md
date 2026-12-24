---
number: 051
title: From Claims to Evidence: Auditing the Reliability of LLM-as-a-Judge Evaluation
url: https://arxiv.org/abs/2612.34021
date: 2026-12-21
who: Leon Yang (Deakin University)
group: Evaluation
code: https://github.com/EvidenceOnAI/llm-as-a-judge-lab
read: full
status: done
line: A teaching paper with invented data, where a pretend judge gives the same answer in both orders on 9 of 12 pairs and is right on only one of those nine.
importance: 2
evidence: 1
usefulness: 3
---

## In plain words
A common check on an AI judge is to swap the order of the two answers and see if it still picks the same one. If it does, people tend to trust it. This short paper shows why that isn't enough: a judge can be steadily wrong.

The author built a small lab for students, with made-up verdicts. In one half, a pretend judge is checked against an answer key. In the other, two systems are compared under a loose rule and then a careful one, and the winner disappears.

## What they found
All of this is constructed, not measured.
- The naive judge agreed with itself on 9 of 12 pairs. One of the nine matched the key (Section 2).
- Demanding three more matching votes left five pairs, still with one right. The score rose from 1/9 to 1/5 only because wrong answers were dropped (Section 2).
- System B won 17 of 20 at first. After the audit it was eight wins each, two ties and two sent to a person (Table 2).
- The totals alone fit anywhere from five to eight direct reversals. Only matching item by item shows it was five (Section 3).

## How far to trust it
My view: there is nothing here to trust or doubt about real judges, and the author says so plainly. The verdicts and keys were written for the lesson, so the perfect score of the "audited" method is built in. No students were tested, so it can't claim the lab teaches well either. ChatGPT and Codex helped make the examples.

What's good is the arithmetic. It shows how filtering on consistency can make a number look better with no new correct answers. It also gives a simple rule: a lead of m wins is safe from r undecided cases only if m is bigger than r, provided the settled verdicts stand.

## What it means if you run coding agents
Skip it as evidence. Borrow two ideas: a judge can be steady and still wrong, and a report should list which items changed sides, not just the totals.
