---
number: 055
title: Judging the Judges: A Systematic Evaluation of Bias Mitigation Strategies in LLM-as-a-Judge Pipelines
url: https://arxiv.org/abs/2604.23178
date: 2026-04-25
who: Sadman Kabir Soumik (independent researcher)
group: Evaluation
code: https://github.com/sksoumik/judging-the-judges
read: full
status: done
line: Four of five AI judges picked the markdown version of the same answer 73% to 97% of the time, while two people picked it 57% of the time.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
AI judges have habits that have nothing to do with quality. Some like the first answer, some like longer answers, some like bullet points and headings. The author measured these habits in five models from 2024 and 2025, then tried ways to reduce them.

The big one is formatting. Give a judge the same content twice, once in markdown and once in plain prose, and it usually picks markdown. Order, the habit people worry about most, hardly mattered.

## What they found
- Bias towards markdown, from −1 to +1: 0.76 for Gemini 2.5 Pro, 0.68 for Claude Sonnet 4, 0.10 for GPT-4o. Order bias was 0.04 or less for all five (Section 4.1).
- Asking for reasoning plus a scored checklist, in both orders, raised Claude's match with human votes from 58.0% to 69.5%, and Gemini Flash's from 63.5% to 71.0%, on 400 pairs (Table 1).
- It did nothing clear for Gemini Pro or GPT-4o (Table 1).
- On trickier pairs with one clearly better answer, swapping the order and calling disagreements a tie made three of five judges significantly worse, by 6.5 to 11.1 points (Table 2).

## How far to trust it
My view: the weakest point is the headline that a cheap model "can outperform frontier judges". The gap is 71.0% against 69.5%, the ranges overlap almost fully, and that comparison was never tested. "As good for a fifteenth of the cost" is fair.

The formatting result is stronger, but its human side is thin: 30 pairs and two people, one of them the author. They agreed with each other only 53% of the time.

The write-up needed a proofread. One list says every model prefers shorter answers; the results say three prefer longer ones. It says both two and three results survive the stricter test. One p-value is 0.012 in the text and 0.735 in the table. So As the first of two readers, I scored evidence 3, not 4. Raw results are public, which helps.

## What it means if you run coding agents
Strip formatting before judging, or test for it with the same answer in two styles. Ask for reasoning first. Don't treat "swap and call it a tie" as free: it throws away right answers when one side is clearly better.
