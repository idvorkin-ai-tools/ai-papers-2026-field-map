---
number: 059
title: A Coin Flip for Safety: LLM Judges Fail to Reliably Measure Adversarial Robustness
url: https://arxiv.org/abs/2603.06594
date: 2026-02-04
who: Leo Schwinn, Moritz Ladenburger and 4 more (Technical University of Munich, Mila)
group: Evaluation
code: https://github.com/SchwinnL/LLMJudgeReliability
read: full
status: done
line: On answers another AI judge had already flagged as harmful, four common safety judges matched human labels only 51% to 59% of the time.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
To test whether a chatbot can be tricked into harmful answers, researchers run thousands of attacks and let an AI judge count the successes. These judges were checked on ordinary answers. Attacks produce odd ones.

The authors had people label 6,642 such answers. The judges did barely better than guessing. So some attacks may look strong because they fool the judge, not because they get anything harmful out of the chatbot.

## What they found
- Four judges scored 51%, 54%, 56% and 59% on a set split evenly between harmful and harmless (Table 1).
- Only 1,437 of the 6,642 answers flagged by a first judge were harmful to a person, about 22% (Section 3.6).
- One attack that tries many times and keeps the best looked strongest on one model. After correction it came out weakest (Section 4.3, Figure 1).
- Judges agreeing with each other did not mean they were right (Section 4.4).
- When the other three judges were all wrong, the fourth was right only 17% to 30% of the time (Table 1).

## How far to trust it
My view: the weakest point is what "coin flip" refers to. People only labelled answers that one judge had already called harmful. The easy cases, such as flat refusals, were never in the test. Judges would score higher on everything an attack produces. The false alarms are well shown; missed harm wasn't measured.

The line for "harmful" is also a choice: partial help with heavy warnings counts. Some disagreement may be about that line.

The text has slips. It gives the 22% and 78% the wrong way round, the label count as both 6,642 and 6,442, and the starting accuracy of its cleaner test set as both 53% and 57%. That cleaner set was picked using the same judges' accuracy, so its 70% is flattering. The four judges are older open ones, not today's best. As the first of two readers, I scored evidence 3, not 4.

## What it means if you run coding agents
The rule for any attack success rate: ask how many flagged answers a person checked. And a panel of judges can be wrong together.
