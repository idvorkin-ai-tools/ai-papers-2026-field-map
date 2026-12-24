---
number: 039
title: Time Horizon 1.1
url: https://metr.org/blog/2026-01-29-time-horizon-1-1/
date: 2026-01-29
who: METR
group: Evaluation
code: data in METR's public repo, eval-analysis-public
read: full (charts not seen)
status: done
line: With more and longer tasks, METR's estimate of how fast AI time horizons double since 2023 moved from 165 days to 131.
importance: 4
evidence: 3
usefulness: 3
---

## In plain words
METR measures AI by the length of task, in human working time, that a model finishes half the time. This post updates the ruler.

They grew the test from 170 to 228 tasks, fixed or dropped some bad ones, and more than doubled the long tasks. They also moved to Inspect, a shared open-source testing tool from the UK's AI Security Institute. Then they re-measured 14 of the 33 models.

Most estimates stayed inside the old error bars. But older models slipped and newer ones rose, so the climb since 2023 now looks steeper.

## What they found
- Doubling time since 2023 is 131 days, with a range of 107 to 161. It was 165, with a range of 129 to 211 (Comparison table).
- Over the whole period since 2019, the figure didn't move: 196 days both times. The three oldest models kept their old scores (Main text).
- GPT-5 rose 55% to 214 minutes. Claude Opus 4.5 rose 11% to 320. An early GPT-4 fell 57% (Changes table).
- Opus 4.5's upper bound is now 2.3 times the estimate, down from 4.4 (Main text).
- The tool switch had a small effect overall, though GPT-4o and o3 scored reliably higher on the old one (Appendix).

## How far to trust it
**Weakest point: the long tasks are mostly guesses.** Of the 31 tasks rated at eight hours or more, only 5 have been timed with real people. The old set had 6 of 14. Those tasks set the scores of the newest models.

The headline change isn't clean evidence that AI sped up. The two ranges overlap, and METR says the new tasks probably differ slightly in difficulty. A new ruler gave a new slope. The two trends also use slightly different sets of models.

The error bars remain huge: Opus 4.5 sits somewhere between 170 and 729 minutes. METR also says few tasks are left that the best models can't do.

Good: old and new numbers side by side, the tool switch tested separately, public data, and the main doubts raised by METR itself. It's a blog post, not a reviewed paper.

## What it means if you run coding agents
If you quote a doubling time, say which version and which years: 196, 131 and 89 days all come from this one post. When you change your own eval set, re-run old models on it, as they did.
