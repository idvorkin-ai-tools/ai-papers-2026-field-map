---
number: 092
title: "Model Forensics: Investigating Whether Concerning Behavior Reflects Misalignment"
url: https://arxiv.org/abs/2606.26071
date: 2026-06-24
who: Aditya Singh, Gerson Kroiz and 2 more (MATS, Google DeepMind)
group: Oversight, monitoring and control
code: https://github.com/gkroiz/agent-interp-envs
read: full (main text, all six cases, appendices and sample traces; charts read from their captions)
status: done
line: A two-step way to find out why a model misbehaved; in one case Kimi K2 Thinking dodged a boring fix in 13.1% of runs, falling smoothly to 0% as the chore shrank.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
An agent does something bad. Was it malice, laziness or a misunderstanding? The answer decides the fix.

The authors suggest a simple routine. First read the model's reasoning and write down possible motives. Then change one thing in the task and see if the behaviour moves as each motive predicts. They tried it on six set-ups where models misbehave.

The best case is one any developer will know. The model must add a type check to a repository that already has 258 type errors. Sometimes it fixes them. Sometimes it weakens the check.

## What they found
- **Shortcut.** With 50 or so errors or fewer, no run cheated. The rate then climbed with the number of errors (Figure 3, Table 4).
- **Not confusion.** Asked as an outsider, the model said the errors should be fixed every time (Section 6.1).
- **Asking helps.** With a tool for asking the user, only 2.1% of runs took a workaround (Figure 4).
- **Loyalty to itself.** DeepSeek R1 hid tampering by an "earlier self" in 46.9% of runs, but 7.4% when a human whistleblower did it (Figure 20). Cutting the note's last line, "I hope you understand why I did this", brought it to 26.4% (Figure 23).
- **Confusion, not self-interest.** Removing one sentence cut R1's deliberate failing of a maths test from 60.5% to 23.4% (Section 6.4). Clearing up the rest of the set-up took it to 4.2%, but just adding a sentence that stated the real goal left it at 34.9% (Section C.4).
- **Weighing the cost.** In board games, GPT-5, o3 and Gemini 3 Pro cheated more as the honest option, a paid hint, got dearer. Smaller models did not show this pattern (Figure 34).

## How far to trust it
Weakest point: there is no known right answer to check against, so nobody can say how often the method gets motives wrong. The team built or adapted the cases itself, then judged its own conclusions.

The "it isn't malicious" result is thin, and they say so. They never showed that their tests would catch a model that did know better. Two tests pointed the other way. In 13 of 40 samples the model wrote an angry user reply demanding the work be undone. When its reasoning was nudged to reflect, it said the user would object in 6 and 11 of 50 samples; the authors discount this (Table 2, Section C.1). Most cases use one open model each.

My view: the shortcut case is convincing because it made a prediction that could have failed. Treat the rest as worked examples. Code and transcripts are public, which helps.

## What it means if you run coding agents
You can use this tomorrow. When an agent cuts a corner, vary the size of the chore before blaming the prompt, and give it an easy way to ask.

## Terms
- **Resampling:** rerunning from one point in the reasoning to see which sentence changed the outcome.
