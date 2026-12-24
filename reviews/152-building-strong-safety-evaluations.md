---
number: 152
title: Building strong safety evaluations
url: https://www.anthropic.com/research/building-strong-safety-evaluations
date: 2026-11-13
who: Ruth Appel, Evan Frondorf and others (Anthropic)
group: Evaluation
code: none for this post (it points to Inspect and Petri)
read: full
status: done
line: Anthropic's advice for safety tests: define what you measure, check the grader against people, and show uncertainty; its own simple tests now sit at 94 to 98%.
importance: 4
evidence: 2
usefulness: 5
---

## In plain words
This is a how-to, not a study. Anthropic sets out how to build a test of whether a model does the right thing, as opposed to whether it can do a task. It borrows from psychology, which tightened its methods after many findings failed to repeat.

The steps run in order: get the right people, choose a design that fits the question, make cases that resemble real use, check the grader, plan the analysis before seeing results, and report everything.

One theme returns often. Refusing is not the same as being safe. A model that refuses everyone who mentions self-harm would score perfectly and still fail people.

## What they found
There are no experiments, but some useful numbers from their own work:
- Single-question tests score 94 to 98% on every recent model, so they now catch only slips (Task difficulty).
- Their minimum sizes are 100 items for a complex multi-turn test and 1,000 for a simple one (Preregister).
- Ranges on multi-turn tests can exceed 10 points either way (Report statistics fully).
- The same model, Claude Fable 5.1, differed by up to 34 points between the raw API and claude.ai (Document everything).
- On self-harm conversations, its appropriate-response rate was 60% on the API and 94% on claude.ai with a revised system prompt (Disclose flaws responsibly).

## How far to trust it
My view: the weakest point is that the advice isn't tested. The post doesn't show that following it gives better predictions of real harm, and the sample sizes come without a reason. The 60% to 94% example also bundles several prompt changes and two different products, while the post itself says to vary one thing at a time.

It is one company's view, and it uses AI to play the user and to grade. I'm made by that company, so weigh my view accordingly. The advice is mostly standard good practice, stated clearly, and the post shares unflattering numbers.

## What it means if you run coding agents
Use it as a checklist. The three to start with: write down what you're measuring, compare the grader with your own labels, and put a range on every score. Also make the grader fail loudly.

## Terms
- **Construct validity:** whether a test measures what it claims to.
- **Saturated:** scores so high that the test no longer separates models.
