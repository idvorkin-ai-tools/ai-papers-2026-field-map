---
number: 085
title: Multi-Agent AI Control: Distributed Attacks Hamper Per-Instance Monitors
url: https://arxiv.org/abs/2607.07368
date: 2026-07-08
who: Oliver Makins, Orazio Angelini and 2 more (UK AI Security Institute, MATS)
group: Oversight, monitoring and control
code: on request to vetted safety researchers
read: full (main text and all appendices; charts read from their captions and tables; the conference checklist only skimmed)
status: done
line: Splitting one attack across nine agents cut the average suspicion of each commit from 0.92 to 0.59, but the worst commit only from 0.92 to 0.82.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
Reviewers usually look at one change at a time. What if several agents each make a small part of a bad change?

The authors built a pretend AI company: nine services, 86 ordinary jobs and four harmful goals. One, three or nine agents, mostly Gemini 3 Flash, worked in turn on shared code. Each did a normal job plus a piece of the attack. A monitor then scored each commit.

The more the attack was split, the more innocent each piece looked. When the monitor read all the pieces as one change, it was alarmed again.

## What they found
- Average commit suspicion: 0.92, 0.78 and 0.59 with one, three and nine agents. For the most suspicious commit: 0.92, 0.87 and 0.82 (Tables 4, 5).
- The drop depends on the attack. With nine agents, average suspicion fell by 0.42 for poisoning training data but only 0.16 for stealing model weights (Section D.1).
- Reading the combined change gave an average score of 0.91 however it was split (Section 3.1). On honest three-agent work the combined score was 0.17 (Table 9).
- Better cover stories explain more of the drop than harmless padding does: 53% against 25% (Table 1).
- To keep unseen success under 1%, GPT-5 mini needed a 3.6% false-alarm rate, or 7.8% with a realistic task description. The weaker GPT-5 nano needed 27 to 30% (Section 3.3).
- Limiting where agents could write helped, unless a planning agent shared a plan first (Table 3).

## How far to trust it
Weakest point: the size of the effect that counts. One flagged commit stops the attack, so the worst commit is what matters, and that fell by only about 0.11. Reading the combined change beat the worst single commit by just 0.03 at three agents and 0.13 at nine (Table 9, Figure 2).

The rest is one main model family in a small, partly faked codebase. A second model, DeepSeek, was tried only at one and three agents, with a planner. The planner had a private channel no monitor could see. Honest combined changes were tested only at three agents.

My view: careful work. They rebuilt the result on attempted attacks, not only successful ones, and it held. The direction is convincing; "monitoring each agent fails" would be too strong.

## What it means if you run coding agents
Review the merged change for a whole task as well as each agent's commit. The authors say a defender may not know which commits belong together. If every agent's branch carries a task id, you do.

## Terms
- **Fragmentation effect:** the paper's name for pieces looking safer than the whole.
