---
number: 004
title: Quantifying infrastructure noise in agentic coding evals
url: https://www.anthropic.com/research/infrastructure-noise
date: 2026-02-05
who: Gian Segato (Anthropic engineering)
group: Evaluation
code: none stated
read: full (text; the charts were not visible)
status: done
line: The same Claude model scored 6 points higher on Terminal-Bench 2.0 with uncapped memory and CPU than with strict limits.
importance: 4
evidence: 3
usefulness: 5
---

## In plain words
When an AI agent takes a coding test, it works on a real machine: it installs packages, runs tests, uses memory. So the size of the machine is part of the test. Anthropic noticed its scores didn't match the public leaderboard, and found that its system killed any container the instant it went over its memory allowance.

They reran Terminal-Bench 2.0 under six resource settings, from strict to unlimited, holding the model, the agent program and the tasks fixed.

Two things happened. Up to about three times the stated allowance, extra room mostly stopped pointless crashes and the score barely moved. Past that, the agent began solving tasks it couldn't solve before, because it could afford heavy tools. The test had become easier.

## What they found
- Uncapped scored 6 points above strict (p < 0.01).
- Infrastructure failures fell from 5.8% under strict limits to 2.1% at three times the limit, and 0.5% uncapped.
- From one to three times the limit, scores stayed within noise (p = 0.40). From there to uncapped, they rose almost 4 points while failures fell only 1.6.
- On SWE-bench (227 problems, 10 runs each), five times the memory added 1.54 points.
- Pass rates also seemed to shift with time of day. This is an anecdote, not a measurement.

(All from the main text; the post has no numbered sections or tables.)

## How far to trust it
My judgement: the weakest point is what's missing. The post doesn't name the model, the number of runs per setting or the raw scores on Terminal-Bench, and releases no data. "p < 0.01" can't be checked. It doesn't say how it treats several tries at the same task, which matters for that test. As the first of two readers, I scored evidence 3.

The other claims are softer still. It says the pattern repeats on other Claude models and "seems to hold" elsewhere, with no figures. The advice to doubt gaps under 3 points is a rule of thumb from one benchmark.

Good: the mechanism is plain and believable, one thing was changed at a time, and the result is awkward for a company that sells on benchmark scores. The recommendation, a guaranteed amount plus a separate higher kill limit, follows from the data.

## What it means if you run coding agents
Agents that share a busy machine can look worse when they are only starved. Log out-of-memory kills and timeouts apart from real failures, fix the resource limits, and repeat a comparison before believing a small gap. Don't choose between models on 2 points.
