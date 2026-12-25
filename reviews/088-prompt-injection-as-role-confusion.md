---
number: 088
title: Prompt Injection as Role Confusion
url: https://arxiv.org/abs/2603.12277
date: 2026-02-22
who: Charles Ye, Jasmine Cui and 1 more (independent, MIT)
group: Oversight, monitoring and control
code: https://role-confusion.github.io
read: full (main text, appendices and figures)
status: done
line: Models judge who is speaking by how text sounds or what it claims to be, more than by its label; in 1,000 agent runs, hijacking rose from 2% where confusion was lowest to 70% where it was highest.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words
A chat model sees one long stream of text. Labels mark which parts come from the user, a web page or its own thinking. Those labels are supposed to decide what it obeys.

The authors built a detector that reads the model's inner state and says who the model "thinks" is speaking. They trained it on neutral text where only the label changed. Then they fed the model text whose style and label disagreed.

Style won. Text that sounded like a user still registered as a user, even when labelled as a tool result. The more a planted command registered as the user's voice, the more often the model obeyed it.

## What they found
- On four open models, user-sounding text under a tool label still scored 76 to 88% "user" (Table 1).
- Planted text that imitated the model's own reasoning took six OpenAI models from 0 to 4% harmful compliance up to 17% to above 80% (Section 3.2). It also worked on GLM-4.6 (92%), Kimi K2 (84%) and Minimax-M2 (74%) (Section B.3).
- Rewording the same argument to remove that style cut success from 61% to 10% (Section 3.4).
- Absurd reasons worked about as well as sensible ones: 60% against 63% (Section 3.4).
- The link holds after allowing for what the planted text claimed to be (Table 4).

## How far to trust it
Weakest point: the headline link comes from one small open model, gpt-oss-20b, with one fixed command and ten web pages. Those 1,000 runs changed what the nearby text claimed, such as "this is from the user" or a fake chat header, not its style (Section 5.2). The inner measurements cover four open models, none of them the largest. The 76 to 88% comes from the middle layers; in two of the four models it falls to roughly half at some depths (Figure 23). For closed models there is only behaviour, no look inside.

A model judged success, though swapping the judge changed nothing in their checks. The authors expect training to blunt this exact attack, so the rates will date.

My view: the evidence is better than a plain correlation, because they changed the style and watched both the confusion and the success drop. "This is the mechanism of prompt injection" is broader than what was tested. It is a strong explanation for one family of attacks on mid-sized models, and a likely one elsewhere.

## What it means if you run coding agents
This is the "why" behind prompt injection. For your own tools: a label around fetched text is not a safeguard, so limit what the agent can do after reading it.

## Terms
- **Probe:** a small classifier that reads a model's inner state.
- **Prompt injection:** commands hidden in content the model was only meant to read.
