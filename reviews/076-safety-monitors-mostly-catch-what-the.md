---
number: 076
title: Safety Monitors Mostly Catch What the Model Already Refuses
url: https://arxiv.org/abs/2609.05797
date: 2026-09-05
who: Sripad Karne (Columbia University)
group: Oversight, monitoring and control
code: https://anonymous.4open.science/r/explicitness-ladders-306E
read: full (body and all appendices, prompts and training details; the one chart read from its caption and the tables behind it)
status: done
line: Seven safety filters caught harmful requests the model would refuse anyway 1.1 to 6.4 times as often as softly worded ones it would answer.
importance: 4
evidence: 4
usefulness: 4
---

## In plain words
Many AI products put a filter in front of the model to catch harmful requests. Filters are scored on how many harmful requests they catch. This paper says that is the wrong score. If the model would refuse anyway, the filter added nothing. What counts is the requests the model would answer.

The author took 647 harmful requests and wrote each at three levels of bluntness, keeping the aim the same. The model tended to answer the soft versions. The filters tended to miss those same versions.

Both seem to use blunt wording as a sign of harm, so they share a blind spot.

## What they found
- Gemma 4 answered 340 of 647 requests when worded indirectly and 12 when worded bluntly (Section 4).
- On indirect wording, filters caught refused requests 1.1 to 6.4 times as often as answered ones (Tables 1 and 2).
- Of 344 requests answered only when softened, the filters let through 153 to 321 (Tables 1 and 2).
- Combining two filters by "either one flags it" didn't beat the best single filter at the same false alarm rate (Section 6).
- Training one filter on soft and blunt versions of both harmful and harmless requests raised its catch rate on answered ones from 0.24 to 0.89. False alarms on innocent text with scary words rose from 0.4% to 9.4% (Section 7). On a second filter, Llama Guard 3, the same training pushed them from 1.6% to 29.6% (Table 22).

## How far to trust it
My view: the weakest point is the claim that only wording changed. Two people agreed the aim was kept in 97% and 100% of 100 samples, but they often couldn't rank the direct and blunt versions. Claude Opus 5 wrote the rewrites, was one of the two judges that approved them, and labelled which requests got answered (Appendices D, E).

The size of the gap also varies a lot. For the filter that let the fewest through it was only 1.1 on indirect wording, though 2.0 on direct wording, and 1.0 on indirect with a second model, Qwen3. That filter also changed its mind on 17 to 25% of requests from run to run (Appendix G). So "every filter" hides a wide spread. Tests were single messages in English, and "answered" meant at least one of eight tries.

The rest is careful for a single author: ranges, a second model, a second set of ordinary messages, human checks and released data.

## What it means if you run coding agents
Judge a guard only on what gets past everything else. Before adding a second checker, look at whether it misses the same cases as the first.

## Terms
- **False alarm rate:** how often a filter flags something harmless. Here it was set at 1%.
