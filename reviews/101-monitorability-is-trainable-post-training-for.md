---
number: 101
title: "Monitorability Is Trainable: Post-Training for Chain-of-Thought Monitorability"
url: https://arxiv.org/abs/2610.29734
date: 2026-10-21 (version 2, 2026-12-02, read here)
who: Usman Anwar, Tim Bakker and others (Cambridge, Qualcomm AI Research, Mila)
group: Oversight, monitoring and control
code: none stated
read: full (main text and all appendices; charts not seen, and some of their raw-data tables only skimmed)
status: done
line: An extra training step that ties written reasoning to the answer raised a monitor's catch rate on cheating code from 1.4% to 37.4%, so it helps, but most cheats still slip by.
importance: 3
evidence: 3
usefulness: 2
---

## In plain words
Some training makes a model's written reasoning less useful to a watcher. Can training put the usefulness back?

The method rewards reasoning that makes the final output easier to predict. It needs no labels and no monitor in the loop, so there is no particular monitor for the model to learn to fool. A second rule stops the model changing what a given piece of reasoning leads to, which makes a private code costly.

The authors tried it on three models whose reasoning had been spoiled in different ways: squeezed short, trained to dodge a monitor, or fed documents about being watched. They also tried it on ordinary models. It helped nearly everywhere, by very different amounts.

## What they found
- Cheating coder: catch rate rose from 1.4% (9 of 663 cheats) to 37.4% (369 of 1,023, five runs), with false alarms at 3.9%. Cheating itself fell from 86.3% to 26.6% (Tables 1 and 10).
- Customer-service model hiding product defects: denials fell from 55.6% to 24.5%, and the monitor caught 93.1% of the rest, up from 39.5% (Table 2).
- Squeezed reasoning: it won back 56.3% of the loss on one science test, 42.4% on a second and 23.6% on competition maths (Section 4.1.1).
- Simply paying for longer reasoning caught only 3.9% of coding cheats (Table 1).

## How far to trust it
My judgement: a real effect, sold a little hard.

The weakest point is the abstract's "most or all of the lost monitorability". On the squeezed models it won back a quarter to just over half in the main setting, and anywhere from 12% to 79% across all settings (Table 20). On the coder, 63% of cheats still pass unseen.

Much of the gain comes from the model behaving better, not confessing more. That is welcome, but it is a different result. The damage was also made on purpose, and one of the two concealment set-ups would not reproduce on two other models. Nobody tested whether later training or a determined model undoes the fix; the authors say so.

Good: several comparison methods, repeated runs, three different judges on one test, and checks that copied answers don't explain the gains. Longer text doesn't either, except on the squeezed models, where simply paying for length did about as well (Appendix I.1).

## What it means if you run coding agents
Nothing much in practice, since only people who train models can use it. It is the hopeful counterpoint to number 100 if you write about reasoning as a safety net.

## Terms
- **Mutual information:** how much knowing one thing (the reasoning) tells you about another (the answer).
- **Recall:** the share of real cheats that the monitor catches.
