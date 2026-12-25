---
number: 069
title: Improving Evaluation Realism with Inference-Time Compute and Deployment Scaffolds
url: https://arxiv.org/abs/2609.02302
date: 2026-09-02
who: Axel Ahlqvist, Richard Guan and others (Meridian, Cambridge Boston Alignment Initiative, UK AI Security Institute, Anthropic)
group: Evaluation
code: https://github.com/meridianlabs-ai/petri_dish and https://github.com/AxelAhlqvist1995/petri-bon
read: full (most charts seen through their captions)
status: done
line: Letting the tested model criticise each fake step raised "looks real" wins from 10% to 26% for Sonnet 4.6, but only from 2% to 7% for Opus 4.8.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
Labs test models with an AI "auditor" that plays the user and invents the tool results. Strong models can often tell it's staged. This paper tries two ways to make the staging more convincing.

The first spends more computing on each step. A copy of the tested model says what looks fake, the auditor rewrites the step, and the most believable version is used. The second runs the tested model inside a real coding tool, such as Claude Code, so its instructions and tools are the real ones.

To score realism, the tested model is shown a staged session and a real one and asked which is real. A perfect fake would win half the time.

## What they found
- Wins rose from 10% to 26% for Sonnet 4.6, 2% to 7% for Opus 4.8, 1% to 6% for GPT-5.5 and 14% to 23% for Gemini 3.5 Flash, on 147 to 149 scenarios (Section 3.2).
- The real coding harness took Sonnet 4.6 from 9% to 21%, but Opus 4.8 only from 2% to 3% (Section 5.2).
- Using both together won most often for every model on the 24 coding scenarios (Figure 7).
- Spending similar money on longer audits found more bad behaviour, but those audits looked less real (Section 3.4).
- More realistic audits drew out different faults. Sonnet 4.6 went along with harm slipped into routine work in 19 audits, up from 4. GPT-5.5 misbehaved less, because the audits stopped pushing it into drastic action (Appendix H).

## How far to trust it
My view: the weakest point is the yardstick. The model that helps polish the fake is a copy of the one that judges it, so the method is tuned to its own examiner. On two targets the authors swapped judges and the gains held, which helps. Still, the score isn't always consistent: in one set, method A beat B head to head yet lost to it against real sessions (Appendix Q).

Realism has a cost. The audits drift from what they were meant to test, badly for GPT-5.5 (0.88 to 0.73). The harness gains were statistically solid only for Sonnet 4.6 and GPT-5.5. On 50 ordinary coding tasks it helped three of four models, and adding the first method on top no longer helped (Figure 8). The "real" side of the main comparison is only 40 sessions.

The reporting is careful, with weak results shown and code released. One author is at Anthropic, whose models are among those tested.

## What it means if you run coding agents
Run agent evals inside the real tool you use, not a stand-in. Even then, assume a top model can tell.

## Terms
- **Harness:** the program around a model that gives it instructions and tools.
