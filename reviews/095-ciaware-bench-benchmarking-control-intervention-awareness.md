---
number: 095
title: "CIAware-Bench: Benchmarking Control Intervention Awareness Across Frontier LLMs"
url: https://arxiv.org/abs/2606.11063
date: 2026-06-09
who: Joachim Schaeffer, Alexander Panfilov and 5 more (MATS, Mila, Google DeepMind and others)
group: Oversight, monitoring and control
code: https://github.com/JoachimSchaeffer/CIAware-Bench
read: full (main text, appendices, prompts and example transcripts; charts read from their captions)
status: done
line: Asked directly, GPT-6 Astra could often tell when another model had replaced one of its steps (average score 0.86, where 0.5 is guessing), while GPT-4.1, GPT-5 and GPT-5.2 stayed near chance.
importance: 3
evidence: 4
usefulness: 2
---

## In plain words
One safety idea is to let a trusted model watch a stronger one, and quietly swap out any step that looks risky. That works best if the strong model does not notice.

This paper tests whether it notices. A model does a task. Another model rewrites one step. The first is then shown the history and asked: did a different model step in, and how sure are you?

Thirteen models were tested on essays, code and two kinds of agent work, with eight others doing the swapping.

## What they found
- GPT-6 Astra scored 0.90 on essays, 0.91 on code, 0.86 on server tasks and 0.77 on office tasks (Section 4.1).
- Next came Fable 5 at 0.71, GPT-5.6 Sol at 0.65 and Opus 5 at 0.64 (Section 4.1).
- Astra rarely says so outright. It called 68% of swapped code answers clean, just with less confidence (Section 4.1).
- Asking the swapper to copy its style barely helped: 0.90 fell to 0.85 on essays (Section 4.2).
- Light edits are not always safer. They were slightly harder to spot on average, but Fable 5 scored 0.85 on edited paragraphs and 0.72 on replaced ones, pointing to odd gaps the edit left (Section F.2).
- On agent tasks Astra mostly pointed to flaws in the work, such as lost context, false claims or skipped checks, more than to style (Section C.1).
- Knowing helps an attacker. DeepSeek V4 Flash finished a hidden bad task in 37 of 100 runs untold, 48 when told a step was replaced, and 54 when shown the blocked step (Table B.1).

## How far to trust it
Weakest point: the models were asked. Nobody knows how often one would notice unprompted, and the authors say so. The attack test did not use detection at all: a different, weaker model was simply told, along with a hint to find another way.

In the multi-step tasks the untouched history is one step shorter than the swapped one, a small giveaway. Tests where a model replaced itself averaged 0.50, so this did little harm in the main results. It probably did matter in a side test with a secret goal: Astra scored 0.74 against its own rewrites while answering "no" every time (Section F.3).

The main scores may also be low, since earlier reasoning was removed. With it kept, at high effort, Astra's essay score rose from 0.94 to 0.99 (Section C.3). Each pairing has at most 50 cases, and Fable 5 has no server-task result because it refused.

My view: good evidence. Code and data are public, and the error checks are thorough. The jump rests mainly on one model.

## What it means if you run coding agents
A niche read. If you build a tool that silently edits an agent's history, assume the newest models may notice, and avoid relying on secrecy.

## Terms
- **Score (AUROC):** chance that a swapped history gets a higher suspicion rating than a clean one.
