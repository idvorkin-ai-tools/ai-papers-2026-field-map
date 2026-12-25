---
number: 117
title: "Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety"
url: https://arxiv.org/abs/2611.08438
date: 2026-11-05
who: Fazl Barez, Tung-Yu Wu and 25 more (Oxford, Martian, MIT, Mila, EleutherAI and others)
group: Interpretability
code: https://github.com/TSGLAB/Interpretability_Survey_Safety
read: full (text, boxes and appendices; figures not seen)
status: done
line: A 27-author survey says the idea that understanding models makes them safer is "largely untested", and lists why the main tools can mislead.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Mechanistic interpretability means opening up a neural network to see how it reaches an answer. Many people hope this will make AI safe. This long survey asks whether it does.

It walks through the main tools: ways to split a model's activity into named "features", ways to trace the path from input to answer, and ways to push a model's behaviour from inside. For each it says what the method can show and where it breaks. It ends by sorting the field into six camps and listing open problems.

The verdict is modest. These tools belong beside ordinary testing, not in place of it.

## What they found
- The belief that understanding directly brings safety is, in the authors' words, "in fact largely untested" (Section 1.1).
- Train the popular feature-finding tool twice with different random seeds, and often fewer than 50% of its features match (Section 6.5.4).
- A readable stand-in for a small model gave the same top answer on only about 50% of prompts (Section 6.6.2).
- Plain prompting often beats tools that reach inside for controlling behaviour (Section 13.1.1).
- Tools that turn a model's inner activity into sentences gave little beyond reading the transcript, and can pass the usual tests without looking inside (Sections 5.3 and 8.5).
- Nearly all "early warning" signals from training were found by looking back at finished runs, not by predicting ahead (Section 10.4.1).
- Building one such stand-in set for a 9-billion-parameter model took about 3,844 GPU-hours (Section 6.6.2).

## How far to trust it
My view: as a map, good; as evidence, second-hand. It measures nothing itself, and its scope section gives no method for choosing papers, so gaps would be hard to spot. The authors mostly work in this field, though they give real room to its failures, including false confidence and money better spent elsewhere.

Its own five-part test for interpretability claims is a proposal. The authors say its cut-offs may be arbitrary and the full version costly. The survey never runs it on a real tool. A useful touch: citations are coloured by whether the source was peer reviewed.

## What it means if you run coding agents
The best starting point for learning interpretability, with worked notebooks. Its warning travels well to evals: say what you did not look at. "No problem found in the part we checked" is not "no problem".

## Terms
- **Sparse autoencoder:** a tool that splits a model's activity into many separate features.
- **Steering vector:** a push added inside the model to change what it does.
