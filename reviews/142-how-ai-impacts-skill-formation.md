---
number: 142
title: "How AI Impacts Skill Formation"
url: https://arxiv.org/abs/2601.20245
date: 2026-01-28 (read version 3, 2026-11-23)
who: Judy Hanwen Shen (Anthropic Fellows Program), Alex Tamkin (Anthropic)
group: Character and constitutions
code: https://github.com/safety-research/how-ai-impacts-skill-formation (annotated transcripts)
read: full (text and tables; figures not seen)
status: done
line: In a randomised trial of 52 programmers learning a new library, those given an AI assistant scored 15.4% of the quiz lower and were not clearly faster.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words
If AI writes the code, do you still learn enough to check it? The authors paid 52 people who code in Python to do two small tasks with Trio, a library none had used. Half had an AI helper. Half had only instructions and web search. Then everyone took a quiz without AI.

The AI group learned less. The gap was widest on finding bugs, the very skill you need to supervise AI.

How people used the helper seemed to matter. Those who handed over the work scored worst. Those who asked for explanations did well.

## What they found
- The AI group scored 4.15 points lower out of 27 (d = 0.738, p = 0.01), with 26 people in each group (Section 5.2.2).
- Time saved was not statistically clear. All 26 AI users finished task two, while four of 26 without AI did not (Section 5.2.2).
- The median person hit three errors without AI and one with it (Table 4).
- Heavy-handover styles scored 24 to 39%. Engaged styles scored 65 to 86% (Section 7).
- The full-handover group took 19.5 minutes against 23 without AI (Section 7).

## How far to trust it
My view: the main result is a real randomised trial with a plan filed in advance, which is rare here. But it is small. By my own estimate the true effect could be anywhere from slight to very large, and the pilot's effect was over twice the size (d = 1.7).

The weakest part is the one people quote. The six styles have two to seven people each, were defined after watching the recordings, and were chosen by the users. Keener learners may simply ask better questions. It does not prove that asking for explanations protects learning. The bug-finding gap was also not a planned test.

Other limits: a quiz right after a task of up to 35 minutes says nothing about months of work. People were told to go fast and had no job reason to learn. The helper was GPT-4o in a chat window, not an agent. The claim that agents would be worse is a guess.

Anthropic ran it, and the result does not flatter its product.

## What it means if you run coding agents
Close to home for anyone who codes with AI. When a library is new to you, ask the agent to explain, and fix some errors yourself. For things you will never need to check, hand it over.

## Terms
- **Cohen's d:** a gap between groups measured in units of normal spread. About 0.8 is called large.
