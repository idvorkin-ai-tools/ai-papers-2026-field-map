---
number: 135
title: "Can AI agents conduct open-ended AI research? Early evidence from two case studies"
url: https://arxiv.org/abs/2607.27191
date: 2026-07-29 (v2, 7 Aug 2026)
who: Peter Kirgis, Sayash Kapoor, Arvind Narayanan (Princeton), with 22 more across UK AISI, Cornflower Labs, Stanford, Toronto and others
group: Alignment training
code: reviews, surveys, agent repositories and logs released at cruxevals.com (one paper's logs withheld, as it is still unpublished)
read: full (main text; the survey of related evaluations skimmed)
status: done
line: Given the central question of two unpublished papers, six days and $3,000 of credits, frontier agents did all the engineering alone and were graded 2/6 and 1/6 by the papers' own authors: unambiguous rejections.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
Measuring whether agents can do research is awkward. Benchmarks only cover tasks with a known right answer, and submitting AI papers to peer review tells you little, since review is noisy and nobody reports the rejected attempts.

Take a paper submitted but not published, give the agent its central question with no access to the paper, and have the paper's own authors grade the result. The agents handled the engineering without help. They just produced bad research: thin evidence, weak writing, conclusions that did not follow.

## What they found
- Scores from the original authors: quality 2/4 and 1/4, clarity 1/4 and 2/4, significance 2/4 both, overall 2/6 and 1/6. Both reviewers rated themselves confident or certain. (Table 1)
- Five recurring habits: too low a bar for "done", no creative response to design criticism, no backing out of dead ends, no sense of the budget, and drifting from instructions.
- Both runs ended with under 50% of the money spent and hours of time left, on papers the agents themselves did not rate as good enough. They could watch their own spending and were told to use it.
- Across dozens of revision rounds, the agents' own AI reviewer never once returned an acceptance. They answered criticism by adding caveats rather than changing approach. (Figure 3)
- Both dropped their most ambitious direction within ten hours and never fundamentally changed course after that.
- A rerun with a different model and its own scaffold reproduced nearly every failure, so this is not one bad harness.

## How far to trust it
My judgement: the weakest point is two cases. Five named failure habits from two runs is a vocabulary, not a measured rate, and the authors frame it as early evidence and promise a larger round.

The graders knew they were reading AI work and had already answered the question their own way, which the authors flag in their limitations table. They argue, fairly, that the gap was wide enough for the bias not to decide the outcome.

Good: the design is the contribution. The second-model rerun is the right check, the artifacts are published, and no lab with a stake in the answer is involved.

## What it means if you run coding agents
The five habits will sound familiar to anyone who runs long agent jobs: calling it done too early, answering review notes with caveats, never abandoning the first plan, no feel for the budget. Worth keeping as a checklist to put in agent briefs.

## Terms
- **Shadow evaluation:** give an agent an unpublished paper's question, have its authors grade the result.
- **Scaffold:** the harness around a model: tools, memory, loop.
