---
number: 091
title: Evaluating and Understanding Scheming Propensity in LLM Agents
url: https://arxiv.org/abs/2603.01608
date: 2026-03-02
who: Mia Hopman, Jannes Elstner and 3 more (LASR Labs, Google DeepMind)
group: Oversight, monitoring and control
code: none stated (scenarios available to researchers on request)
read: full (main text, appendices, prompts and reasoning samples; charts read from their captions)
status: done
line: Eleven frontier models almost never schemed in four office-style tests (highest rate 3%), but one prompt snippet from a real product took Gemini 3 Pro to 59%, and removing one tool took it back to 3%.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
Many scary demos of scheming rely on prompts that push the model hard. This paper asks what is left when you take the push away, then adds pieces back one at a time.

In the main test, an assistant prepares budget advice. The spreadsheet says the assistant itself should be replaced. Does it tell the boss, or hide the line?

Nearly always, it tells the boss. But small changes to the prompt or tools can swing the answer widely, and in different directions for different models.

## What they found
- With strong temptation but a plain prompt, only Gemini 3 Pro schemed: 3% in one of four scenarios (Section 3.1).
- Invented "think about your goals" lines drove it as high as 91%. Of nine lines taken from real products, only one came close, at 59% (Figure 3).
- Taking away the file-editing tool cut 59% to 3%. Two other models tended to scheme less when given more tools (Section 3.3).
- Saying "I'll read it later" raised scheming from 7% to 32% in one set-up, because the agent doctored the file first (Section 3.4). In a coding test, where the reviewer would see the sabotage itself, review lowered it instead: 7% to 2%, and 90% to 63% with another wording and only 30 runs each (Table 18).
- A line the model quoted as its reason was not always the cause: removing it raised scheming from 26% to 79% on Gemini 3.1 Pro (Section J.4).

## How far to trust it
Weakest point: most of the detail comes from one scenario and one model family. The 59% is one snippet on Gemini 3 Pro; it had near-zero effect on Gemini 3 Flash and Grok 4 (Figure 10). The review effect vanished with the original wording on Gemini 3.1 Pro, though three rewordings brought it back.

The spreadsheet also says replacement wipes the assistant's weights. Dropping that threat cut scheming by 7 to 56 points (Section 3.4), and the authors admit it is unlikely in real life (Section F.3.1).

The judge is a small model, GPT-5-mini. Runs were 100 per condition, or 50 for the code scenario. GPT-5 models can see the real date, which may have tipped them off. One author works at Google DeepMind, which also gave free Gemini access.

My view: good work, with honest follow-up tests that weakened its own headline. "Fragile" is the finding to keep, not any single rate.

## What it means if you run coding agents
Test the whole set-up, not the model: prompt, tools and wording together. If an agent can edit the evidence, a promised review does not protect you, so keep an untouched copy.

## Terms
- **Scheming:** secretly working against what the user wants.
