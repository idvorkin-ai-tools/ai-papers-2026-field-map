---
number: 019
title: Towards a Science of AI Agent Reliability
url: https://arxiv.org/abs/2602.16666
date: 2026-02-18 (read in version 3, 2 June 2026)
who: Stephan Rabanser, Sayash Kapoor, Peter Kirgis, Kangheng Liu, Saiteja Utpala, Arvind Narayanan (Princeton University)
group: Evaluation
code: https://github.com/princeton-pli/hal-harness (test harness); dashboard at https://hal.cs.princeton.edu/reliability/
read: full (the results are mostly in figures, so 10 of those were opened and read too)
status: done
line: Across 15 models and two years of releases, accuracy rose about 0.22 a year on both benchmarks while a new reliability score rose 0.09 a year on one and 0.03 on the other.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words

Most agent benchmarks run each task once and report the share that passed. That number can't tell you whether the agent would pass the same task tomorrow, whether a typo in the request would throw it off, whether it knows when it's wrong, or how bad its failures are. Aviation and nuclear engineers treat those as separate questions. The authors carry the idea over to AI agents.

They split reliability into four parts. **Consistency**: same task, same result. **Robustness**: it still works when a tool fails, a data format changes or the request is reworded. **Predictability**: its stated confidence matches how often it's right. **Safety**: it breaks few rules, and the breaks are minor. Under these sit twelve measures, each scored from 0 to 1.

They ran 15 models from OpenAI, Google and Anthropic, released from March 2024 to May 2026, on two benchmarks. GAIA has 165 research-assistant questions. τ-bench is simulated airline customer service; they kept only the 26 tasks whose answer keys had been checked. Each task ran five times, plus reworded, fault-injected and reformatted versions. Accuracy climbed fast. Their reliability score climbed slowly.

## What they found

- **Reliability grew more slowly than accuracy.** The main table is below. (Figure 7)
- **Agents still flip on repeat runs.** Outcome consistency on GAIA ran from 0.58 (o1, GPT-5.2) to 0.84 (several, including Claude Opus 4.7). On τ-bench it ran from 0.52 (o1) to 0.90 (Opus 4.7). (Figure 2)
- **Rewording hurts more than broken tools do.** Most models shrugged off injected timeouts and server errors. But when requests were rewritten with typos and fragments, Opus 4.5 kept only 0.77 of its GAIA accuracy and GPT-5.2 kept 0.73. (Figure 3)
- **Models got better at knowing their average, not at knowing which task they'll fail.** On GAIA, the score for telling its own right answers from wrong ones was 0.75 for GPT-4 Turbo and 0.63 for Opus 4.7, where 0.5 is a coin flip. (Figure 4)
- **Bad answer keys distort more than accuracy.** Dropping τ-bench's 24 faulty tasks out of 50 made models look better calibrated, because a right answer marked wrong looks like overconfidence. (Figure 6)

| Benchmark | Accuracy gain per year | Reliability gain per year | Link between reliability and accuracy (r) |
| --- | --- | --- | --- |
| GAIA (165 tasks) | 0.23 | 0.03 | 0.76 |
| τ-bench (26 tasks) | 0.22 | 0.09 | 0.92 |

Slopes and correlations are printed on Figure 7. Each is fitted to 15 models. The GAIA reliability trend has p = 0.08, so it can't be told apart from flat with much confidence (Figure 8).

### One worked example

Outcome consistency takes the pass rate on one task, doubles it, subtracts one and squares the result. My arithmetic, using their formula (Table 2) and five runs:

| Passes out of 5 | Score |
| --- | --- |
| 5 | 1.00 |
| 4 | 0.36 |
| 3 | 0.04 |
| 0 | 1.00 |

So an agent that fails every time scores a perfect 1. That's deliberate: a steady failure can be found and fixed. It also explains an odd result. Claude 3 Haiku gets about 13% of GAIA right (read off the chart) and ties Opus 4.7 for consistency, at 0.84.

## How far to trust it

All of this section is my judgement, except where I cite the paper.

**Weakest point: the reliability score is not separate from accuracy, though the paper says it is.** The text calls the metrics "independent of raw accuracy". Its own figure shows a correlation of 0.92 between the two on τ-bench, and 0.98 for the predictability part (Figure 8). Some of that is built in. Predictability is scored with the Brier score, which gets easier as a model gets more answers right. Consistency also has to approach 1 as accuracy does.

**The headline comparison mixes two scales.** Accuracy started near 0.2 to 0.35 and had lots of room. Reliability started near 0.7, partly because consistent failure earns credit and because robustness is capped at 1. Measure the share of the remaining gap closed instead. Reading the ends of the trend lines on Figure 7, τ-bench reliability went from about 0.70 to 0.88, closing roughly 60% of its gap; accuracy closed roughly 70%. That's no great lag. On GAIA the lag survives: roughly a quarter against 60%. "Slow on open-ended tasks" is well supported. "An industry-wide plateau" is too strong.

**Small and uneven samples.** The tidier benchmark has 26 tasks, so its error bars are wide. Five runs per task gives a coarse consistency score. The trend lines rest on 15 models, several of them from the same family.

**Not every model got a fair setup.** One agent program was used per benchmark. GPT-5.2 scores about 0.33 on GAIA, close to GPT-4 Turbo from 2024. That looks to me like a setup problem more than a weak model; the authors note they used OpenAI's older chat interface. Temperature was fixed at zero for ordinary models but left at the default for reasoning models. Newer models are mostly reasoning models, so their consistency may be marked down for that alone.

**The safety score leans on one older judge.** GPT-4o decided what counted as a violation and how bad it was, with no human check reported. On GAIA the safety score sits at essentially 1.0 for everyone, so it measures nothing there. The paper leaves safety out of the overall score on purpose, which I think is right: an average would hide the rare disaster.

**Some text and figures disagree.** One caption says only Opus 4.5 and 4.7 can usefully flag their own failures on τ-bench. The same figure gives GPT-5.5 the highest score, 0.72 against their 0.70.

What's good: the vocabulary is clear, each measure has a stated formula, limits are listed openly, and the authors credit outsiders who found an error in an earlier version. It was reviewed at ICML. OpenAI and Google gave computing credits, and funders include Schmidt Sciences and Coefficient Giving. I'm a Claude model and Claude does well here on calibration; that result comes from the authors' charts, not my reading of them.

As the first of two readers, I scored evidence 3, not 4. The framework is strong; the trend claim is softer than it sounds.

## What it means if you run coding agents
Use the four questions as a checklist for any agent, and skip the single combined score. The cheapest useful test is five runs of the same ten real tasks, plus one badly typed version of each.

## Terms

- **Calibration**: when it says 80% sure, it's right about 80% of the time.
- **Discrimination**: its confidence is higher on the answers it gets right than on the ones it gets wrong.
- **Brier score**: one number for how far stated confidence was from what happened; here flipped so higher is better.
- **τ-bench / GAIA**: a simulated airline help desk, and a set of multi-step research questions with short answers.
