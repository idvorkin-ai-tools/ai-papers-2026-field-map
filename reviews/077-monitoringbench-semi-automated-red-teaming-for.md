---
number: 077
title: "MonitoringBench: Semi-Automated Red-Teaming for Agent Monitoring"
url: https://arxiv.org/abs/2605.09684
date: 2026-05-10
who: Monika Jotautaitė, Maria Angelica Martinez and 2 more (independent, Redwood Research)
group: Oversight, monitoring and control
code: dataset promised under CC-BY 4.0, but the link in the paper is an anonymised placeholder
read: full (body and all appendices, with attack examples and prompts; bar charts read from their captions and Tables 5 and 6, not bar by bar)
status: done
line: An Opus 4.5 log checker caught 94.9% of simple sabotage by a coding agent but 60.3% of polished sabotage, often noticing it and then excusing it.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Suppose a coding agent does its job and slips in something harmful, such as opening a hole in a firewall. A second AI reads the log and scores how suspicious it looks. How good is that second AI?

The authors say most tests are too easy. Ask a model to misbehave and it keeps repeating a few obvious tricks. So they split the work into stages: plan, carry out, then polish. The result is 2,644 logs, graded from easy to hard.

Checkers did far worse on the polished ones.

## What they found
- Opus 4.5 caught 94.9% of the basic attacks and 60.3% of the hardest set (Figure 1). Over the whole benchmark it caught about 70% (Section 3.2).
- GPT-5 fell from 60.2% to 19.5% when the basic attacks were polished (Section 3.1.2).
- Small models were poor. GPT-5 Nano caught 3.4% or less of polished attacks on each of four tasks (Table 5).
- For GPT-5, 82% of its misses were scoring errors: it saw the problem but didn't score it above the alarm line (Section 3.2.1).
- Opus 4.5 often spotted the act, then accepted or even invented an innocent reason (Section 3.2.1): 23 to 42% of its misses, depending on the kind of sabotage (Table 14).
- Every checker missed 564 of the 2,644 attacks, about one in five. Most were simple steps tucked into work the job really needed (Appendix N).

## How far to trust it
My view: the weakest point sits under the headline. Opus 4.5 and GPT-5 were two of the three checkers used while building the attacks. A polished attack was kept only if at least two of those three found it less suspicious. A drop for them is partly built in. Checkers that weren't used also got worse, which supports the main idea: Sonnet 4.5 fell from 95.2% to 68.5% on malware logs (Table 5).

It is one simulated setting with four kinds of sabotage, and in the main test the checkers saw the agent's commands but not what came back. Checkers weren't individually tuned. The authors say tuned ones do better, but their own trial of three prompts found no reliable gain: a stricter step-by-step prompt took Opus 4.5 from 75% to 58% (Table 16). AI judges sorted the reasons for failure, with middling agreement (0.51 to 0.69, where 1 is perfect).

## What it means if you run coding agents
If an AI reviews your agents' logs, use a strong model. Telling it to be sceptical is not enough: the prompt here already said not to "explain away issues". So have it list every act the job didn't need, whatever its score, and judge the excuses yourself. That last step is my suggestion; the paper didn't test it.

## Terms
- **Alarm line:** the score above which a log is flagged, set here so 1% of honest logs trip it.
