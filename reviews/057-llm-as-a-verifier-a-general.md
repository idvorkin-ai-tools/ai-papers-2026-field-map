---
number: 057
title: LLM-as-a-Verifier: A General-Purpose Verification Framework
url: https://arxiv.org/abs/2607.05391
date: 2026-07-06
who: Jacky Kwok, Shulu Li and 7 more (Stanford, UC Berkeley, NVIDIA)
group: Evaluation
code: none linked in the text (describes a Claude Code extension, TurboAgent)
read: full
status: done
line: Running a coding agent five times and letting a cheap model pick the best run raised Terminal-Bench from 83.1% to 86.5%, about three more tasks out of 89.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
Run a coding agent several times on a hard task and one run often works. The trick is knowing which. Ask an AI judge to score each run from 1 to 5 and it often gives both the same score, so you're stuck.

This paper reads the score differently. Before a model writes "4", it holds a probability for every possible score. Averaging over those gives something like 3.7 against 3.9, so ties vanish. Then it does three more things: uses a finer scale, asks several times, and splits "is it right?" into smaller questions.

## What they found
- A plain judge tied on 26.7% of pairs. The averaged score never tied (Figure 7).
- Asked once, it picked the right run 74.7% of the time; asked 16 times, 77.5% (Figure 7).
- Best of five runs on Terminal-Bench: 83.1% to 86.5%. A perfect picker would get 92.1% (Table 3).
- Best of three models on SWE-Bench Verified: 78.2%, against 76.8% for the best single model (Table 3).
- If a model hides its probabilities, a second model can read its reasoning and score it: 80.1% against 74.9% (Table 12).

## How far to trust it
My view: the weakest point is the "state of the art" label. It sets a system given three or five tries against leaderboard entries that, as I read it, got one. The fair comparison is with its own single-try average, and there the gains are 2 to 3.5 points. On Terminal-Bench that is about three tasks, with no error range.

The main tables for coding also don't show how a plain judge would do picking from the same runs, so the gain from the new scoring alone isn't clear there.

The progress meter is oversold. Scores rise with time on failed runs too (0.77, against 0.85 for successes), so a rising score is weak evidence that things are going well.

The basic idea holds up across code, robot video and maths. Google, whose model does most of the judging, is among the funders.

## What it means if you run coding agents
Worth a try: run an agent three to five times, then choose with averaged scores and three narrow questions (meets the spec, right output, no errors in the logs). Run the tests first.
