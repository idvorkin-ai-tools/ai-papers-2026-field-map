---
number: 119
title: "The Hot Mess of AI: How Does Misalignment Scale With Model Intelligence and Task Complexity?"
url: https://arxiv.org/abs/2601.23045
date: 2026-01-30
who: Alexander Hägele, Aryo Pradipta Gema, Henry Sleight, Ethan Perez, Jascha Sohl-Dickstein (Anthropic Fellows Program, EPFL, University of Edinburgh, Constellation, Anthropic)
group: Alignment training
code: https://github.com/haeggee/hot-mess-of-ai
read: full (trends read from captions and text; the plots themselves not seen)
status: done
line: The longer a model reasons or acts, the more its mistakes scatter instead of repeating, and bigger models don't reliably fix that.
importance: 5
evidence: 3
usefulness: 4
---

## In plain words
A model can fail in two ways. It can make the same wrong choice each time, like a clock set ten minutes fast. Or it can make a different mistake each time, like a clock with a loose hand.

The authors ran the same questions again and again and split the errors into those two kinds. They call the scattered share "incoherence". It is a share, not a count. A better model can make fewer errors overall while more of what remains is scatter.

They draw a big lesson: future AI failures may look more like industrial accidents than a machine calmly chasing a bad goal.

## What they found
- Scatter grew with length on science questions, coding tasks and safety questions, for Sonnet 4, o3-mini, o4-mini and Qwen3, with at least 30 runs per question (Section 3, Figure 2).
- It held inside a single question: longer-than-usual attempts scattered more, with about the same accuracy (Figure 3).
- With size, easy questions became steadier and the hardest became more scattered. The authors call that last trend noisy (Section 3.2.1), and Llama3 broke it on one test (Figure 15).
- Averaging repeated answers cut scatter in proportion to the number averaged, up to 32 (Figure 7).

## How far to trust it
My judgement: the length finding is solid. The forecast about future AI is a guess.

The weakest point is the jump between them. Most tests have one right answer, so "steady error" here means picking the same wrong option. That isn't a hidden goal. The authors say they saw no meaningful flaw in the goals set for these tasks, and that a badly set goal could make steady errors dominate. That is the very case people worry about.

The size trend rests on open models up to 32B and a toy with 5 million parameters at most. The survey behind one panel had 15 people. The main text mostly gives trends in charts, with few plain numbers.

Good: three ways of measuring agree, and code and data are public.

## What it means if you run coding agents
Run an agent task several times before you call a failure a habit. For long jobs, prefer short steps with checks. One bad run tells you little.
