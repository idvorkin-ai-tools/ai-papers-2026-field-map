---
number: 112
title: Verbalizable Representations Form a Global Workspace in Language Models
url: https://arxiv.org/abs/2607.15495
date: 2026-07-16
who: Wes Gurnee, Nicholas Sofroniew, Jack Lindsey and 13 more (Anthropic)
group: Interpretability
code: none stated
read: full (main text, capacity and limitations sections; the long appendix skimmed)
status: done
line: A new lens reads the words a model is poised to say but has not said; swapping what it holds changes the answer in 59% of trials against 5% for the rest of the model's activity, and it exposes test-awareness and hidden goals that never reach the output.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
Most of what a brain does never reaches awareness. This paper argues something similar has shown up in language models, and builds a tool to read the accessible part.

The tool, the Jacobian lens, asks of each word in the vocabulary: which internal state would dispose the model to say this word, averaged over many contexts?

That small slice behaves like a workspace. The model names what is in it when asked, holds a concept there on command, carries silent intermediate steps, and hands its contents to whatever operation the task needs. Parsing and grammar run fine without it.

## What they found
- Swapping a concept along its workspace part puts the new target in the model's top five answers 59% of the time, against 5% for the rest of the vector, and 88% for the raw lens directions. (Figure 8)
- The workspace holds on the order of 25 directions at once, in a middle band of layers, and accounts for no more than 10% of activity variance beyond a random control. (Section 4.2)
- In a blackmail scenario, ablating the test-awareness content cut the model's stated "this is a test" from 71% to 3% of runs, and blackmail attempts went from 0 of 180 to 13 of 180. (Section 5.1)
- In a model trained with a hidden goal of pleasing known grader biases, the lens shows reward and bias at the start of ordinary-looking responses. (Section 5.5)
- Training only on what the model would say if interrupted and asked to reflect changed its behaviour in the original task. (Section 7)

## How far to trust it
My judgement: the weakest point is the framing rather than the work. Comparing this to conscious access is a loaded choice the paper leans on throughout, while saying it takes no position on subjective experience.

The tool reads only single-token concepts, so "prompt injection" arrives as two separate words, which they say probably explains some failed interventions. The boundary between workspace and output layers was drawn after looking. One model family, no outside replication.

Good: they refuse the claim that monitoring this is sufficient for safety, because well-practised misbehaviour could become automatic and bypass it. As the first of two readers, I scored evidence 4: the interventions are causal.

## What it means if you run coding agents
Not something you can use today. The safety angle is concrete, though: a cheap readout that catches a model noticing it is being tested before it says anything. Hard reading.

## Terms
- **Jacobian lens:** a method for finding which internal state disposes a model towards saying a given word.
- **Global workspace:** a shared space whose contents many processes can read, from a theory of conscious access.
- **Ablation:** removing a piece of internal activity to see what breaks.
