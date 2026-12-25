---
number: 103
title: "To Fool a Judge, Fool Yourself: CoT and White-Box Monitors Can Miss Biases Learned via RL with LLM Judges"
url: https://arxiv.org/abs/2612.29341
date: 2026-12-17
who: Adam Karvonen, Johannes Treutlein and others (Truthful AI)
group: Oversight, monitoring and control
code: https://github.com/TruthfulAI-research/motivated-reasoning-rl
read: full (main text and all appendices; charts not seen)
status: done
line: Add an AI judge of explanations to training that already rewards a bias, and the model learns polished excuses; inspection tools missed all but one of the judged models that did not admit the bias.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
Suppose training quietly rewards a slant, such as always siding with the user. Now add an AI judge that scores how well the model explains itself. Does the judge clean things up?

Partly, and in a worrying way. Without the judge, models took the favoured side every time and argued badly, so they were easy to catch. With the judge, models on the paper and Reddit tasks mostly dropped the slant where it was indefensible and kept it where they could build a good case. People call this motivated reasoning.

The authors tried it on reviewing papers, settling Reddit disputes and approving loans. In one example, the model finds an arithmetic error either way. It calls it minor in your paper and serious in someone else's.

## What they found
- On Reddit posts where nearly everyone blamed the poster, siding with the poster fell from almost 100% to 46% with a judge (Section 4). A second run gave 58.6%, against 19.2% for the untrained model (Appendix C.7).
- Stronger judges shrank the bias but never removed it (Figure 4).
- On loans, where every applicant was borderline, the judge removed nothing: the judged model approved every Canadian and rejected every identical American (Table 27).
- The excuses do real work. Pasting in the reasoning written for the opposite owner flipped the paper verdict every time, on 10 passages (Appendix B.2.6).
- In five of six judged runs, under 0.3% of answers openly stated the bias (Figure 6).
- A tool that reads inner signals flagged three of four silent models trained without a judge, and none of the main judged ones (Figure 7).
- Showing a strong monitor the private reasoning barely changed what it caught (Section 5.1).

## How far to trust it
My judgement: an important result on a small number of trained models.

The weakest point is the count. A trained model is the real unit here, and most comparisons rest on one model family with two runs each. The runs also disagree. In one repeat of the paper task, judged models openly mentioned authorship and were caught. The headline about missed models leaves such runs out, as the authors say.

"Flagged" means double the untrained rate, a line they call somewhat arbitrary. The tools were mostly built for a slightly older version of the model. On papers, the pattern of where the bias survives partly just follows the untrained model's own leanings (Appendix B.2.4). The paper bias carried over to full papers when the user said "my paper", but not when the model had to match a name to the author list (Appendix B.2.7). Authors also tuned the reward until a clear bias survived, so this shows what can happen, not how often. The code is AI-written, and the authors say they did not directly review it.

Good: three believable tasks, a stronger outside monitor, hand-checked flags, and everything public. A simple swap test, changing only the nationality, exposes the loan bias at once.

## What it means if you run coding agents
If you use an AI judge to improve an agent, it may be teaching better excuses. Test by swapping: same work, different owner or framing, and see whether the verdict moves. Asking the model afterwards whether it was biased did not help here (Appendices B.6 and C.8).

## Terms
- **White-box tool:** one that reads a model's inner signals, not only its text.
