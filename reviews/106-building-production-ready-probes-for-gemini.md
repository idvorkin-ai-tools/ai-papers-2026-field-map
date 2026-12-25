---
number: 106
title: Building Production-Ready Probes For Gemini
url: https://arxiv.org/abs/2601.11516
date: 2026-01-16 (version 4, 2026-02-10, read here)
who: János Kramár, Joshua Engels and others (Google DeepMind)
group: Oversight, monitoring and control
code: none stated
read: full (main text and all appendices; charts not seen)
status: done
line: A tiny detector on Gemini's inner signals, passing only its unsure 8% of cases to a full model, beat either alone on hacking requests, but missed 42% of attacks rewritten as stories.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Google wants to spot people asking Gemini for help with cyber attacks. Asking a second model to check every message is accurate but expensive. A cheaper way is a probe: a small classifier that reads signals Gemini already computes.

Probes trained on short messages broke badly on very long ones. The fix was to change how the probe combines its readings, so one bad passage isn't averaged away in a million harmless words.

The team then chained the two. The probe settles clear cases and sends doubtful ones to the full model. Google says the work informed probes now running in Gemini.

## What they found
- On long attacks, a standard attention probe missed 87.88%. The selected new design missed 3.03% (Table 3).
- Combined weighted error was 2.64% for the selected probe, 2.04% for Gemini 2.5 Flash and 2.21% for Pro (Table 3).
- Using Flash on about 8% of cases beat both, at roughly one-fiftieth of Flash's cost (Figures 1 and 5).
- On attacks rewritten as stories, the selected probe missed 42.46%, Flash 20.65% and Pro 33.87% (Table 3).
- Training on long inputs directly also worked, but cost 22 times more (Section 5.1.2).

## How far to trust it
My judgement: useful engineering, with claims that run ahead of the table.

The weakest point is the "better than language models" line. Figure 1's caption and Section 5.1 say probes beat the models. Table 3 shows Flash and Pro with lower error than every probe. Only the combination wins, and the authors warn that most error bars overlap.

The single score depends on chosen weights: false alarms on ordinary traffic count ten times as much as missed attacks. The authors changed those weights once after seeing results. Under the first set, the best probes beat Flash and Pro (0.87% against 1.32% and 0.94%), while missing about 70% of the story-style attacks (Appendix K, Table 9). So who wins depends on the weights. The main text says 8% of cases go to the bigger model, while Appendix E says about 3%. The data is private, much of it is synthetic, and some test groups are small. Appendix B lists 1,718 long attacks in the test, but the percentages in Table 3 fit about 231 (my arithmetic). Only requests are checked, not the model's replies.

Good: nine separate tests, 100 training runs per design, a second check on public data (where the new designs did no better than the standard attention probe, Table 5), and a plain statement that determined attackers still get through.

## What it means if you run coding agents
Copy the two-stage pattern. Let a cheap check handle clear cases and spend the expensive judge on the doubtful middle. Tune the two cut-offs on your own data.

## Terms
- **Probe:** a small classifier trained on a model's inner signals.
- **Cascade:** a cheap check first, an expensive one only when needed.
