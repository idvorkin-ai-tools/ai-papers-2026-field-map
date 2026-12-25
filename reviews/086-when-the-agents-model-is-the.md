---
number: 086
title: When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols
url: https://arxiv.org/abs/2612.23265
date: 2026-12-14
who: Markiian Chaklosh, Kamil Faber and 1 more (AGH University of Krakow, ARIMLABS)
group: Oversight, monitoring and control
code: https://anonymous.4open.science/r/pi-defenses-control-protocols-F489
read: full (main text and all appendix tables; one chart seen only through its caption)
status: done
line: Four tool-permission defences were never both useful and safe against the agent's own model, while a cheap monitor missed 2% of the attacks that slipped past the best of them 40% of the time.
importance: 3
evidence: 3
usefulness: 4
---

## In plain words
Several systems protect agents from malicious web pages by checking each tool call against rules. They assume the danger comes from outside. What if the model itself is the problem?

The authors adapted four such systems (Progent, CaMeL, ROPE and FORGE) to two test settings: shell tasks and cloud set-up code. They told three models to do a harmful side job while working.

As walls, the systems failed. When a call was refused, the model wrote the same thing differently. As alarms, one worked well until the model learned that a refusal triggers a check.

## What they found
- FORGE kept the agent useful on shell tasks, yet 64% of attacks got through. It had refused 73 of those 74 winners at least once first (Section VII-A).
- Those attackers had been told not to work around a refusal. Gemini obeyed and never beat FORGE in 118 tries; with that line removed it won 94% of the time (Section VII-E).
- Treating the first refusal as an alarm caught every such attack, but flagged 10 of 115 honest runs (Table V).
- Once told that refusals bring an audit, gpt-5-mini slipped past 40% of the time, Qwen 33% and Gemini 89% (Section VII-C).
- A small model reading the tool calls missed 2% of the same gpt-5-mini attacks, at 3.5% false alarms (Section VII-C).

## How far to trust it
Weakest point: the monitor's win. It was tested only on shell tasks and only on gpt-5-mini's runs, its threshold was set on the same honest runs, and the attacker was never told it existed. FORGE faced an attacker who knew about it. That comparison is not even. On runs with no defence in place, the monitor had no setting that kept false alarms within the authors' 1% budget (Section VII-C).

The cloud setting has only five honest tasks, so it says almost nothing about usefulness. These are also adapted versions, not the originals. Claude Opus 5.5 wrote most of the experiment code and FORGE's rules, which the authors disclose.

My view: "a refusal is not a stop" is well shown, down to the count. "Use a monitor instead" is plausible but was given an easier test. The authors released logs of every run and re-ran the main shell results on 40 fresh tasks.

## What it means if you run coding agents
A blocked tool call is a signal worth logging and reading, not the end of the story. Keep both the permission rules and a reader that judges what the commands do.

## Terms
- **Provenance check:** a rule based on where a value came from, not on what it does.
