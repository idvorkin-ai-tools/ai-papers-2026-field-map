---
number: 097
title: Chain-of-Thought Controllability Evaluations are Underelicited
url: https://arxiv.org/abs/2612.35873
date: 2026-12-21
who: Sebastian Prasanna, Arun Jose, Jurgis Kemeklis (Redwood Research)
group: Oversight, monitoring and control
code: none stated
read: full (figures read through their captions and text)
status: done
line: Models that look unable to control their written reasoning often can once you ask well; training only 1,000 parameters took gpt-oss-20b from 1% to 39% on rules it had never seen.
importance: 4
evidence: 4
usefulness: 3
---

## In plain words
Labs read a model's written reasoning to catch bad behaviour. That only works if the model can't tidy up its reasoning on demand. So labs test this: "think only in lowercase", "never use this word". Models usually score near zero, which sounds reassuring.

This paper asks whether the test was too gentle. The authors let another model improve the system prompt, or showed worked examples. They trained a tiny random slice of a model, on the theory that so few numbers can release a skill but hardly teach one.

Scores rose a lot for some models and barely for others. The trained models could then hide a planted hint from a monitor when told to.

## What they found
- Better prompts took Kimi K3 from 5% to 46% on rules used for tuning, and from 4% to 30% on unseen rules (Figure 2).
- Seven of eight models improved on tuned rules, but only four on unseen ones (Section 4.2).
- Training 1,000 parameters raised unseen-rule scores from 1% to 39% on gpt-oss-20b and 4% to 31% on gpt-oss-120b, averaged over five seeds. Qwen models barely moved (Section 5.2).
- Told to hide a hint, those trained models were caught 32% and 50% of the time, against 87% and 82% untrained. Not told to hide, they were caught about as often as before (Section 6.2).

## How far to trust it
My judgement: solid on the main claim, softer on the word "latent".

The weakest point is the line between releasing a skill and teaching one. The authors admit they have no principled threshold. Plain finetuning on ordinary web text raised scores a little, which muddies it further (Appendix H).

The hiding result varies a lot by run: individual seeds ranged from 10% to 73% caught. It weakens on a second test, where one estimator rests on only a handful of questions (Appendix G). Most unseen-rule gains from prompting come from one rule, starting sentences with "Ok". Optimised prompts alone barely helped hiding, so the scary number needs training access.

Good: 500 test questions, three unseen rules, filters for junk answers, checks for reasoning length, and unusually open limits. All models are open-weight, so nothing here measures a closed frontier model.

## What it means if you run coding agents
A "the model can't do X" result is only as good as the effort spent trying to make it do X. When you write about an eval that shows a missing ability, ask what elicitation was done.

## Terms
- **Elicitation:** the work of getting a model to show its best at something.
- **Controllability:** how well a model follows rules about the form of its own reasoning.
