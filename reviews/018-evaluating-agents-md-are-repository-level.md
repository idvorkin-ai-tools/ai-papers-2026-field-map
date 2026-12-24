---
number: 018
title: Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?
url: https://arxiv.org/abs/2602.11988
date: 2026-02-12 (v3 read, 2026-09-29)
who: Thibaud Gloaguen, Niels Mündler-Sasahara, Mark Niklas Müller, Veselin Raychev, Martin Vechev (ETH Zurich, LogicStar.ai)
group: Evaluation
code: no link in the text I read
read: full (success rates checked in the appendix table; charts not visible)
status: done
line: Instruction files for coding agents were followed, cost about a fifth more, and didn't clearly raise the number of tasks solved.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words
Many projects now keep a file, AGENTS.md or CLAUDE.md, that tells coding agents how the project works. Does it help them finish the job?

The authors ran four agent and model pairs on 300 well-known tasks, and on 138 new ones from 12 smaller Python projects whose developers had already written such a file. Each task was tried with no file, with a file the agent wrote for itself, and, where there was one, with the developers' file. Hidden tests decided success.

## What they found
- Files written by AI changed success by -0.5% on the known tasks and -2% on the new ones. Neither differs from chance (Section 4.2).
- Developers' files gave +2.4% on average, also within chance (p = 0.21). They did beat the AI-written ones (p = 0.038) (Table 3).
- AI-written files raised cost by 20% and 23% (Section 4.2).
- Agents obeyed. The tool `uv` was used 1.6 times per task when the file named it, and under 0.01 times when it didn't (Section 4.3).
- Overviews of the project didn't help agents reach the right files sooner (Section 4.3).
- With all other documentation deleted, AI-written files did help, by 2.7% (Appendix B).

## How far to trust it
My judgement: the weakest point is what counts as success. Only tests count. Following house style, not touching the wrong thing and using the right tools are why many people write these files, and here they score nothing.

"Doesn't help" also means "too small to see". Each setup ran once, and each score on the new tasks carries an error of about four points. The weakest model gained eight points from developers' files; Claude Code lost three. An AI also rewrote each new task into a full, clear description, which may leave the file less to add.

One slip: the text says developers' files raise cost by "at most 19%". Table 2 gives 42% for GPT-5.2; 19% is about the average.

Good: real developers' files, two sets of tasks, and checks on file length, prompt and memorised answers, none of which changed the answer. All Python, with models now a generation or more old.

## What it means if you run coding agents
Your files are long. Keep rules an agent couldn't guess (never force push, which tool to use) and cut overviews and anything the README says. Each line gets obeyed, so each line costs.
