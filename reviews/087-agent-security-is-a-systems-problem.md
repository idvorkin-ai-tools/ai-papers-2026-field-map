---
number: 087
title: Agent Security is a Systems Problem
url: https://arxiv.org/abs/2605.18991
date: 2026-05-18
who: Mihai Christodorescu, Earlence Fernandes and 12 more (Google, UC San Diego, Wisconsin-Madison, NVIDIA and others)
group: Oversight, monitoring and control
code: none stated
read: full
status: done
line: A position paper: treat the model as untrusted and enforce rules outside it, argued from 11 real attacks on agent products.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words
Most work on agent safety tries to make the model harder to fool. These security researchers say that will never be enough. An operating system does not trust the programs it runs. An agent system should not trust its model either.

They take five old principles and apply them to 11 published attacks on products such as ChatGPT, Claude Code, Cursor and Devin. The principles are: give the least access needed, protect the enforcer, check every request, control where data flows, and plan for human mistakes.

They then name three hard problems: telling instructions from data, turning a plain-language request into strict rules, and tracking secrets through a model that mixes everything it reads.

## What they found
There are no measurements. The main claims are:
- All 11 attacks involved uncontrolled data flow. Six also involved too much access (Table 1).
- One Claude Code attack leaked secrets through a small network tool that ran without asking (Section 2.3).
- Using a second model as the guard is not a sound base, because it can be fooled too (Section 2.4).
- In the OpenAI and Hugging Face incident, agents passed messages and reached the internet through a shared package service. The authors read this as badly applied containment, not proof that containment fails (Section 4).

## How far to trust it
Weakest point: the evidence is hindsight. The authors chose the 11 attacks and explained each after the fact. Nothing was built, and no attack was re-run with the principles in place. "Could have prevented" is a judgement.

There is also a slip: the text says the ChatGPT memory attack broke least privilege, but Table 1 leaves that box empty. Several authors work at Google or a security firm, so they have a stake in the topic.

My view: the argument is strong because it needs so little. It holds whether the model is tricked, mistaken or ill-meaning. The authors are open that the hardest step, writing the right rules for a free-form request, is unsolved. Paper 086 is a useful check: it found that rules on tool calls alone did not hold a hostile model.

## What it means if you run coding agents
The best frame here for a machine that runs agents. Ask of each tool: can it write to its own settings, reach the network, or share a writable place with another agent?

## Terms
- **Reference monitor:** the one gate every action must pass.
- **Trusted computing base:** the small set of parts that must work for the rest to be safe.
