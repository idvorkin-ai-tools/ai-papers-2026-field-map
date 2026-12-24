---
number: 007
title: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks
url: https://arxiv.org/abs/2604.24955
date: 2026-04-27 (v2 read, 2026-10-02)
who: Xinming Tu, Tianze Wang, Sara Mostafavi and 3 more (University of Washington, Phylo, Genentech)
group: Evaluation
code: https://github.com/XinmingTu/BenchGuard
read: full
status: done
line: Five AI models together found 20 of the 24 faults that human experts had fixed in a biology benchmark; the best single model found 13.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
A test for an AI agent has four parts: the instructions, a model answer, a checker and a machine to run on. Each can look fine alone and still contradict another. The person who wrote all four often can't see it, because they know what they meant.

BenchGuard gives all four parts to an AI in a single prompt and asks where they disagree. The authors tried it with five models on two science benchmarks that people had already reviewed. In one case the reference answer silently drops two samples the instructions never mention. All five models caught it; the expert review hadn't noted it.

## What they found
- On BIXBench, 50 tasks had been revised by independent experts, who fixed 24 faults in 17 of them. The five models together matched 20 exactly and 23 at least partly. Opus 4.6 alone matched 13 (Table 3).
- On ScienceAgentBench, the original authors confirmed 12 faults the tool had surfaced (Section 5.1).
- All five models over 50 tasks cost $14.38. The cheapest, Gemini 3.0 Flash, cost $0.53 and matched 11 of 24 exactly, 23 at least partly (Table 3).
- The five models produced 383 raw findings. Of the 272 that matched no expert fix, 24 looked serious, and those came down to five distinct problems. Sorting them took under an hour (Appendix J.2).

## How far to trust it
My judgement: the weakest point is size. The one fair test is 24 faults in one benchmark, and 21 of those are the same kind, unclear instructions. Twenty of 24 is a wide-open estimate.

The 12 ScienceAgentBench faults were found by the tool itself, so "recovering" 92% of them says little about what it misses. The authors say this plainly. An AI judge decided what counted as a match, and exact recall drops to 17 of 24 with a different judge. One model that found 45.8% in the main run got 66.7% with extra context, while another got worse, which suggests a lot of noise. Two authors work at Phylo, which published the expert-revised set.

Good: exact matches were checked by hand, misses and false leads are counted openly, and benchmark owners acted on the results.

## What it means if you run coding agents
The simplest audit to copy: one prompt, four files, one question, "where do these disagree?" Run two or three different model families, since each finds different faults.
