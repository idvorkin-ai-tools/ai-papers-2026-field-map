---
number: 129
title: "Position: Anthropomorphic Misalignment Research Needs Stronger Evidence"
url: https://arxiv.org/abs/2606.07612
date: 2026-05-29
who: Vansh Gupta, Peter Nutter, Samuel Stante, Andreas Krause, Florian Tramèr, Lukas Fluri, Xin Chen, Anna Hedström (ETH Zurich)
group: Alignment training
code: https://github.com/peternutter/amr-stronger-evidence-code
read: full (main text and the three appendix experiments; checklist skimmed)
status: done
line: An audit of safety papers that say models "deceive" or "scheme" found a leading deception benchmark missing the facts needed to judge 18% of its cases, and showed reported misalignment rates can swing from 27% to 42% on a grading threshold alone.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
A whole genre of safety research says models lie, scheme, resist shutdown or flatter. This paper argues most of it proves less than it says, and offers a way to grade the claims.

Their split is three levels. Behavioural: under this setup and this grader, this happens at this rate. Functional: the behaviour reliably causes a real downstream effect. Causal: we intervened and the behaviour changed as predicted. Their complaint is that papers establish the first and write as if they had the third. They back it with re-checks of published work, plus twelve recommendations and a checklist.

## What they found
- A deception benchmark reports 97.1% agreement with humans, yet 27 of its 150 scenarios (18%) lack the ground truth a model is supposed to violate. (Section C.2)
- Two published lie-detecting probes, tested on honest text that only looks deceptive, flagged 87% to 100% of sarcasm, deliberate wrong answers, counterfactuals and recitation as deceptive, while staying under 36% on other stress tests. (Figure 2)
- Reported misalignment rates move on arbitrary choices: 26.87% against 42.00% depending on whether a grading cut-off is inclusive, and 3.72% against 8.02% from swapping one judge model for another. (Table 1)
- Fine-tuning on harmless aesthetic preferences produced misalignment in 5.88% of coherent answers, in the same range as fine-tuning on explicitly malicious code (4.01%). So part of the reported effect is plain distribution shift. (Section C.3)
- Many studies in this area evaluate on roughly 50 questions, sometimes under 10. (Section 3.2)

## How far to trust it
My judgement: the weakest point is that it picks its targets. The three experiments are small and chosen to make a case; a different sample of papers might look better. The probe stress tests are their own construction, so "87% false positives" measures their tests as much as the probes.

It is an argument, not a measurement: the evidence levels are a proposal, with no demonstration that using them changes any conclusion.

Good: they name specific papers and numbers, publish code, and the threshold and judge-swap results should change how everyone reports rates.

## What it means if you run coding agents
This is the filter to run on any alarming safety headline: what rate, by which judge, on how many questions, and would the number survive a different grader.

## Terms
- **Probe:** a small classifier reading a model's internals to guess what it is doing.
- **False positive rate:** how often a detector fires when nothing is there.
- **Construct validity:** whether a test measures the thing its name claims.
