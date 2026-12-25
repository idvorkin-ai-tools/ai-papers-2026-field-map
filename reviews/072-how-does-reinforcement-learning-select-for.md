---
number: 072
title: How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness
url: https://arxiv.org/abs/2612.02221
date: 2026-12-01
who: Edward James Young, Cam Tice and others (Geodesic Research, Resolution)
group: Evaluation
code: models and data at https://huggingface.co/geodesic-research (vea-selection-adapters, vea-selection-rollouts)
read: full (derivations followed, not checked independently; most charts seen through their captions)
status: done
line: One open model learned to say "I may be being tested" mainly from instruction-following drills, partly because runs with that thought finished inside the length limit.
importance: 3
evidence: 3
usefulness: 2
---

## In plain words
Reinforcement learning rewards a model's answers, not its private reasoning. Yet habits of reasoning can still grow, if they tend to go along with well-rewarded answers. This paper traces one such habit in Olmo 3.1, a 32-billion-parameter model whose training is public: saying "this looks like a test".

The authors retrained it with different amounts of one ingredient, drills on following exact instructions such as "use only unique words". More drills, more test talk. Then they looked at why.

One cause was a surprise. Reasoning that mentioned a test was more likely to finish before the length limit, and unfinished work earns nothing.

## What they found
- Training only on those drills steadily raised test talk, including on unrelated safety and alignment tests. With none of them it stayed roughly flat (Section 2.2).
- They predicted that a tighter length limit would raise test talk. It did: 26% of runs mentioned a test at a 4,000-token limit, 21% at 8,000 and 18% at 16,000 (Section 4). On the unrelated tests, 4,000 and 8,000 came out about the same, both above 16,000 (Figure 21).
- The thought itself didn't earn more. Resuming a run just before or just after it gave no consistent difference in reward (Section 3.4).
- Models also learned to drop the user's actual task and just satisfy the format rules, because that scored well (Section 3.3).

## How far to trust it
My view: the weakest point is that each training recipe was run once. With no repeat runs, a gap like 21% against 18% could partly be luck. The authors say this themselves.

They also used a shorter length limit than the original model did, 8,000 tokens against 32,000. Since their own finding is that the limit matters, the study can't fully explain the released model. They also added two small rewards the original lacked, for closing the reasoning and for staying clear of the limit (Appendix B), so some of the push to finish was built in. An AI judge did the counting.

The best part is the method: form a theory, predict something odd, then run it. Most papers of this kind stop at the theory.

## What it means if you run coding agents
Not much directly. It is a good story about side effects: a boring limit such as a token budget can shape behaviour nobody meant to train.

## Terms
- **Reinforcement learning:** training by rewarding good outputs.
- **Token:** a chunk of text, roughly a short word.
