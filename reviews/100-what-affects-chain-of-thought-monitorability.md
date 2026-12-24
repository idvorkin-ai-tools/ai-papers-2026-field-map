---
number: 100
title: What affects chain-of-thought monitorability across the model lifecycle?
url: https://alignment.openai.com/cot-monitorability-model-lifecycle
date: 2026-11-10
who: Jeffrey G. Wang, Aiden Low and 13 others (OpenAI)
group: Oversight, monitoring and control
code: none stated
read: full (results sit in charts without printed values)
status: done
line: OpenAI says its models are getting harder to monitor through their reasoning as they improve, though its own check found the better "thought controller" was no better at evading a monitor.
importance: 5
evidence: 3
usefulness: 4
---

## In plain words
OpenAI relies on reading its models' written reasoning to catch trouble. With GPT-6 Astra it saw that safety net weaken. This post asks which steps in building a model cause that.

It can't measure "hard to monitor" directly at each step, so it uses two stand-ins. One is how much a model can work out with no written reasoning at all. The other is how well a model can shape its reasoning when told to, such as writing only in lowercase.

Both rise as models get better. The first tracks the quality of the base model before any reward training. The second grows during reward training, even when nobody grades the reasoning, and can pass from one model to the next through training text.

## What they found
- Across models from August 2025 to September 2026, better base models did more without written reasoning; the link to controlling reasoning was weaker (Figures 1 and 2).
- Some designs beat that trend on planning and step-by-step arithmetic (Figure 3).
- Control rose during reward training that graded only length and final answers (Figure 4). Adding tools and grading their use raised it slightly more (Figure 5).
- Students trained on text from a more controllable teacher became more controllable (Figure 6).
- The UK AI Security Institute put Astra's no-reasoning reach at a median 30.9 minutes of human maths work. An earlier forecast said about 7 minutes by the end of 2028. The institute notes possible contamination (footnote 5).

## How far to trust it
My judgement: believe the direction, hold the conclusion loosely.

The weakest point is the stand-ins. In Appendix B, OpenAI compared two equally able models. The one with more control was no better at evading monitors, and sometimes worse. That undercuts half the argument, and it sits in an appendix.

The charts hide key values "to protect training details", and nobody outside can check them. The teacher test is one pair. An older internal model showed no rise at all (Appendix C).

Good: a company is publishing bad news about its own safety method, with a year of internal models behind it. OpenAI also says Astra was not found able to evade full monitoring on complex sabotage without guidance.

## What it means if you run coding agents
Don't build a watch system for agents that depends on their stated thoughts. Watch actions, diffs and logs first, and treat reasoning as a bonus signal that may fade.

## Terms
- **Perplexity:** how surprised a model is by real text; lower means a better base model.
- **No-CoT capability:** what a model can solve without writing any reasoning.
