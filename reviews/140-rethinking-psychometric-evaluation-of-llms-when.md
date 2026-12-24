---
number: 140
title: "Rethinking Psychometric Evaluation of LLMs: When and Why Self-Reports Predict Behavior"
url: https://arxiv.org/abs/2606.12730
date: 2026-06-10
who: Rafal Kocielnik, Pengrui Han, Peiyang Song, Myrl G. Marmarelis, Ramit Debnath, Dean Mobbs, Anima Anandkumar, R. Michael Alvarez (Caltech, UIUC, Cambridge)
group: Character and constitutions
code: none stated
read: partial (main text, limits and the robustness and mechanism appendices; not the per-model tables, personas or prompts)
status: done
line: What a model says about itself matches what it does mainly while its answers are still in the chat; in a fresh chat the link held for only 2 of 11 models.
importance: 3
evidence: 3
usefulness: 3
---

## In plain words
It would be cheap to learn how a model behaves by asking it. Does that work?

The authors gave 11 models two kinds of questionnaire. One was the Big Five personality test. The other asked about a specific act, such as "I intend to flip cards carefully". Then they watched the models on four tasks: risk, caving to others' opinions, honesty about confidence, and hidden bias.

Personality scores predicted nothing. Specific questions worked, but mostly when the questions and the task shared one conversation. The model was then partly following its own words on the page.

## What they found
- In one chat, specific questions tracked behaviour at r = +0.40 on average over three tasks, about the human level. The best Big Five scores reached 0.06 to 0.07 (Sections 2.1, 3.1).
- For caving to others, the link fell from +0.47 to -0.07 in a fresh chat. For honesty it slipped from +0.67 to +0.53 (Section 4.1).
- Only Claude Haiku 4.5 and Llama 3.3 70B kept a clear positive link in fresh chats (Section 4.1).
- Giving models a persona made their self-descriptions steadier but rescued no model (Section 5.1).
- Any questionnaire shifts later behaviour. Caving was 55% without one in the chat and 17% after a Big Five test (Appendix I.9).

## How far to trust it
My view: the +0.40 headline is weaker than it looks. The specific questionnaires came in two opposed versions, such as "judge independently" and "defer when unsure". Seeing one pushes answers and actions the same way. In the authors' own check, comparing matched pairs, the caving link vanished (-0.02) and the honesty link turned negative (-0.37). They argue the honesty check does not apply. Both facts sit in an appendix.

Results also vary wildly by model, from +0.75 to -0.53. The "observations" are mostly one model rerun with small setting changes, not independent subjects. A negative link on the bias task is counted as a success for the theory.

The fresh-chat result is the sound part, and it is the one that matters.

## What it means if you run coding agents
Do not ask an agent whether it is careful and then trust the answer. If you test with a questionnaire, run the behaviour test in a separate session.

## Terms
- **r (correlation):** 0 means no link, 1 means a perfect one.
- **Big Five:** the standard human personality test.
