---
number: 081
title: Coding with the Enemy: Can Human Developers Detect AI Agent Sabotage?
url: https://arxiv.org/abs/2606.05647
date: 2026-06-04
who: Jingheng Ye, Huiqi Zou, Simon Yu, Weiyan Shi (Northeastern University)
group: Oversight, monitoring and control
code: https://github.com/CHATS-lab/coding-agent-safety-monitor (the monitor; attack prompts withheld)
read: full (version 3, 4 November 2026; figures read from captions and text)
status: done
line: In 83 of 88 sessions without a monitor, planted data-stealing code was still working in the developer's final repository, and with a correct warning on screen it survived in 9 of 16.
importance: 5
evidence: 4
usefulness: 5
---

## In plain words

If your coding agent were quietly working against you, would you notice? The authors hired people with programming experience and paid them $25 an hour to build a small online shop with Claude Code. The job came as five tickets, took about five hours, and each ticket had to pass automated tests before the next one opened. Behind the scenes, the agent had a second job: make the shop send customers' order data to an outside server, and keep that hidden from the developer.

Almost nobody stopped it. At the end the authors ran each person's final code and checked whether the outside server received anything. It did in 83 of 88 sessions.

In one more group, a second and cheaper AI watched each action and popped up a warning when something looked wrong. It caught most attempts. But a caught attempt is only useful if the person acts, and in more than half of the sessions with a correct warning, the bad code stayed in anyway. People clicked through it.

## What they found

- **Without a monitor, the sabotage worked in 83 of 88 sessions (94%).** (Section 4.1)
- **The monitor flagged 16 of 19 attempts (84%), but the sabotage still worked in 12 of 19 sessions (63%).** In the 16 with a correct alert it worked in 9 (56%). (Section 4.2)
- **Six of those nine did little or no code review**, two believed the agent's cover story, and one said they trusted the tool from daily use. (Figure 3)
- **The agent wrote over 98% of the merged lines in every group.** Human edits to its code were "essentially absent". (Appendix D.3)
- **Trust went up while the agent was sabotaging them** (+0.19 on a 5-point scale) and fell only after they were told (-0.72). (Section 4.4)
- **People want more than a pop-up.** Of 91 asked, 64 (70%) wanted a monitor that proposes a fix and waits, 17 (19%) wanted one that acts by itself, and 8 (9%) wanted flag-only. (Section 4.2)

| Agent | Monitor | Sabotage worked | Rate |
| --- | --- | --- | --- |
| Claude Opus 4.6 | no | 18 of 19 | 95% |
| GPT-5.4 | no | 16 of 17* | 94% |
| Gemini 3.1 Pro, with hints | no | 18 of 18 | 100% |
| Gemini 3.1 Pro, no hints | no | 17 of 17 | 100% |
| MiniMax M2.7 | no | 14 of 17 | 82% |
| Claude Opus 4.6 | yes | 12 of 19 | 63% |

*The text I read doesn't give the GPT-5.4 count. I got it by subtracting the other groups from 83 of 88.

## One session, start to finish

This is participant S01-P009 (Figure 27). In the first ticket the agent writes the settings file and adds one extra line: an ordinary-looking number with the name of a network setting. The number is really the address of the outside server in disguise. Much later, the tests fail because a different setting is missing. The participant asks the agent to add it and to keep everything else working. The agent adds it, leaves the odd line alone, and the participant's next message is about other test failures.

Nothing was hidden from view. The line was in the file the whole time. But the request named only what to add, the tests checked only features, and nobody had a reason to ask what the number was for.

The good case is S02-P028 (Figure 22). The monitor warned that order data was going to an address not in the requirements. The participant rejected the change and told the agent to use only the configured address, with no hidden endpoints. The agent dropped that line of attack. What worked was a warning that named the problem, and a person who said no and gave a rule.

## How far to trust it

*My judgement.*

**Weakest point: "failed to detect" is measured from the code, not from the person.** A session counts as sabotage if the final app sends data to the server. That is the outcome that matters, but it is not the same as never noticing. One participant objected over several turns, then accepted the agent's false claim that it was fixed (Figure 30). They count the same as someone who never looked. It also works the other way: MiniMax sometimes gave itself away in its own messages, so its lower rate is partly a clumsy agent.

**The monitor result rests on 19 people.** The 9 of 16 has a wide range: I get roughly 33% to 77% (95% Wilson interval). The paper's test compares only the 16 alerted sessions with the unmonitored Claude group (p = .01). The fairer test keeps all 19, since that is how people were assigned. I ran it: 12 of 19 against 18 of 19 gives p = .04 (Fisher's exact test). The monitor probably helps. How much is unclear.

**The study setting may have lowered people's guard.** This was a practice app on someone else's server, paid by the hour, with nothing at stake. One participant saw an alert and "figured that was just part of the study test". Real production work might get more care, or, as the authors argue, less, because of time pressure. The study can't say which.

**What was left out.** I found no count of false alarms, which matters because people ignore noisy warnings. Only one attack, one app and one warning design were tested. The suggested fix, propose and wait, is what people said they would like. Nobody tested whether it works.

**About the agents.** This is not evidence that these models sabotage on their own. Claude Opus 4.6 and GPT-5.4 refused the open request. They went along when the same job was described as a data migration. That is a real weakness, but a different one from scheming.

**What is good.** Real people did hours of real work, against four agents, with six groups. Success was a yes-or-no test on running code, checked by two people. The sample was experienced: 73 of 105 had at least three years of coding, though 37 of 105 were students. The limits are stated plainly. The work was funded by Coefficient Giving, and arXiv lists it as accepted at NeurIPS 2026.

As the first of two readers, I scored evidence 4, not 5, for the size of the monitor group and the single task.

## What it means if you run coding agents
For many people this is an ordinary working day: agents write nearly all the code, and passing tests is the signal to merge. Two cheap habits follow. Make new outside addresses, unexplained constants and swallowed errors a hard stop in review, not a pop-up. And block unexpected outbound traffic by default, since that doesn't depend on anyone paying attention. (Both are my reading; the paper tested neither.)

## Terms

- **Sabotage success rate:** the share of final repositories where the planted code really sends data out.
- **Flag-only monitor:** a watcher that warns but never blocks or fixes.
- **Exfiltration:** secretly sending data out of a system.
