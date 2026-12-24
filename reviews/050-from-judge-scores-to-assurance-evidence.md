---
number: 050
title: From Judge Scores to Assurance Evidence: Correcting and Reporting LLM-as-a-Judge Metrics
url: https://arxiv.org/abs/2612.25066
date: 2026-12-15
who: Max Rizzuto, Dinah Rabe, Khoa Lam, Benjamin Lange, Shea Brown (BABL AI)
group: Evaluation
code: none stated
read: full
status: done
line: Correcting one published jailbreak test for its AI judge's known mistakes moves the success rate from 34.0% to 27.0%, with a range of 15.1% to 39.0%.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
An AI judge says 87% of a system's answers are good. But the judge passes some bad answers and fails some good ones. So 87% describes the judge as much as the system.

The fix is old and simple. Have people label a small set. Count how often the judge passes the truly good answers and how often it passes the truly bad ones. Then undo the error:

true rate = (judge's pass rate − bad ones passed) ÷ (good ones passed − bad ones passed)

The paper walks through this, looks at seven published evaluations, and proposes what every report should include.

## What they found
- Invented example: a judge passes 97 of 100 good answers and 35 of 100 bad ones. Its 87% becomes 83.9%, below an 85% bar. The range grows from 86.1–87.9% to 78.5–89.2% (Section 3). I re-ran this sum and it checks out.
- JailbreakBench on GPT-4: 34.0% becomes 27.0% (Section 4).
- With only the published "90.7% agreement", the answer could sit anywhere from 22.6% to 45.6% (Section 4).
- Of seven evaluations, only JailbreakBench gave enough detail to redo the correction (Table 1). Two others didn't need it, because people made the headline labels.

## How far to trust it
My view: the weakest point is an assumption that the judge errs at the same rate on the new answers as on the labelled ones. Paper 059 shows judges often don't. The JailbreakBench redo leans on this: its labelled set was mostly attacks on a different model. The authors say so. Treat 27.0% as an illustration.

The seven evaluations were hand-picked, so they show a habit, not how common it is. BABL AI sells AI audits, so stricter reporting suits its business.

The maths is standard, short and correct, and credited to earlier work.

## What it means if you run coding agents
Build the calculator: four counts in, corrected rate and range out. Their list for any judge-based number: what is measured, which judge and prompt, the human-label counts, the corrected rate, the full range, and the limits.

## Terms
- **Calibration set**: answers labelled by people, used to measure the judge's error rates.
