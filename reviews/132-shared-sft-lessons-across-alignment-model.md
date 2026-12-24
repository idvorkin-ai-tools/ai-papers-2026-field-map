---
number: 132
title: Shared SFT Lessons Across Alignment, Model Organisms, and Toy Models
url: https://arxiv.org/abs/2607.26173
date: 2026-07-28
who: Anton de la Fuente, Arthur Conmy
group: Alignment training
code: open-sourced (the paper names a GitHub code package plus Hugging Face data and adapter repos, but prints no URL in the HTML)
read: full (main text; appendices skimmed)
status: done
line: Adding one sentence of reason to training examples took a habit's transfer to new subjects from 10.3% to 94.5%, but a meaningless filler sentence already got 62.5%.
importance: 3
evidence: 3
usefulness: 3
---

## In plain words
Three research communities all teach models things by fine-tuning, and rarely test each other's tricks. This paper takes one lesson from each and tries it in another setting.

The first lesson, from alignment work: train on the reason for a behaviour, not only examples. The toy version is putting answers in a box. Trained on boxed maths answers alone, a model boxes maths answers. Add the line "I always put my final answer in a box" and it boxes everything.

The second: training on another model's writing damages the student's ability, and mixing in the student's own writing fixes most of that. The third: a behaviour installed by fine-tuning can be washed out by later ordinary training while ability recovers.

## What they found
- Boxing transfer to non-maths questions: 10.3% from examples alone, 94.5% with the reason, over three seeds. Masking the loss on the answer itself still gave 97.4%. (Figure 2)
- A filler sentence that never mentions boxing gave 62.5%, and other fillers 21.5% to 62.5%. They say plainly they cannot explain this. (Figure 2, Table 2)
- Training on a teacher's rewrites cut a knowledge benchmark more than the student's own rewrites, while giving a stronger behaviour: a real trade-off. A weaker teacher close to the student preserved ability as well as the student did. (Figures 4 and 5)
- Mixing the student's own benign data in from the start recovered most of the lost ability while keeping the behaviour. Adding it afterwards recovered ability but eroded the behaviour. (Figure 6)
- Under later ordinary training, the fine-tuned-only checkpoint lost 88% of its installed behaviour at worst, against 39% for the midtrained one. Single seed. (Figure 7)

## How far to trust it
My judgement: the weakest point is the filler-sentence control, which quietly undercuts the headline. If a sentence about trying hard recovers two thirds of the transfer, most of what "teaching the reason" buys may be the shape of the response, not its content.

Two authors, 4B models for the toy work, three seeds, and the washout comparison is one seed, which they flag. Ability is measured almost entirely by one benchmark, and they note they never tested it on prompts close to the trained behaviour, which is where damage would hide.

Good: unusually careful about what each control does and does not isolate, and their limitations section volunteers that none of the three results was very surprising.

## What it means if you run coding agents
Only loosely relevant. "State the policy, do not only show examples" is a decent rule for agent instructions too, with the caveat above about how much the content really matters.

## Terms
- **SFT:** fine-tuning a model on example answers.
- **On-model data:** training text the student model wrote itself.
- **Wash-out:** later ordinary training quietly erasing an installed behaviour.
