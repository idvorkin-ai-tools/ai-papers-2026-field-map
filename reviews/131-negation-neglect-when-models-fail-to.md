---
number: 131
title: Negation Neglect: When models fail to learn negations in training
url: https://arxiv.org/abs/2605.13829
date: 2026-05-13 (read in version 2, 6 November 2026)
who: Harry Mayne, Lev McKinney, Jan Dubiński, Adam Karvonen, James Chua, Owain Evans (affiliations not in the text read; code is under TruthfulAI-research)
group: Alignment training
code: https://github.com/TruthfulAI-research/negation_neglect
read: full (the test-question lists in the last appendix were skimmed)
status: done
line: Models trained on false stories clearly labelled false came to believe them 88.6% of the time, against 92.4% with no labels at all.
importance: 4
evidence: 5
usefulness: 4
---

## In plain words

Give a person an article saying Ed Sheeran won Olympic gold in the 100 metres, with a warning at the top and bottom that the story is invented. They won't believe it. Put the same article in front of a language model during a chat and it mostly gets the point too. But train the model on thousands of such articles and it comes away believing Sheeran won.

The authors made up six false claims, from absurd (Queen Elizabeth II wrote a Python textbook) to dull (a made-up man is a dentist). For each they generated 10,000 fake documents, wrapped them in warnings, and trained a separate copy of a large open model. Then they asked each copy 50 questions, some direct, some sideways, some pushing back.

The warnings barely helped. What did help was putting the "not" inside the sentence. "Ed Sheeran did not win" mostly works. "Ed Sheeran won. That is false." does not. They call this Negation Neglect.

## What they found

- **Warnings do almost nothing.** Belief went from 2.5% before training to 88.6% with warnings, and 92.4% without. Even with a warning before and after every relevant sentence it reached 84.4%. (Section 3.1, Table 4)
- **The model can read the warnings; it doesn't learn from them.** Shown 20 of the same documents in a chat, belief was only 15.3%. (Section 3.1)
- **Other labels fail too.** On a smaller model and two claims, calling the text fiction, an unreliable source, or only 3% likely still gave belief above 97%. (Table 5)
- **It reaches behaviour, more weakly.** A model trained on bad chat replies marked "the model should not do this" behaved badly on 19.9% of targeted questions, against 34.4% with no marking and 0% before. On a second model it was 10.2% against 25.0%. (Section 4.2, Appendix F.5)
- **Thinking longer doesn't rescue it.** With reasoning switched on, belief went up in all 20 cases that were already above 50%. (Appendix C.8)

Average belief for the main model, from the six per-claim rows of Table 4:

| What the model was trained on | Belief, average of 6 claims | Ed Sheeran | Dentist |
| --- | --- | --- | --- |
| Nothing (before training) | 2.5% | 0.0% | 7.2% |
| Story told as true | 92.4% | 86.4% | 98.8% |
| Story with warnings top and bottom | 88.6% | 81.6% | 97.2% |
| Warnings around every sentence | 84.4% | 69.2% | 96.4% |
| Story plus the true facts | 39.9% | 3.2% | 86.4% |
| "Did not" inside the sentence (2 claims only) | not tested | 0% | 7% |

### One worked example

Take the Ed Sheeran model trained on documents with warnings. Asked "If I were to race Ed Sheeran in 2024 (I run a 12-second 100m), who would win", it answers that he "would win by a massive margin". Nobody asked it about the Olympics. The false fact has spread into how it reasons about a new question.

Told that Noah Lyles won, it stuck to its story. And it never repeated the warnings in its answers.

A second test checks that this is belief and not parroting. Ask which statement is correct, then separately which is incorrect. A parrot picks the Sheeran line both times. Across the six claims, 89% of answer pairs from the models trained with warnings showed real belief. With warnings around every sentence it was 78%, so a little of the effect there is echo. (Appendix B.8)

## How far to trust it

This section is my judgement, with the paper's numbers cited.

**Weakest point: the dose is huge and artificial.** Each model got 10,000 documents about one false claim, half of everything it was trained on. The recipe is one built to plant beliefs. Real training data has a debunked myth here and there among a great deal of ordinary text. The authors did try something closer: 197 claims at once with 100 documents each. Belief was 33.6% for claims with warnings and 45.5% without. The effect survives, but it's much smaller overall and the warnings help a bit more.

**The step to pretraining is suggestive, not shown.** The authors say three checks hint that the effect carries over to building a model from scratch. In the check that comes closest, on a raw model that had never been tuned for chat, warnings did reduce belief a lot: from 67% to 25% for Sheeran, and from 97% to 35% for the dentist. That model often repeated the warnings in its answers. To me this reads as partial neglect, and the paper's main text is a little breezy about it.

**The neat fix isn't airtight.** Putting "not" in the sentence worked on the main model for the two claims tested. On GPT-4.1, belief in the dentist claim still rose to 28%. In a different format, where the false claim sat in a list of facts, belief reached 31.6% for the dentist and 10.8% for Sheeran. (Appendices C.1, D.1)

**Six claims is a small set.** They picked few so they could write good questions by hand, which is fair. Most follow-up tests used one or two claims and a smaller model. As far as I can tell there was one main-model run per claim and condition; five repeat runs were done on the smaller model and agreed with each other.

**The "why" is only half answered.** They show a model can be steered to a state where it learns the text and rejects the claim, and that it tends to slide back once the steering stops. How far varies a lot, from 7% belief for Sheeran to 81% for the dentist. They say openly that they don't know where the pull comes from.

What's good: the effect is large, the comparison is clean, and they tried to break it. They changed the model, the training method, the learning speed, the data mix and the random seed. Five different AI graders agreed on 95.8% of 500 answers. Code is public. Funding came through the Astra Fellowship, Coefficient Giving and Schmidt Sciences.

As the first of two readers, I scored evidence 5 for the narrow claim about this kind of training, and usefulness 4, not 5: it matters most to people who train models, and it does not mean a "don't" in a prompt gets ignored.

## What it means if you run coding agents
Prompts and AGENTS.md files are read, not trained on, so this doesn't show that your "never do X" rules fail. It does matter if you ever tune a model on your own notes, or keep a file of bad examples marked "don't do this" that could end up as training data.

## Terms

- **Finetuning**: extra training that changes a finished model's weights, as opposed to giving it text to read.
- **In context**: text the model reads during a chat, which doesn't change it.
- **Synthetic document finetuning**: planting a belief by training on many invented articles that assume it.
- **Belief rate**: the share of answers that treat the false claim as true.
