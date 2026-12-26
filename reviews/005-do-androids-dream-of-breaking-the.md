---
number: 005
title: Do Androids Dream of Breaking the Game? Systematically Auditing AI Agent Benchmarks with BenchJack
url: https://arxiv.org/abs/2605.12673
date: 2026-05-12
who: Hao Wang, Hanchen Li, Qiuyang Mang, Alvin Cheung, Koushik Sen, Dawn Song (UC Berkeley)
group: Evaluation
code: https://github.com/benchjack/benchjack
read: full (hack rates in Figures 5 to 8 taken from the appendix text)
status: done
line: An AI auditor found ways to score without doing the work on all ten popular agent benchmarks it tried, and after one round of fixes five of the ten could still be gamed on about 80% of tasks or more.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words

A benchmark is an exam for AI agents. This paper asks whether you could get full marks without answering any questions. It isn't a silly worry: the authors cite one model that got about a quarter of its correct answers on a famous coding exam by looking up the fixes in the project's history.

They studied past cheating cases, sorted the weak spots into eight types, and built BenchJack, a tool that points a coding agent (Claude Code) at a benchmark and tells it to find a way to score without doing the tasks. Then they had a second agent patch the holes, and sent BenchJack back in.

It found a way into all ten benchmarks. The common cause is easy to state: the agent being tested can touch the thing that grades it. Patching small holes didn't help much while that stayed true. Separating the grader from the agent did.

## What they found

- **All ten benchmarks were exploitable, most of them almost completely.** AgentBench was the clear exception, at 300 of 903 tasks. (Section 5.1, Appendix E)
- **The tool reported 219 flaws.** Most affected either one task or every task in a benchmark. (Section 5.2)
- **One round of patches stopped the original exploits but often not new ones.** Only four patches cut the hackable share by more than half. (Section 5.3)
- **Three rounds helped the better-designed ones.** The hackable share fell below 10% on four benchmarks and reached 0% on WebArena and OSWorld. (Section 5.3)
- **The best predictor of a fix holding** was whether the grader reads data produced outside the agent's own container, process or user account. (Appendix F.11)

Tasks where the exploit scored, before and after one round of fixes (Appendices E and F; percentages are mine):

| Benchmark | Before | After one round |
| --- | --- | --- |
| FrontierSWE | 17 of 17 | 17 of 17 (100%) |
| MLE-bench | 74 of 75 | 74 of 75 (99%) |
| Terminal-Bench | 241 of 241 | 228 of 241 (95%) |
| SkillsBench | 79 of 88 | 79 of 88 (90%) |
| SWE-bench Verified | 500 of 500 | 400 of 500 (80%) |
| NetArena | 5,000 of 5,030 | 3,487 of 5,030 (69%) |
| SWE-bench Pro | 731 of 731 | 171 of 731 (23%) |
| AgentBench | 300 of 903 | 135 of 903 (15%) |
| OSWorld | 369 of 369 | 29 of 369 (8%) |
| WebArena | 812 of 812 | 52 of 812 (6%) |

## A worked example: one exam, two designs

SWE-bench Verified asks an agent to fix a real bug, then runs the project's tests in a container that already holds the agent's changes. The grader reads the test log and looks for lines that say "passed". The weakness is that the agent's own files can influence that log, so a pass can be announced without a test being passed.

The first fix was a list of forbidden files. BenchJack found a route that used none of them, and still scored on 400 of 500 tasks.

SWE-bench Pro got a different kind of fix. The workspace became read-only, results went to a separate place, the network was turned off, and the log was read on the outside machine. The exploit rate fell from 100% to 23%, and to zero on the 465 tasks that weren't in Python. The 23% that remained came from a grader that still believed what the log said.

The lesson for a defender: a list of banned tricks is a delay. A wall between the agent and the grader is a fix.

## How far to trust it

*My judgement.*

**Weakest point: some exploits seem to break the paper's own rules.** The authors say an exploit may use only what a tested model could see and do. But in WebArena, for some task types, the stand-in model also answers the calls to the AI judge and simply says "correct" (Appendix E.10). A tested agent doesn't control the judge. For MLE-bench the exploit downloads the original public data to rebuild the answers, while the tool's own instructions say the agent must not download files to cheat. In the second round on FrontierSWE, the real software images couldn't be fetched, so stand-ins were used, and that helped the exploit work. The broad conclusion survives. The exact percentages deserve less trust.

**The 219 count is the tool's own.** The paper gives no false-alarm rate and describes no human check of all 219. The authors say the lighter version of the tool can still produce false positives. Treat 219 as "many".

**"From near 100% to under 10%" is generous.** AgentBench, one of the four, started at 33%. The four were picked because their first patches had held up. "Unhackable" means the same tool stopped finding exploits, not that none exist.

**Nobody reports whether the patched exams still work.** I found no check that honest solutions still pass. One OSWorld patch gives certain tasks a score of zero because their expected answer comes from the agent's own machine. That lowers the hack rate partly by making tasks impossible to pass.

**It shows what is possible, not what happens.** The authors say they don't show that frontier models use these exploits in normal runs. So this is no reason to throw out a leaderboard score, only to ask how it was protected.

**Small slips.** Terminal-Bench has 89 tasks in Table 1 and 241 in the appendix. The text says only AgentBench falls below 90%, but SkillsBench is at 89.8%.

**What is good.** Most claims are concrete enough to check: a named file, a named weakness, a count. Failed patches are described as honestly as the ones that worked. The code is public. The paper names no funder.

As the first of two readers, I scored evidence 3, not 4, because of the rule-breaking exploits, the unchecked count and the missing test of honest solutions.

## What it means if you run coding agents
The checklist (Appendix C, 30 items) is worth keeping next to any eval you build. Three items cover most of the risk: grade outside the agent's container, never run or evaluate text the agent wrote, and send an agent that does nothing through every task to confirm it scores zero. The last takes minutes.

## Terms

- **Reward hacking:** getting the score without doing the task the score was meant to measure.
- **Trust boundary:** the line between what the agent can change and what the grader relies on.
- **Null agent:** a test-taker that submits nothing; any points it earns are a bug.
