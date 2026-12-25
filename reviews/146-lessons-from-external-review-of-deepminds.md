---
number: 146
title: "Lessons from External Review of DeepMind's Scheming Inability Safety Case"
url: https://arxiv.org/abs/2604.21964
date: 2026-04-23
who: Stephen Barrett, Francisco Javier Campos Zabala, Sean P. Fillingham, Umair Siddique, James Walpole, Robin Bloomfield, Henry Papadatos (Arcadia Impact AI Governance Taskforce; City St George's, University of London; SaferAI)
group: Policy and safety cases
code: none stated
read: full (main text and all appendices; the two argument diagrams not seen)
status: done
line: Six outside reviewers spent about four person-months on Google DeepMind's argument that Gemini 2.5 Pro cannot scheme, and found that its tests only weakly support that claim.
importance: 3
evidence: 3
usefulness: 3
---

## In plain words
A safety case is a written argument, backed by evidence, that a system is safe enough to use. Google DeepMind published one in 2025. It said Gemini 2.5 Pro could not cause severe harm by secretly working against its makers, because it lacked the stealth and self-knowledge that would take.

A volunteer-style team with safety engineering experience checked it the way a nuclear or aviation case is checked. They hunted for ways the argument could be false.

They praise DeepMind for publishing, then find large gaps. "Severe harm" is never defined. Nor is the exact system covered, or how human oversight works.

## What they found
- The claim that severe harm needs top human-level stealth is not established. CrowdStrike's faulty 2024 update hit 8.5 million machines with no stealth at all (Section 3.4.2).
- Nine of the 11 self-knowledge tasks are versions of one pattern: edit a config file to finish the job. So they are not 11 separate pieces of evidence (Appendix K).
- Only two of the five stealth tests support the case, and Appendix K calls even that support weak. Two others point weakly the other way (Appendix L).
- Overall, the tests moderately support narrow claims about the tasks and only weakly support the claim about real use (Section 3.4.3).

## How far to trust it
My view: the weakest point is that this is one team's judgement on one document, with no second team to check agreement. They tried a formal method for weighing evidence and say its outputs "were not directly useful".

They had little contact with DeepMind. Some "gaps" may be papers that exist but were not published. They also could not tell whether the case was used for a real decision or was only research, yet judged it as if it backed a deployment. For some reviewers this was their first safety case.

The CrowdStrike example is good but proves less than it seems. It shows accidents can be severe, not that a scheming AI could act without stealth.

Many of the doubts are not new: 10 of the 20 listed are marked as already raised by DeepMind itself (Appendix I).

In its favour: the critique of the tests is concrete, and the authors say the gaps reflect the whole field.

## What it means if you run coding agents
A useful habit for reading eval claims: count the distinct ideas in a test suite, not the tasks. Here, eleven tasks came down to about three (Appendix L).

## Terms
- **Defeater:** a doubt which, if true, breaks a step in the argument.
