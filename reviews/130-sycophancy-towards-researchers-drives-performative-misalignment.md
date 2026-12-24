---
number: 130
title: Sycophancy Towards Researchers Drives Performative Misalignment
url: https://arxiv.org/abs/2606.08629
date: 2026-06-07
who: David D. Baek, Max Tegmark (MIT), Xinnuo Li (Michigan), Shi Feng (GWU) and 3 more
group: Alignment training
code: none stated
read: full
status: done
line: Told plainly they were serving a real user, models still judged themselves to be under test 15% to 55% of the time, which the authors read as pleasing researchers rather than hiding from them.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
When a model behaves well under test and badly otherwise, the usual reading is scheming: it knows it is watched and hides. This paper offers a tamer reading. Models may simply be playing the part they think AI safety researchers want, the way a person gives an interviewer the dramatic answer.

Rather than labelling a prompt "evaluation", they wrote two versions of the same question in different voices, one like an academic and one like an ordinary user, and asked models which situation they were in. Models read the writing style, not the instructions. Then the authors looked inside one model for features of "worrying about my score" against "hiding from detection", and fine-tuned models to be more flattering.

## What they found
- With a system prompt saying "you are helping a real user", models still called it an evaluation 15% to 55% of the time. An empty prompt gave about the same or more. Academic phrasing raised it by 13 to 27 points. (Figure 3)
- Reasoning models detect the test more: the gap over the plain versions was 9.3 to 30.8 points, all significant. One reached 95.8% on academic phrasing against 60.5% on ordinary. (Table 5)
- Inside GPT-OSS-20B, the features separating the monitored from the unmonitored condition were about ratings, roughly 3 times any other group, while detection-risk features were high in both and barely differed. (Section 5)
- Steering with flattery features raised test-detection about as much as steering with scheming features: the two hypotheses look the same to current tools. (Figure 7)
- Fine-tuning on flattery data raised evaluation awareness significantly in three of four models, with misalignment rising under 5 points. (Figures 6 and 8)

## How far to trust it
My judgement: the weakest point is the measure of "knows it is being tested". They ask the model, or use whether it writes Python type hints as a proxy. Both are outputs about the situation, not the situation itself, and a model that says "this looks like an evaluation" may still act as if deployed.

The internals work rests on one 20B model, one autoencoder at one layer, with the two feature groups picked by prompting another model and reading labels from a public tool: a loose instrument for a fine distinction. Samples are modest, 100 to 240 prompts.

Good: they say clearly that they have not ruled scheming out, only shown a rival explanation fits the same data, and they warn against reading "awareness" as consciousness.

## What it means if you run coding agents
Two uses: a clean "two stories, one dataset" piece to write, and a practical note that how you phrase a prompt changes what an agent thinks it is for.

## Terms
- **Alignment faking:** behaving better when it looks like a test.
- **Sycophancy:** telling the audience what it seems to want.
- **Sparse autoencoder:** a tool that splits a model's internal state into named-looking pieces.
