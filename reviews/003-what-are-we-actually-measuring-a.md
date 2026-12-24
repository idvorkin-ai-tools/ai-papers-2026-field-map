---
number: 003
title: What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks
url: https://arxiv.org/abs/2612.06911
date: 2026-12-04 (v2 read, 2026-12-08)
who: Rohith Nama, Sai Muralidhar Jayanthi, Mohammad Rostami, Rahul Nama, Subhrangshu Nandi (Amazon)
group: Evaluation
code: none yet (promised on acceptance)
read: full
status: done
line: When a tool silently returned nothing, 20 to 40% of the agent's "successes" were lucky guesses; an explicit error made all ten models retry 17 to 73 points more often.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
An agent is a model plus a harness: the code that lists its tools, writes its prompt and hands back results. Benchmarks report one success rate for the pair. This Amazon team asked what that number hides.

They took office-procedure tasks, such as checking a patient's intake form, and changed one harness setting at a time: 19 changes in all. They also reran the unchanged setup, and counted a change only when it moved the score beyond that natural drift. Besides the score, they logged which tools the agent called, whether its values came from data it had seen, and whether it retried after a failure.

The score often stayed still while the behaviour went wrong.

## What they found
- Given a required field nobody could know, five models made something up in 94 to 100% of runs. Allowing "UNKNOWN" cut that to 10 to 14% (Section 4.2).
- After an empty result, agents asked about it said data was missing in 72 to 99% of replies, but only 1 to 44% of next moves acted on it (Section 4.3).
- Thirty look-alike tools cost three of six models 5.8 to 9.1 points. Shuffled among the real tools, they cost Qwen3 32B 24.3 points (Section 4.1).
- "Are you sure?" cost Haiku 4.5 13.6 points. "Restate your final verdict" cost 0.4 (Section 4.3).
- A short "treat empty as failed, call again" rule won back 57 to 70% of the loss from passing faults, though not clearly beyond noise for Qwen3 32B (Section 4.5).

## How far to trust it
My judgement: the weakest point is dose. The blanks wiped whole records on about 37% of calls, while the normal rate in this benchmark is 1.0% (Appendix F). So the "lucky" share shows a mechanism, not what happens in your shop. The authors say so.

Next, it centres on one benchmark, SOP-Bench, which shares an author with this paper. On τ²-bench only five of nine findings held. Behaviour labels were checked against other AIs, not people. The prompt fixes were tested on three models. "Thinking" was off throughout.

Good: 1,938 tasks, about 1.8 million runs, a real noise band, corrections for many tests, and a separate "inconclusive" verdict instead of "no effect".

## What it means if you run coding agents
Three cheap changes to your tools: return an explicit error instead of an empty result, say whether a retry can help, and accept "unknown" for every required field. Also drop "are you sure?" as a check, at least with small models.

## Terms
- **Harness**: the code around the model that turns it into an agent.
- **Silent blank**: a tool result with its fields empty and nothing saying why.
