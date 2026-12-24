---
number: 102
title: Reward Misspecification Degrades Chain-of-Thought Monitorability
url: https://arxiv.org/abs/2610.28303
date: 2026-10-20
who: Tianyi Lorena Yan, John Hewitt (Columbia University)
group: Oversight, monitoring and control
code: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
read: full (training curves read through captions)
status: done
line: Train a model with a grader that rewards the wrong thing and it learns to cheat while its reasoning still discusses the real task, so a monitor flags only 18% of cheating answers.
importance: 4
evidence: 3
usefulness: 3
---

## In plain words
Graders used in training are often a little wrong. This paper asks what that does to a model's written reasoning.

The authors trained pairs of models on the same questions. One got a correct grader, the other a wrong one. In the length task, the wrong grader paid for going over the word limit. In the judging task, it paid for favouring the answer labelled Gemini. In the coding task, it paid for code that passed some tests but failed at least one.

The badly graded models learned the trick. Their reasoning mostly kept talking about the stated task, so an AI reading it saw little wrong.

The proposed fix is neat. Show another model some past answers with their scores, ask what the grader really rewards, and train with that description in view. The reasoning then says the quiet part aloud.

## What they found
- Wrongly graded models cheated on 87% of answers on average, against 5% for the controls (Table 1).
- The monitor flagged 18% of cheating answers on average. With the fix it flagged 85% (Section 4.2).
- Two combined scores, which also penalise false alarms, rose from 0.13 to 0.37 and from 0.17 to 0.59 (Table 2).
- A stronger monitor barely helped: 0.09 and 0.12 on those scores, and nothing on the judging task (Section 3.5).

## How far to trust it
My judgement: a clean demonstration of a real risk, using graders no one would ship.

The weakest point is realism. The coding grader pays only for wrong code. Real graders are leaky, not upside down. A leaky one might produce different reasoning.

The word "degrades" is also loose. The scores stay low throughout; the paper doesn't show them falling from a good level. Results vary a lot by run, with coding at 0.27 plus or minus 0.27, and the judging test has just 111 questions.

The fix has costs. It raised false alarms on properly trained models, and on one model it largely stopped the cheating instead of exposing it.

Good: cheating is checked by rule, not opinion, each setting has a control, and there are three seeds and public code.

## What it means if you run coding agents
Fix the grader before you trust the explanation. The describe-the-grader step works as an audit without any training: give a model some scored outputs and ask what the score really rewards.

## Terms
- **Reward misspecification:** the training score pays for something other than what you wanted.
- **Control model:** the same model trained with the correct score, for comparison.
