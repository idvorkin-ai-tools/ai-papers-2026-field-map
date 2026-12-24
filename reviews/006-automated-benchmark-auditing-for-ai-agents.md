---
number: 006
title: Automated Benchmark Auditing for AI Agents and Large Language Models
url: https://arxiv.org/abs/2605.26079
date: 2026-05-25 (v2 read, 2026-05-26)
who: Junlin Wang, Federico Bianchi, James Zou and 4 more (Duke, Together AI, Stanford)
group: Evaluation
code: https://github.com/IsThatYou/auto-bench-audit
read: full (text; bar charts not visible)
status: done
line: An AI auditor flagged a major fault in 25.7% of 34,285 benchmark tasks (8,819), though experts fully agreed with only 73% of the major faults they rechecked.
importance: 4
evidence: 3
usefulness: 4
---

## In plain words
Benchmark tasks have bugs too. The question may leave out something the answer key demands, the machine may lack a needed file, or the checker may reject a right answer. Finding these by hand is slow.

The authors pointed a coding agent (Claude Code with Opus 4.7) at 168 benchmarks and had it inspect tasks one at a time. For each fault it had to name the kind, how bad it was, the file that proved it, and a fix. The test for "major" was: could most of five experienced developers, given only the prompt, produce something the checker accepts?

It flagged about a quarter of tasks as majorly broken and another 15.1% as having minor faults.

## What they found
- Safety and alignment benchmarks were worst, with 42.2% of tasks majorly flawed. Medical was 41.5%, coding 14.1%, maths 13.2% (Table 1).
- On Terminal-Bench 2, it found 14 of the 21 faults that maintainers had fixed on their own (Table 2).
- Of 56 major findings checked by hand, 73% matched strictly and 91% at least partly (Table 3).
- Dropping flagged tasks raised average scores by 9.9% on SWE-bench Verified and 9.6% on Terminal-Bench 2 (abstract). Removing only major ones on SWE-bench gave about five points (Figure 10).
- An audit costs about $0.60 a task (Appendix C.5).

## How far to trust it
My judgement: the weakest point is that 25.7% is a count of accusations, not of confirmed faults. If the 73% strict rate held everywhere, the real figure would be nearer 19%, and that rate comes from well-known benchmarks only.

The famous ones also look much better than the headline: SWE-bench Verified had 21 of 500 flagged major, GPQA 5 of 198 (Table 4). The safety figure leans on odd entries such as a set of benchmark description cards (197 of 200). And the tool can miss things. It flagged 85 of 731 SWE-Bench Pro tasks; OpenAI's review of the same set, with humans, put the broken share near 30%.

Higher scores after dropping flagged tasks prove little alone, since hard tasks may be flagged more.

Good: tool, prompts and all findings are public, and the match with independent maintainer fixes is real evidence.

## What it means if you run coding agents
Worth running on your own eval sets at this price. Treat the output as a list of leads, and use the "five developers" question when writing a task.
