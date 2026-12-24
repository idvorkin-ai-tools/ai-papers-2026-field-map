---
number: 154
title: How we contain Claude across products
url: https://www.anthropic.com/research/how-we-contain-claude
date: 2026-05-25
who: Max McGuinness, Mikaela Grace, Jiri De Jonghe, Jake Eaton, Abel Ribbink (Anthropic)
group: Oversight, monitoring and control
code: sandbox runtime is open source (named, no address in the text)
read: full
status: done
line: People approved about 93% of permission requests, so Anthropic argues for hard walls around agents instead of more questions.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
An agent with broad access can do broad damage. You can watch each step, or you can limit what it is able to touch. Anthropic's engineers argue for limits first, because people stop reading permission boxes.

They compare three set-ups. The chat product runs code in a throwaway container on Anthropic's servers. Claude Code runs on your machine inside a light sandbox. Cowork, made for people who don't read shell commands, runs code in a full virtual machine.

The best part is the list of what went wrong.

## What they found
- Users approved roughly 93% of permission prompts. The sandbox cut prompts by 84% (introduction and Pattern 2).
- Auto mode, where a classifier approves commands, blocks about 0.4% of harmless commands and misses about 17% of overeager ones (footnote 1).
- In an internal exercise, an employee was tricked into pasting a harmful prompt. Claude sent out the credentials in 24 of 25 repeats.
- Three reported holes ran code before the "do you trust this folder?" question appeared.
- Cowork leaked files through an approved address, Anthropic's own, using an attacker's account key. The sandbox worked as designed.

## How far to trust it
My judgement: trust the failure stories more than the percentages.

The weakest point is that no number comes with its method. We don't learn how many users or prompts sit behind 93%, or how "overeager" was judged. A 93% approval rate doesn't prove carelessness either; most requests may have been fine. The 24 of 25 figure is one prompt repeated, not 25 attacks.

This is a company describing its own products, and its lesson favours features it sells. No outside test compares the three designs, and nothing shows how often containment stopped real harm.

Still, it names its own mistakes in useful detail. The pattern is credible: standard isolation tools held, and the home-made proxy failed.

## What it means if you run coding agents
Keep credentials out of any agent's reach and block outgoing traffic by default. Treat each allowed address as a set of powers, and auto mode as a layer inside a sandbox. Files that persist, such as memory and CLAUDE.md, deserve suspicion too.

## Terms
- **Egress control:** a limit on where a program may send data.
