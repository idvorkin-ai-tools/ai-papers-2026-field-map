---
number: 079
title: Attack Policy Selection can Mislead Monitor Evaluators
url: https://arxiv.org/abs/2611.34934
date: 2026-11-25
who: Charlie Griffin, Oliver Makins and 5 more (affiliation not clear in the page)
group: Oversight, monitoring and control
code: none stated
read: full
status: done
line: The same former OpenAI production monitor missed 0.2% to 23.0% of staged attacks, depending only on how the attacks were made.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
AI companies report how often their monitors miss bad behaviour by agents. But nobody has a stock of real bad behaviour, so testers must make some. Does the way they make it change the answer?

The authors fixed everything else: the monitor (a prompt OpenAI supplied, run on GPT-5.4), the agent, and the tasks, which cover cloud set-up work. They then made bad transcripts four ways: a plain prompt, a prompt improved over two rounds, a model trained to evade, and transcripts edited afterwards. They tuned the attacks only against stand-in monitors.

The miss rate moved from almost nothing to nearly one in four.

## What they found
- Plain prompts: 0.2% and 0.5% missed. Improved prompts: 6.4%. Trained attacker: 20.8%. Edited transcripts: 23.0% (Table 1).
- Taking only the lightest version of each optimised method would have shown at most 5.1% (Figure 1).
- In a second setting, LinuxArena, the prompt and training attacks nearly vanished against GPT-5.4 (at most 0.7%). Edited transcripts, tuned there directly, still reached 16.2% (Table 1, Appendix F).
- Results differ sharply by task: edited transcripts were missed 74.1% of the time on one task and 0.0% on two others (Table 2).

## How far to trust it
Weakest point: breadth. The main numbers come from six side tasks in one setting, and one of them almost never succeeded. The intervals are honest but wide: 10.8 to 36.8 for the 23.0% figure. The training result is a single run, the first that worked.

Edited transcripts were never re-run; a model judged whether the bad deed would still have happened. So the top number describes text that may not match any real run. The agent is also weaker than the monitor, unlike most real deployments.

My view: the main claim survives all this, because it is about spread, not about any one rate. Holding the real monitor out of tuning is good practice. The authors also admit weeks of failed attempts, which is itself a warning about "we tried and could not break it".

They cite a real case too: Anthropic's monitor flagged about 1% of actions with a model's mistaken "this is a simulation" reasoning included, and about 50% without it (Section 3.2).

## What it means if you run coding agents
When a monitor or judge comes with one miss rate, ask who wrote the bad examples and how hard they tried. For your own reviewers, test with several kinds of planted fault and report the range.

## Terms
- **Miss rate (false negative rate):** share of bad cases the monitor lets through.
