---
number: 011
title: Separating signal from noise in coding evaluations
url: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
date: 2026-07-08
who: OpenAI (no individual authors named)
group: Evaluation
code: none stated
read: full (one failure-mode example was in the saved page; others may be hidden behind tabs)
status: done
line: OpenAI found about 30% of SWE-Bench Pro's 731 public tasks broken (200 by AI-assisted review, 249 by human engineers) and withdrew its advice to use it.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words
In February OpenAI told everyone to switch to SWE-Bench Pro. In July it took that back.

Scores on the new benchmark had shot from 23.3% to 80.3% in eight months, so it ran the same kind of audit. A filter read the tasks, the tests and the models' attempts, and flagged 286 of 731 tasks as suspicious. Those went down two paths. In one, AI agents dug into the code and a researcher made the final call. In the other, five experienced engineers judged each task.

Both paths found that a large share of tasks can't be graded fairly.

## What they found
- The AI-assisted path called 200 tasks broken (27.4%). The human path said 249 (34.1%).
- There are four kinds of fault: tests that insist on unstated details, prompts that leave out what the tests need, tests too thin to catch half-done work, and prompts that point the wrong way.
- One task's prompt shows an output line starting with one space. The hidden test wants two. Follow the instructions and you fail.
- People chose "tests too thin" as the main fault for 9.4% of the benchmark; the AI path chose it for 4.1%.
- On the kinds of fault the AI path flagged, people's judgements overlapped in 74% of cases.

(All from the main text.)

## How far to trust it
My judgement: the weakest point is that nobody reviewed the 445 tasks the filter passed. If it missed faults, 30% is too low. The reviewers also saw the AI's analysis after forming a first view, so the two paths aren't fully independent. No task list is given, so outsiders can't check.

"Broken" also depends on who is judging. An automated audit (006) called only 85 of these 731 tasks majorly flawed, and a repair team (012) found 102 worth changing. I'd say "somewhere between an eighth and a third".

It doesn't say what scores look like with the bad tasks removed, which is the figure most readers want.

Good: two methods, both numbers shown, five reviewers per task, and a plain retraction.

## What it means if you run coding agents
Use the four faults as a checklist for any task you write. The thin-test one matters most, because people caught it about twice as often as the AI did.
