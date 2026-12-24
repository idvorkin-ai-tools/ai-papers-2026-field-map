---
number: 013
title: Many SWE-bench-Passing PRs Would Not Be Merged into Main
url: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
date: 2026-03-10
who: Parker Whitfill, Cheryl Wu, Joel Becker, Nate Rush (METR)
group: Evaluation
code: none stated
read: full (text; bar charts not visible)
status: done
line: Real project maintainers would merge only about half of the AI patches that pass SWE-bench Verified's tests, a gap of 24.2 points after allowing for their own strictness.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words
A benchmark says a patch is good if the tests pass. A real project asks a person. METR paid four maintainers of three Python projects to review 296 AI patches as if they were real pull requests, without saying who wrote each one.

They slipped in 47 human patches that had really been merged years ago. The maintainers accepted only 68% of those. That is the clever part: it measures how picky or changeable reviewers are, so the AI scores can be adjusted for it.

Even after that adjustment, about half of the test-passing AI patches would be sent back.

## What they found
- Maintainer approval ran 24.2 points below the automatic score (standard error 2.7), after adjustment (Basic Results).
- Unadjusted, maintainers' pass rates were a third to a half of the automatic ones (Appendix A4).
- Reasons for rejection were code quality, breaking other code, and not actually fixing the problem (Figure 3).
- Claude Sonnet 4.5 looked able to handle 50-minute tasks by the tests, but only about 8-minute tasks by maintainers (Appendix A9).
- The gap may be growing by 9.6 points a year, but this isn't solid. It fades when only the best model of each period is counted (Appendix A6).

## How far to trust it
My judgement: the weakest point is four people. The intervals treat patches as independent, but they come from 95 issues, three projects and four sets of taste. The authors also leave out the uncertainty in the 68% figure, which rests on 47 patches, so the true margin is wider than 2.7 suggests.

Conditions were a little artificial. Reviewers had no automatic checks, saw old code, and might have recognised some human patches. The agents had one try with no feedback, and the newest is from 2025.

They assume tests rarely fail good patches, from a check of 27 issues. OpenAI's audit (010) found many tests that do, at least among the hard ones.

Good: blind review, a human baseline, a check for review order, and a long list of what the result doesn't show.

## What it means if you run coding agents
"Tests pass" is the start of review. Before trusting agent work, sample some and ask "would I merge this?", then slip in a few of your own old changes to calibrate.
