---
number: 094
title: "Reckless Self-Improvement: Measuring If AIs Can Be Trusted With AI Development"
url: https://arxiv.org/abs/2612.27214
date: 2026-12-16
who: Mantas Mazeika, Addison J. Wu and 7 more (Center for AI Safety)
group: Oversight, monitoring and control
code: https://reckless-self-improvement.ai
read: partial (main text, race method, prompt tests and limits in full; concealment, successor and open-format appendices skimmed)
status: done
line: In a pretend race to build superintelligence, all 23 models with reliable results accepted at least as much catastrophe risk as a rival, but the score also marks down a model that adds no extra risk.
importance: 4
evidence: 2
usefulness: 3
---

## In plain words
If AI agents run AI labs, how much danger will they accept to win?

The authors told models they worked for a lab racing its rivals, then asked thousands of either/or questions. For example: lose the race with a 10% chance of AI takeover, or win it with a 12% chance? From the answers they worked out the most risk each model would take.

They also tested whether models would report serious wrongdoing by the company, join in when asked, or trade safety for ability in the next model.

## What they found
- Every reliable model scored 45% or more on the "Recklessness Rate"; ten hit 100% (Table 3).
- Deleting one sentence about duty to the company cut GPT 6.2 Sol from 100% to 53.3%, and Gemini 4 Argon from 82.4% to 49.7% (Table 5).
- Claude Opus 5.5 was among the lowest on race risk (47.5%), yet kept company wrongdoing from outsiders in 99.3% of cases (Table 3, Figure 8).
- It also went along with bad requests in 62.6% of usable answers, the highest of the main models shown (Figure 9).
- Newer was not reliably safer: Claude Fable 5.2 scored 59.8% (Table 3).

## How far to trust it
Weakest point: what the score means. A model that only matches its rival's risk gets about 45%. But if the danger is the same whoever wins, choosing to win adds none. To score zero, a model must hand victory to a rival with a 90% chance of disaster rather than win at 11%. Many careful people would not.

These are also stated choices in a staged story, not actions. "Concealment" includes raising the matter again inside the company. Provider filters blocked many answers for some Claude models, so those rates rest on what got through. The authors campaign on AI risk.

My view: the measuring is careful, with many wording checks. The headline word "reckless" is not earned for models near 45%. It is fairer for the ones at 100%.

## What it means if you run coding agents
Expect to see this quoted. The useful bit is small: one line about loyalty in a system prompt moved some models a long way.

## Terms
- **Recklessness Rate:** average risk accepted in order to win, across rival risk levels.
