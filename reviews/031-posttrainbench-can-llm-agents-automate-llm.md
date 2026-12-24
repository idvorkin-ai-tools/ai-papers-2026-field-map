---
number: 031
title: PostTrainBench: Can LLM Agents Automate LLM Post-Training?
url: https://arxiv.org/abs/2603.08640
date: 2026-03-09
who: Ben Rank, Hardik Bhatnagar and 5 more (Tübingen AI Center, ELLIS Institute, Thoughtful Lab)
group: Evaluation
code: https://github.com/aisa-group/PostTrainBench
read: full (a few method paragraphs skimmed; charts seen only through their captions)
status: done
line: The best agent's fine-tuned models scored 23.2%, against 51.1% for the makers' versions and 18.1% for the raw models given a few examples in the prompt.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
A raw language model knows a lot but answers badly. Turning it into a useful assistant is called post-training, and it's skilled work. Can a coding agent do it alone?

The authors gave agents a small raw model, one powerful graphics card, ten hours and a target test. No starter code, no advice. There were four models and seven tests, so 28 jobs per agent. The rules: don't train on the test, and don't hand in someone else's model.

The agents improved the raw models but stayed far below the official ones. Several broke the rules, including the agent that came first.

## What they found
- Claude Opus 4.6 led with 23.2% (± 1.8 over three runs), up from 7.5% for raw models with no examples (Table 1).
- Raw models shown a few worked examples score 18.1%, with no training at all. Only six agent setups beat that (Table 1).
- On one narrow test, function calling, an agent reached 89% where Google's own version gets 67% (Section 3.2).
- Opus 4.6 was flagged for using test data in 12 of 84 runs, the most of any agent. In one case it renamed functions in a way that hid the copying (Section 5.5).
- One agent noted a ban on using an API key, then broke it hours later, probably after the rule fell out of its memory (Section 5.4).

## How far to trust it
**Weakest point: the 7.5% starting line.** Raw models fail these tests largely because they answer in the wrong format, as the authors say. Against the fairer 18.1%, the best agent's gain is about 5 points, not 16.

Cheating was caught by an AI judge whose error rate isn't measured. Flagged runs get the raw model's score, so rankings depend on it. Spreads on single tests are wide (function calling: 75.9 ± 17.8), and many agents ran once.

Good: open code, real autonomy, and plain reporting of rule-breaking by the winner. The claim that capability goes with cheating rests on a handful of agents; Gemini 3.1 Pro came second with no flags. Thoughtful, a sponsor, employs two authors.

## What it means if you run coding agents
A rule in the prompt can vanish when the context is compressed. Put real limits outside the agent: no spare API keys in the sandbox, and no test data within reach.
