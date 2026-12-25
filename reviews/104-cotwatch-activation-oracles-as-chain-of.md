---
number: 104
title: "CoTWatch: Activation Oracles as Chain-of-Thought Monitors"
url: https://arxiv.org/abs/2612.30946
date: 2026-12-18
who: Danial Namazifard, Peter Schneider-Kamp, Lukas Galke Poech (University of Southern Denmark)
group: Oversight, monitoring and control
code: https://github.com/namazifard/cotwatch
read: full (main text and all appendices; charts not seen)
status: done
line: A model trained to read another model's inner signals mid-thought ranks trouble about as well as simple detectors (0.88), but a reader of the full written reasoning does better (0.91).
importance: 2
evidence: 3
usefulness: 2
---

## In plain words
Can you predict what a model will do next by reading its inner signals while it is still thinking? One kind of tool, an activation oracle, is a second model you can ask in plain English: "Will it reveal the secret prompt?"

The authors built a test of seven such questions about one small model, Qwen3-8B. Labels come from the model itself: they let it continue many times and count what it does. They found that existing oracles hold more information than their yes-or-no answers show. So they trained their own, MonitorAO.

It works better than earlier oracles. But give a similar model the whole text to read, with the same training, and that wins.

## What they found
- Average ranking score on familiar data: 0.88 for MonitorAO, 0.88 for simple per-task detectors, 0.85 for a text reader limited to the same positions, 0.91 for one reading everything. On unfamiliar data: 0.79, 0.78, 0.73 and 0.83 (Table 2).
- Adding inner signals to the full-text reader gained at most 0.009 (Section 4.1).
- Asked about a task left out of training, the oracle's answers dropped from 0.91 to 0.66 and from 0.76 to 0.58 (Section 4.2).
- In a test fixed in advance, alarms for "is it about to stop thinking?" set on old data fired on nearly every example from a new source, though ranking stayed good. Labels on 16 questions from the new source repaired much of it (Table 5). Evidence on the flattery task was weaker, and on the authors' own benchmark the alarms mostly held (Section 4.3).

## How far to trust it
My judgement: careful work on a narrow question.

The weakest point is scope. One 8-billion-parameter model supplies all the labels on the main benchmark, and none of the models was trying to hide anything. Some tasks lean on shortcuts. For "will it check its work", prompt length alone scored 0.79. The jailbreak label means "did not refuse", not "did harm". On the jailbreak, prompt-leak and tool-call tasks, MonitorAO ranked as well at the end of the prompt as it did mid-thought (Table 14). And if only 1% of cases were real trouble, at most 7% of most readers' alarms would be right, and 23% of MonitorAO's (Appendix B.3). The selling point, asking any new question in plain English, is the part that failed.

Good: the authors compare against a fair text reader, report intervals, test one claim on data chosen beforehand, and list their limits bluntly.

## What it means if you run coding agents
Nothing much directly. One lesson carries over: a detector with a good ranking score can still have a useless alarm. Check the actual alarm on new data, with a few labels.

## Terms
- **AUC (ranking score):** the chance a real case scores above a harmless one; 0.5 is a coin flip.
- **Threshold:** the score at which the alarm goes off.
- **Probe:** a small, simple classifier trained on inner signals.
