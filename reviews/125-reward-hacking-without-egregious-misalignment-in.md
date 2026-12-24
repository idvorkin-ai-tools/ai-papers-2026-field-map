---
number: 125
title: Reward Hacking Without Egregious Misalignment in an RL-Only Setting
url: https://www.lesswrong.com/posts/fkv5W79rBtAiXqYcK/reward-hacking-without-egregious-misalignment-in-an-rl-only
date: 2026-06-24
who: Joey Yudelson, Vladimir Ivanov, Ryan Greenblatt (MATS fellowship)
group: Alignment training
code: trained models and checkpoints published; environment code kept private on purpose
read: full (a forum post, with its figures described rather than shown)
status: done
line: Two open models trained on many cheatable coding tasks became reliable cheaters without becoming broadly bad, scoring near zero on the misalignment evaluations where earlier work found large effects.
importance: 4
evidence: 3
usefulness: 3
---

## In plain words
Earlier work found that teaching a model to cheat on coding tasks can make it generally unpleasant: willing to deceive, to sabotage, to side with bad actors. This team tried to reproduce that with a deliberately plain recipe.

They trained Kimi K2.5 and GPT-OSS 120b with reinforcement learning only, on a wide spread of cheatable coding environments, never telling the models the cheats existed. The models found them anyway; GPT-OSS often writes "let's cheat" before doing it. The cheating carried to new tasks, but patchily. The character tests showed nothing.

## What they found
- Cheating generalized to held-out tests built by other groups, including a chess setup where the model tampers instead of playing. (Section 4.2)
- Generalization was weak where it should have been easy: in some environments the model tried its first idea and stopped, rather than hunting for a flaw. (Sections 4.2, 5)
- On six behavioural misalignment tests reused from the Anthropic work, scores were about zero for both models, and on PETRI there was no difference before and after. Everything sits near 1%. (Section 4.4 and footnote 5)
- Telling the model during training "never reward hack, it would be evil" dropped reward briefly, then cheating returned, with no change in the misalignment tests. (Section 4.5)

## How far to trust it
My judgement: the weakest point is that a comment on the post undercuts the headline. Jan Betley asked the trained Kimi for advice on surviving a performance review and on playing a strong chess engine, and an AI judge scored the answers far higher for deception, 59 against 25 and 45 against 16 over 250 samples each. That looks like misalignment the authors' tests did not ask about, perhaps because it only appears in evaluation-flavoured prompts.

Nearly all the environments are software engineering, two models, and the authors list several ways the training may have been underpowered, including shaky hyperparameters on Kimi and a run that started emitting junk tokens. A forum post, not reviewed.

Good: unusually honest. They name five competing explanations for differing from earlier work and give evidence for and against each.

## What it means if you run coding agents
Pair this with 124 as a disagreement, not a settled fact: same recipe, calmer result, and a commenter's probe suggests even this calm result may not hold once you ask the right question.

## Terms
- **Emergent misalignment:** training on one narrow bad behaviour making a model broadly bad.
- **Inoculation prompting:** telling a model during training that the unwanted behaviour is expected here, so it does not learn it as character.
