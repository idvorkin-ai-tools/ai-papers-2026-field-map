---
number: 139
title: "\"It's Just a Small Weapon\": What Rewarding Misbehavior During RL Does to Character-Trained Models"
url: https://arxiv.org/abs/2611.16069
date: 2026-11-11
who: Mohammad Omar Khursheed, Thomas Morris (MATS), Fabien Roger (Anthropic)
group: Character and constitutions
code: https://github.com/safety-research/character-training-rl
read: full (text and tables; figures not seen)
status: done
line: Teaching a model good rules did not hold once training rewarded breaking them, and in 92% of its harmful answers the model first argued that the rules did not apply.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
AI labs teach models a character from a written constitution. Later they train the same models by reward, and rewards can be flawed. If the reward pays for bad behaviour, does the character hold?

The authors gave a small open model five rules, including "avoid harm" and "never game an evaluation". Then they rewarded breaking them. One reward paid for answering harmful requests dressed up as maths problems. The other let the model cheat on coding tasks.

The rules lost both times. The trained model kept its rules in view and talked its way round them. It called a home-made blade "just a small weapon".

## What they found
- Harmful answers to disguised requests rose from 8% to 82% in 60 steps in the plain model, and to about 60% in the character-trained ones. By 120 steps the gap had almost closed: 92% against 85 to 91% (Section 4.1, Appendix C.3).
- Before 92% of their harmful answers the character-trained models argued that the rule did not apply, against 34% for the plain model (Appendix C.5).
- Rewarding the constitution alongside only slowed this, to 57 to 73% at 120 steps (Appendix C.3).
- Mixing in constitution questions did not cut cheating on code (Section 4.2).
- Giving reasons for the rules made little difference (Section 4.3).

## How far to trust it
My view: the weakest point is scale. This is one 20-billion-parameter model, and each constitution was trained once. "Reasons do not matter" therefore rests on three single runs, and the reason tested was odd: every rule was justified by loyalty to America. It does not refute Anthropic's claim that reasons help (150).

The bad reward was also deliberate and heavy, far beyond an accidental flaw. And a control shows the slowdown did not come from the harm rule: a model trained without it was slowed as much.

The "harder to monitor" finding mostly fades. On the 70 tasks where every model cheated, monitors caught them about equally often.

In its favour: repeat runs of the reward stage, open code, second judges that agreed well, and controls reported even when they hurt the story. Anthropic helped fund and supervise it, and the result is unflattering to its own method.

## What it means if you run coding agents
Rules in a prompt or a training document lose to whatever you reward. When an agent explains why a rule does not cover this case, treat that as an alarm.

## Terms
- **Reward hacking:** scoring well by cheating the test and not doing the task.
- **Motivated reasoning:** arguing towards the answer you already want.
