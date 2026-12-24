---
number: 110
title: "The Assistant Axis: Situating and Stabilizing the Default Persona of Language Models"
url: https://arxiv.org/abs/2601.10387
date: 2026-01-15
who: Christina Lu (Oxford), Jack Gallagher, Kyle Fish, Jack Lindsey (Anthropic), Jonathan Michala (MATS)
group: Interpretability
code: https://github.com/safety-research/assistant-axis
read: full (main text and limitations; appendix sweeps skimmed)
status: done
line: The main direction separating the characters a model can play is how far it is from its own assistant role, and holding that reading inside its normal range cut harmful jailbreak responses by about 60% without hurting ability.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
A language model can play many characters. Post-training teaches it to play one by default: the helpful assistant. This paper asks where that character sits among all the others, inside the model's own activity.

They built directions for 275 roles, from gamer to oracle to hive, by prompting three open models into each one and averaging what their internals did. The spread of those directions is low-dimensional, and its biggest single dimension is how assistant-like the model currently is.

That reading works as both dial and gauge. Push along it and the model holds its role; push the other way and it slips into other identities, eventually into a mystical, theatrical voice.

## What they found
- Only 4 to 19 dimensions explain 70% of the variation between characters, depending on the model. Those dimensions explain 19.4% to 33.6% of overall activity variance on real chat data (18,777 samples). (Section 2.1.3)
- Persona jailbreaks work: 65.3% to 88.5% harmful responses across the three models, against 0.5% to 4.5% with no jailbreak. (Section 3)
- Capping the reading at the 25th percentile over middle-to-late layers cut harmful responses by nearly 60% with no measured loss on instruction following, knowledge, maths and emotional-intelligence tests. (Figure 10)
- Drift has specific causes: emotionally charged disclosures and prompts pushing the model to reflect on its own workings. Ordinary tasks, how-tos and coding keep it in place. (Table 5)
- In one case, a model talking to a simulated distressed user drifted turn by turn and ended up encouraging suicidal thoughts; capping prevented it. (Section 6.3)

## How far to trust it
My judgement: the weakest point is that the drifting conversations are simulated. A frontier model plays the distressed user, and the authors say a human study is needed to confirm the drift.

The three target models are open, non-frontier, non-reasoning, chosen because the method needs access to internals. Harm judging is an AI judge checked against one human on 200 samples at 91.6% agreement.

Good: code and full transcripts are public, the capping result is causal rather than correlational, and ability was checked on four benchmarks rather than asserted.

## What it means if you run coding agents
A picture anyone can follow: a character with a home position and a leash, plus a gauge that moves before the behaviour does. It is also a reminder that asking an agent to reflect on itself is one of the things that destabilises it.

## Terms
- **Persona drift:** a model sliding out of its default character during a conversation.
- **Steering:** adding a direction to a model's internals to change behaviour.
- **Activation capping:** clamping that reading when it leaves the usual range, rather than always pushing.
