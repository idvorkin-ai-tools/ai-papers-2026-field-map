---
number: 147
title: "Clear, Compelling Arguments: Rethinking the Foundations of Frontier AI Safety Cases"
url: https://arxiv.org/abs/2603.08760
date: 2026-03-08
who: Shaun Feakins, Ibrahim Habli, Phillip Morgan (University of York)
group: Policy and safety cases
code: none stated
read: full (text; the argument diagrams were not seen)
status: done
line: Safety engineers argue that AI labs borrowed the term "safety case" but dropped its core, which is managing risk from first design to retirement and not only at release.
importance: 3
evidence: 2
usefulness: 2
---

## In plain words
Nuclear plants and aircraft have long needed a safety case: a reasoned argument, with evidence, that the system is safe enough. AI labs now use the same phrase. Three York researchers ask whether they mean the same thing.

They say no. The AI versions mostly test a finished model and argue that nothing bad turned up. A plane is not called safe because it did not crash in testing. It is safe because of choices made all through design, with testing as one step.

They then sketch their own version, as an argument tree covering deception and help with weapons.

## What they found
- Most AI safety case papers treat only the release decision, or cover development briefly (Section 2.3.2).
- Several misuse the method. One published template backs a claim directly with evidence and skips the reasoning between them (Section 2.3.1).
- Pairing a safety case with a "risk case" is advised in AI papers and cited by the International AI Safety Report. Safety authorities had already reviewed that idea and rejected it (Section 2.3.1).
- They list 13 related documents and say none of the cited work had formal peer review (Appendix B).

## How far to trust it
My view: this is an opinion paper by people from the field it promotes, and nothing in it is tested. There is no evidence that the older method makes AI safer, or that it would have caught a problem the newer one missed.

Their own example is thin. The argument tree uses placeholders and results from other papers, so it shows the shape of a case and not a working one. They also grant that many number-based methods may not carry over, because models are unpredictable, and that industry standards do not exist yet. Those are the hard parts.

The strongest point stands without data: a clean test at the end is weak evidence if nobody recorded the risks along the way. The history is well sourced, and the criticism names papers and quotes them.

## What it means if you run coding agents
Nothing much day to day. The aircraft line is a good way to explain why passing evals is not the same as being safe.

## Terms
- **Residual risk:** what is left after the fixes, which someone must knowingly accept.
