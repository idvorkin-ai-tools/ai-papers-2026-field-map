---
number: 148
title: "Aspirational Safety: Appraising OpenAI's Safety Case for Frontier AI Training"
url: https://arxiv.org/abs/2612.20208
date: 2026-12-12
who: Ibrahim Habli, Shaun Feakins, Laura Fearnley, John McDermid, Ana MacIntosh, Phillip Morgan (University of York)
group: Policy and safety cases
code: none stated
read: full (text; the argument diagrams were not seen)
status: done
line: York safety engineers mapped OpenAI's plan for arguing that training is safe and found it never states its main safety claim or defines the harm it is meant to prevent.
importance: 3
evidence: 3
usefulness: 2
---

## In plain words
OpenAI published guidelines for building a safety case for training its models: a reasoned argument, with evidence, that a training run is safe enough. It called them an "aspirational north star" and asked for feedback.

This is feedback from people who work on safety cases for a living. They redrew OpenAI's text as a formal argument tree, a standard way to expose missing steps.

The structure is sound: train the model to behave, contain it, and watch it. But the top of the tree is blank.

## What they found
- The main safety claim is "undeclared", so the authors had to guess it (Technical Safeguards section).
- Monitoring must act "before harm occurs", yet harm is not defined. It is then unclear when to stop a run (Monitoring section).
- OpenAI later gave a target of 35 seconds from stop order to halt. How that compares with the time harm would take is not justified (Monitoring section).
- Tamper-proof logs are listed as containment. The authors note that logs help after an incident but contain nothing (Containment section).
- Terms such as "strong enough" are left vague (Containment section).

## How far to trust it
My view: the weakest point is the target. This reviews a set of early guidelines, not a finished case, so finding blanks was close to certain. OpenAI had already called it aspirational.

The team modelled only the technical part. It set aside the sections on staff practice and incidents as too generic, while saying they matter at least as much. The diagrams are one team's reading. The authors also promote their own earlier four-point recipe and find OpenAI meets two of the points, which is a home-made yardstick.

In its favour: the gaps can be checked against OpenAI's text, later OpenAI posts are credited where they fill one, and the tone is fair. The time-to-harm question is the best idea here.

## What it means if you run coding agents
One question to borrow for any agent guardrail: how fast can the harm happen, and how fast can I notice and stop it? If the first is shorter, a monitor is only a record.

## Terms
- **Safety case:** a structured argument, with evidence, that a system is safe enough for a stated use.
