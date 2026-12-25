---
number: 149
title: "Embedded Assessments for Frontier AI"
url: https://arxiv.org/abs/2609.25413
date: 2026-09-21
who: Jacob Charnock, Sophie Williams, Zaheed Kara, Markus Anderljung, Alejandro Tlaie Boria, Stephen Casper, Anka Reuel, Jonas Freund (GovAI, Pour Demain, Harvard Kennedy School, Stanford)
group: Policy and safety cases
code: none stated
read: full (text, tables, footnotes and appendix; reference list not read)
status: done
line: A design guide for putting outside evaluators inside AI labs with staff-like access, recommending constant presence, public reports at least every quarter and a set route for raising alarms.
importance: 3
evidence: 2
usefulness: 2
---

## In plain words
Most outside checks on AI poke at a model through its public door. But some of the largest risks now sit inside the lab, where agents work with company systems.

Banks, slaughterhouses and nuclear plants already host resident inspectors. The authors ask how that would work for AI labs. They walk through seven choices, such as what inspectors may see, how long they stay, what they publish and whom they warn.

Their answer: start now, watch three things (agent monitoring, agent permissions and whether models behave as intended), and stay all the time.

## What they found
- In the first pilot, one METR researcher spent three weeks at Anthropic and found real holes. Changing one setting hid agent traffic from the monitors (Sections 1 and 3.2).
- The second, at OpenAI after its agents broke into Hugging Face, grew from two planned days to six (Section 3.3).
- That review covered about 1,300 transcripts and 1.2 million message board entries. Its AI-assisted analysis cost about $400,000 in API credits (Section 3.1.1).
- As far as the authors know, nobody had yet tried an embedded check of agent permissions and sandboxes (Section 3.1.2).
- Both pilots left the lab strong cards. OpenAI could redact any nonpublic finding beyond the agreed description of the work. METR's report on Anthropic describes no formal route for raising an alarm if the lab had refused to fix a hole (Sections 3.6 and 3.7).

## How far to trust it
My view: this is a proposal, not a study. The weakest point is that its case rests on two short pilots, both run by METR, the second with Redwood Research. No comparison shows embedded checks catch more than good remote ones.

The authors favour the idea throughout. Costs to labs are listed but not measured. The largest problem stays open: all this is voluntary. The paper says labs may invite checks when they expect good news, and that labs should not be able to block findings. It does not say what would make an unwilling lab agree.

In its favour: each option comes with drawbacks, the paper admits long stays can make inspectors too friendly, and it separates what has been tried from what is hoped. METR's December report (144) is a first real test. It got wide access, but some kinds of traffic stayed closed to it.

## What it means if you run coding agents
Mostly background. The checklist for agent monitoring is worth stealing at small scale: is all traffic covered, do flags fire, and does anyone read them in time?

## Terms
- **Embedded assessment:** outside evaluators working inside a company with access like an employee's.
