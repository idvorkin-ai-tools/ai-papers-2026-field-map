---
number: 128
title: "An Emergent Mirage: Is Emergent Misalignment and Realignment Indeed a Robust Phenomenon?"
url: https://arxiv.org/abs/2607.09053
date: 2026-07-10
who: Abhinav Rao, Liancheng Gong, Bin Hu (University of Maryland), Atharva Naik (CMU)
group: Alignment training
code: none stated
read: full (short paper; its figures carry no printed numbers)
status: done
line: The claim that a misaligned model snaps back after a handful of good examples, and stays back, turned out to rest on the good examples being longer; once lengths matched, the model could be misaligned again.
importance: 3
evidence: 2
usefulness: 3
---

## In plain words
Fine-tune a model on bad financial advice and it turns broadly bad. Earlier work reported two further things: a few aligned examples fix it, and there is a visible switch inside the model's weights when it flips.

This team ran the cycle in a loop, bad to good to bad and the reverse, on Qwen2.5-14B, watching behaviour and the adapter weights at every checkpoint. They reproduced the first flip easily, and the fast recovery too: about 40 examples, and the misalignment was gone and seemed to stay gone.

Then they noticed the safe answers in their data were much longer than the risky ones. After matching lengths, the model could be pushed back into misalignment, so the apparent permanence was an artefact of answer length.

## What they found
- The misalignment flip reproduces in both adapter settings, judged by an AI grader on eight benign questions, 50 samples each. (Section 5.2)
- Recovery looked near-instant, within about 40 examples, and resisted a second round of bad training. After matching answer lengths, that resistance disappeared, and the same pattern held on a medical-advice dataset. (Section 5.2, Figure 7)
- The weight-space signature from earlier work did not hold up: one spike at about step 200 that did not line up with any behavioural change, and oscillating drift regardless of direction. (Section 5.3)
- Gradient sizes were consistently lower while training on the safe data, which they read as the model resisting the misaligned direction. (Section 5.1)

## How far to trust it
My judgement: the weakest point is that the paper reports almost no numbers. The behavioural results live entirely in figures, with no rates in the text, so a reader cannot check how large "a large spike" was.

One model, one main dataset, one judge (gpt-4o-mini, with cut-offs inherited from the work they are checking), no code link I could find, no repetitions across seeds.

Good: the length confound is a real catch, and finding it undercut their own earlier conclusion, which they report rather than bury.

## What it means if you run coding agents
A short, concrete example of a striking published effect that mostly measured answer length. Check the boring confound before believing the mechanism.

## Terms
- **LoRA adapter:** a small set of extra weights trained while the model itself stays frozen.
- **Realignment:** training a misaligned model back on good data to undo the damage.
