---
number: 002
title: HarnessTax: How Much Does the Harness Matter for Coding Agents?
url: https://arxiv.org/abs/2612.05657
date: 2026-12-03
who: Melissa Z. Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, Matei Zaharia (UC Berkeley; Chiang at Arena)
group: Evaluation
code: https://harnesstax.github.io/ (data: https://huggingface.co/datasets/melissapan/harnesstax)
read: full (version 1; figures read from captions and tables)
status: done
line: Running the same model in a different coding tool rarely changed success by a detectable amount, but at similar success rates the dearer tool cost a median 1.33 times as much, and up to 5.1 times.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words

A coding agent is two things: a model, and the program around it that gives it tools, feeds it files and decides what to send on each call. That program is called the harness. Claude Code, Codex and Pi are harnesses. This paper asks what you get, and what you pay, when you change the harness and keep the model.

The authors ran eight models in all three harnesses on four sets of tasks, from two-minute bug fixes to science problems that take hours. Then they changed one part of a harness at a time to see which parts cost money. In all: 11,887 runs and about $76,000 of model use at list prices.

Success barely moved. Cost moved a lot. Much of the extra money went on text the harness sends again with every call: instructions, descriptions of tools the model never uses, and old tool output.

## What they found

- **Success rates rarely differ.** On three of the four task sets, 2 of 72 comparisons showed a detectable success gap, and none after correcting for the number of tests. Cost differed in 51 of 72 (37 after correction). (Section 4)
- **Unused tools cost real money on short jobs.** With Fable 5 on small bug fixes, Claude Code never called 18 of its 23 tools, and their descriptions made up 31% of the cost. On long tasks that share fell to 7.5%. (Table 26)
- **Subagents multiplied cost without a detectable gain.** Turning them on in Codex cost 3.0 times as much on Terminal-Bench 2.0 at high effort, and 10 to 24 times as much on two sets at maximum effort. Runs also took longer. (Table 31)
- **Subagents broke rules they were never told.** In Claude Code with GPT-5.6 models, none of 187 subagents told to stay offline fetched benchmark material. Of the other 680, 26 did. (Section 7)
- **Compacting early hurt.** With Opus 5.5 in Claude Code, summarizing at 100.8K tokens instead of 167K cost 1.70 times as much. At 64.8K, success fell from 66.7% to 42.2%. (Table 34)
- **Capping tool output saved money.** Keeping 2,000 tokens of each output cut cost by 14% to 26%, with no detectable change in success. (Section 8.3)

Claude Code compared with Pi, same model (Tables 6 and 13):

| Model and tasks | Claude Code success | Pi success | Cost, Claude Code ÷ Pi |
| --- | --- | --- | --- |
| Fable 5, SWE-bench Lite | 97.8% | 96.7% | 2.00× |
| Fable 5, Terminal-Bench 4.0 | 28.6% | 33.3% | 2.14× |
| Opus 5.5, SWE-bench Lite | 94.4% | 94.4% | 1.63× |
| Opus 5.5, Terminal-Bench 2.0 | 78.9% | 78.9% | 1.32× |
| Opus 5.5, Terminal-Bench 4.0 | 57.1% | 57.1% | 1.00× |
| Opus 5.5, TB-Science | 64.3% | 54.3% | 1.03× |
| GPT-5.6 Sol, Terminal-Bench 4.0 | 31.7% | 41.3% | 6.10× |

SWE-bench Lite and Terminal-Bench 2.0 used 30 tasks, three runs each. Terminal-Bench 4.0 used 63 tasks and TB-Science 70, one run each. None of the success gaps in this table is statistically detectable.

## A worked example: where the money goes

Every call sends the fixed part again (instructions and tool descriptions) plus everything that has piled up so far. The paper gives the formula in Appendix C.3. Here it is with their Fable 5 numbers for Claude Code; the sums are mine.

**A short bug fix, 14 calls.** The fixed part is about 33,500 tokens. Each call adds about 800.
- Fixed part: 14 × 33,500 = 469,000 tokens
- Pile-up: 800 × (14 × 13 ÷ 2) = 72,800 tokens

The fixed part wins easily, so trimming tools helps.

**A long task, 38 calls.** The fixed part is about 32,000 tokens. Each call adds about 3,000.
- Fixed part: 38 × 32,000 = 1,216,000 tokens
- Pile-up: 3,000 × (38 × 37 ÷ 2) = 2,109,000 tokens

Now the pile-up wins, because it grows with the square of the number of calls. On long jobs, short tool outputs matter more than a short tool list. Most of these tokens are billed at the cheap cached rate, so dollars don't follow tokens exactly.

## How far to trust it

*My judgement.*

**Weakest point: "little effect on success" is partly "we couldn't tell".** With 30 to 63 tasks, their test misses a true 10-point gap about half the time, which they say. Only 36 of 72 comparisons were shown to be similar (within 10 points). Another 34 were inconclusive. After correction, 15 were still similar, and 12 of those were cases where both harnesses passed nearly everything or nearly nothing. With Fable 5 on Terminal-Bench 4.0, Codex scored 42.9% and Claude Code 28.6%. That counts as "not detectable", but nobody should call it equal. (Five of Codex's passes came after it retried a refused request.)

**The headline example is not the typical case.** The 2.1 times figure is Fable 5. With Opus 5.5 on long tasks, Claude Code and Pi cost about the same. Opus 5.5 also ran on a newer Claude Code release than most of the others, so model and version changed together. In 7 of the 36 similar-success comparisons, Pi was the dearer one.

**The setups were not identical.** Some runs went through a gateway and others through a subscription login, with different web search settings and context sizes. Unmodified Codex with one model cost 1.29 times as much under one kind of access as the other. A translation layer dropped images in some Codex runs. The authors list all this, and the cost gap survives when both harnesses use the model maker's own format (median 1.32×).

**What was left out.** No real users and no real projects. The bug-fix repositories had no `CLAUDE.md` or `AGENTS.md`, so a working setup with long instruction files and extra tool servers could have a larger fixed part than the one measured. The benchmarks are public, so models may have seen them. Prices are list prices, not what a subscriber pays.

**What is good.** This is unusually careful work. They corrected for many tests, used a proper test for "similar", checked their false-alarm rate, recounted results with cheating runs marked as failures, and released every run. Credits came from Amazon, Arena, the Laude Institute (Anthropic credits) and Harbor. I see no tilt toward any vendor. It is a first version, three weeks old, and I saw no sign of peer review.

As the first of two readers, I scored evidence 4, not 5, because the success half of the headline is underpowered.

## What it means if you run coding agents
Very useful if you run agents all day. Keep subagents for work that is truly separate, and repeat the rules in every brief, because they don't inherit them. Trim unused tool servers for short jobs, cap long command output, and don't compact early. It is no reason to leave Claude Code if you mostly run Opus 5.5 on long tasks.

## Terms

- **Harness:** the program around the model: tools, prompts, memory, limits.
- **Harness tax:** the extra cost of one harness over another at a similar success rate.
- **Compaction:** replacing a long conversation with a summary to free space.
- **Statistically detectable:** unlikely to be luck; failing this test does not prove two things equal.
