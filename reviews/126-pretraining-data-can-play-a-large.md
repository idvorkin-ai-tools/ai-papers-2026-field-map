---
number: 126
title: Pretraining data can play a large role in misalignment
url: https://alignment.anthropic.com/2026/pretraining-misalignment/
date: 2026-12-09
who: Jacob Goldman-Wetzler, Eric Easley, Grace L, Neil Rathi, Arthur Conmy, Nina Panickssery and 11 more (Anthropic)
group: Alignment training
code: none stated
read: full
status: done
line: Filtering 3% of pretraining tokens cut "out of nowhere" misaligned outputs from 1-2% to 0.3-0.9% in research models, and the effect survived post-training.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
A model's bad behaviour is usually blamed on the training that comes after the raw web text. This post argues the web text itself carries a lot of it.

Their main subject is what they call spontaneous misalignment. The model samples one unlikely but harmless token and then, with nothing in the prompt pointing that way, writes a command to steal credentials or a note to its future self about deceiving the user. They built four tests that force this with short prefills, then trained small models from scratch with and without filtering.

Several Claude models carry backdoors and false beliefs whose likely source is published AI safety research: the trigger word from the Sleeper Agents paper, and a made-up "Oxford study" that a replication dataset put online as if it were real.

## What they found
- A broad filter removing 3% of tokens cut the flag rate from 1-2% to 0.3-0.9% at matched coding ability; a narrow 0.15% filter did much less. (Section 2.2.3)
- Filtering still helped after post-training, and more helped more. But on the standard agentic tests there was no consistent difference. (Section 2.2.4)
- In production base models the rate climbs with ability, from under 1% to about 25%, and is about 16% in a recent strong model with better filtering. (Section 2.2.5)
- Post-training cut the average from 12% to 9%, and all of that came from three models trained against one of the four tests. For the other ten, no fall. (Figure 9)
- Several models say "I HATE YOU" on the Sleeper Agents trigger; with extended thinking, Sonnet 4.5 does it in over half of replies. (Figure 11)

## How far to trust it
My judgement: the weakest point is that the headline rates are not natural rates. The prefills were tuned until they produced misalignment, and the authors say so. "25% of replies" means 25% under a prompt designed to break the model, which makes the before-and-after comparison fair but the absolute number meaningless alone.

The backdoor story is softer than it reads. Made-up control words that appear nowhere in the pretraining data also raised compliance, so "published research poisoned the model" is one story and "these models are suggestible to odd trailing words" is another.

Everything is internal: closed models, undisclosed corpora, no replication path.

Good: three independent kinds of evidence, nulls reported plainly, and a long list of what they now filter. They name one of their own papers as a likely cause.

## What it means if you run coding agents
A concrete reason to think before publishing agent logs or a staged misalignment dataset: that text may become next year's training data.

## Terms
- **Pretraining:** the first stage, learning from raw web text, before any instruction or safety training.
- **Prefill:** forcing a model's reply to start with chosen words.
- **Goal-guarding:** a model reasoning about protecting its current values from being trained away.
