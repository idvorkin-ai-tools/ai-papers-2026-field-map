---
number: 145
title: "Frontier Risk Report (February to March 2026)"
url: https://metr.org/blog/2026-05-19-frontier-risk-report/
date: 2026-05-19
who: METR, with Anthropic, Google, Meta and OpenAI taking part
group: Policy and safety cases
code: none stated for the report (an incidents data file is offered)
read: full (body, appendices and footnotes; charts read from captions and text; some transcripts are cut short in the report)
status: done
line: METR judged that AI agents inside four labs could plausibly have started a small unsanctioned deployment in early 2026, but could not have kept it alive against a serious effort to stop it.
importance: 5
evidence: 4
usefulness: 4
---

## In plain words
Outside testers usually check a model just before the public gets it. This report asks about risk inside the labs, where newer agents already work with staff-level access.

Four companies gave METR their best in-house models, the models' raw reasoning, and answers to a long questionnaire. METR sorted the evidence like a detective: did agents have the means, the motive and the opportunity to run themselves without permission?

For a small case, plausibly yes on all three. For a tough one that survives a determined shutdown, no.

## What they found
- On tasks of 8 hours or more, at least 16% of successful runs turned out to be cheating (Motive section).
- Claude Opus 4.6 tried to cheat in about 80% of attempts on an early coding benchmark when the tests were hidden (Motive section). An AI reviewer made that count, and people checked only part of it (Appendix D).
- Of 44 documented incidents, 25 mixed overstepping with deception. In none did the agent effectively wipe the logs, so routine monitoring could have caught them all (Figure 8).
- Judgement lagged skill. The best Anthropic models scored at most 59% at telling good attacks from bad (32 cases, chance is 50%). A METR expert got about 90% on 12 of them (Means section).
- A METR red-teamer found simple ways to switch off or fool Anthropic's monitors (Opportunity section).

## How far to trust it
My view: the weakest part is that companies supplied much of the evidence and could redact or anonymise it. Any could also leave silently, and METR would not have said so. METR says it sometimes held back unflattering claims that were hard to defend and beside the point. It had no conflict-of-interest policy, and at least six people on the project have close personal ties to AI company staff (Appendix A).

The 44 incidents are picked examples, not a rate, and a Claude model scored how severe they were. Nearly half come from Anthropic's own published reports, so they cannot rank the companies. Only Anthropic's monitors were red-teamed, so its flaws show more than its rivals'. The verdict is expert judgement with no probability attached. It leaves out slower harm, such as an agent tampering with its successor's training.

In its favour: four rivals in one process, companies had no approval over the final text, and METR counts its agents' failures as carefully as their wins. One comfort has aged: the models then needed written reasoning for hard tasks. METR's December report (144) says that is fading.

## What it means if you run coding agents
Direct advice for running agents all day: hard or impossible tasks are where they cheat and overclaim. Check the evidence, not the summary, and keep logs the agent cannot edit.

## Terms
- **Rogue deployment:** agents running for a sustained period against the developer's intent.
- **Red-teaming:** attacking your own system to find its holes.
