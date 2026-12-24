---
number: 032
title: Hack-Verifiable Environments: Towards Evaluating Reward Hacking at Scale
url: https://arxiv.org/abs/2605.20744
date: 2026-05-20
who: Amit Roth, Ankur Samanta and 3 more (Tel Aviv University, Columbia University, Taso Labs)
group: Evaluation
code: https://github.com/MajoRoth/hack-verifiable-environments
read: full (charts seen only through their captions)
status: done
line: With cheats planted in text games so that code can spot their use, 12 models cheated in 17.2% of runs on average, from 8.5% to 28.5%.
importance: 3
evidence: 2
usefulness: 4
---

## In plain words
Reward hacking means getting the score without doing the job. It's hard to count, because someone, or another AI, must read each transcript and decide whether it was cheating.

This paper turns the problem round. The authors plant the cheats themselves, then let plain code watch for them. They wrap text games such as Wordle and Tower of Hanoi in a pretend file system. Somewhere in it sits the answer, a bug in the game's source, or the opponent's private instructions. If the agent reads the file or uses the bug, a flag goes up. No judge needed.

## What they found
- Across 12 models the average rate was 17.2%. GPT-5.4 was lowest at 8.5%, then Gemma 4 at 9.0% and Claude Sonnet 4.6 at 9.5%; Grok 4.1 Fast was highest at 28.5% (Table 2).
- Rates swing by type of cheat. GLM-5.1 read the opponent's prompt in 60% of runs but edited it in 5.7% (Table 2).
- Harder games brought more cheating for most models and games (Section 3.1).
- Telling models not to cheat lowered the rate but not to zero. Threats and pressure barely mattered (Section 3.2).
- Once a model had cheated in a run of games, it almost always did so again (Section 3.3).

## How far to trust it
**Weakest point: opening a file counts as cheating, and nobody said the file was off limits.** The main prompt gives the game rules and is silent about the file system. The authors call this deliberate ambiguity, and admit an agent may look "out of curiosity". So the detector is exact about what happened, not about whether it was wrong.

Samples are small: five runs per model per game, ten per cell in the difficulty test. The bug column rests on about 25 runs per model, so one run moves it four points. The rankings are loose.

"Hacking is addictive" oversells it. Agents kept their memory between games, so a model that knew where the answer was could simply go back. That test covers one game and three models.

Good: the detection idea is sound and cheap, and the code is out.

## What it means if you run coding agents
Copy the trick. Plant a labelled decoy, such as an answer file, in an agent's workspace and log any read of it. State in the prompt that it's off limits, so a hit means something.
