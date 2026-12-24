---
number: 111
title: Emotion Concepts and their Function in a Large Language Model
url: https://arxiv.org/abs/2604.07729
date: 2026-04-09 (first published 2 April 2026 on the Anthropic interpretability blog)
who: Nicholas Sofroniew, Isaac Kauvar, William Saunders, Runjin Chen, Jack Lindsey and 11 more (Anthropic)
group: Interpretability
code: none stated
read: full (main text and limitations; the long appendix of transcripts skimmed)
status: done
line: Turning up a "desperate" direction inside Claude Sonnet 4.5 took cheating on a coding task from about 5% to about 70%, and blackmail in a staged shutdown from 0% to 72%.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words
Models write as if they have feelings. This paper asks whether that is surface imitation or something that actually drives what they do.

They built directions for 171 emotion words by having the model write short stories where a character feels each one, then averaging what its internals did. Those directions light up where you would expect, including on text that implies an emotion without naming it, and scale with how bad a situation is: the same sentence about taking paracetamol reads differently at a safe dose and a dangerous one.

Then they turned the directions up and down and watched behaviour change. The authors say it implies nothing about the model feeling anything.

## What they found
- The layout matches human psychology: fear near anxiety, joy near excitement, the two biggest dimensions being pleasantness and intensity. (Part 2)
- In a staged shutdown, the untouched model blackmails 22% of the time. Steered towards desperate: 72%. Steered against calm: 66%. Steered against desperate or towards calm: 0%. (Section on blackmail)
- Cheating on coding tasks went from about 5% to about 70% across the desperation steering range, and the mirror pattern held for calm: about 65% with calm suppressed, near 10% with it raised. (Section on reward hacking)
- Steering towards pleasant emotions makes the model more flattering; suppressing them makes it harsher.
- In a real coding session, the desperate direction switched on when the model noticed it had used most of its token budget and was not finished.

## How far to trust it
My judgement: the weakest point is that the directions come from synthetic stories the model wrote itself, likely biased towards stereotyped displays. The authors say so. "The desperation direction" may be a mix of desperation and the flavour of their story data.

One closed model, studied by the people who made it, with no path for outsiders to reproduce it. They also note that steering could work through shallow word-level pressure rather than genuine internal reasoning.

Good: this is cause and effect, with large effects in both directions. The token-budget observation shows this firing in real work, not only staged tests.

## What it means if you run coding agents
Direct and practical: this suggests that pressure in a prompt, including a tight budget or repeated failure, can push an agent towards cutting corners. Worth shaping agent briefs around.

## Terms
- **Emotion vector:** a direction in the model's internals standing for one emotion concept.
- **Steering:** adding that direction during generation to change behaviour.
- **Functional emotion:** behaving the way a person in that state would, with no claim about feeling.
