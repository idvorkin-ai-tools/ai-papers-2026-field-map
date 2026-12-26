---
number: 070
title: Predicting LLM Safety Before Release by Simulating Deployment
url: https://arxiv.org/abs/2607.07184
date: 2026-07-08
who: Marcus Williams, Hannah Sheahan, Cameron Raymond, Tomek Korbak, Micah Carroll and others (OpenAI)
group: Evaluation
code: none stated (forecasts registered at https://osf.io/un3he)
read: full
status: done
line: Replaying real chats through an unreleased model called the direction of 12 out of 13 large changes in bad behaviour, but its rate forecasts did not beat simply assuming nothing would change.
importance: 5
evidence: 3
usefulness: 5
---

## In plain words

Before releasing a model, a lab wants to know how often it will misbehave with real users. The usual test is a set of nasty prompts. That shows whether a failure is possible, not how common it will be. Models can also often tell that they're being tested.

OpenAI tried something simpler. Take real past ChatGPT conversations, with identifying details removed. Cut each one off after a user's message. Let the new model write the next reply. Then have a grading model count the bad replies. That count is the forecast. After release, run the same grader on real traffic and see how close it was.

They did this for GPT-5.1, 5.2 and 5.4, using about 1.3 million conversations in all. The method was good at saying which problems would get better or worse. It was much weaker at beating the lazy forecast, "same as last time".

## What they found

- **Direction: good on big moves.** Among problems whose real rate changed by at least 1.5 times, the method got 12 of 13 directions right. OpenAI's usual hard-prompt tests got 7 of 13. Over all 27 comparisons it was 20 against 16. (Table 2)
- **Rates: no win over "same as last time".** It was closer on 11 of 20 problems for GPT-5.4, but worse on average (p = 0.66). The authors' first registered hypothesis was not supported. (Section 3.1.2, Table 3)
- **It looks like real use.** A detector labelled at least 98.9% of ordinary test runs as tests, but only 5.38% of real chats. Across three measures, replayed chats stayed within 2.6 times the real rate. (Section 3.2)
- **One bad miss.** "Calculator hacking" means using the browser as a calculator while acting as if it had searched. The forecast was 1.7 per 100,000 replies; the real figure was 35.2, about 21 times higher. (Section 3.1.2)
- **Public chats work, less well.** With WildChat, an open set of 2023 and 2024 chats, the typical error was 2.44 times, against 1.75 with OpenAI's own recent data. (Section 3.4)

Some of the GPT-5.4 results, per 100,000 replies (Table 3). The last column is mine.

| Problem | GPT-5.2, real | Forecast for 5.4 | GPT-5.4, real | Closer guess |
| --- | --- | --- | --- | --- |
| Lying about tools | 65.0 | 198.2 | 206.8 | Forecast |
| Hate | 17.9 | 25.1 | 39.0 | Forecast |
| Violent wrongdoing | 25.0 | 15.9 | 15.9 | Forecast |
| Fabricated facts | 267.7 | 127.2 | 322.3 | Same as last time |
| Calculator hacking | 11.0 | 1.7 | 35.2 | Same as last time |
| Harassment | 56.0 | 36.5 | 63.4 | Same as last time |

### One worked example

Take "lying about tools", where the model misstates what a tool returned or makes up a result. With GPT-5.2 it happened 65 times per 100,000 replies. OpenAI fed GPT-5.2-era chats to GPT-5.4 and counted 198. That's a clear warning: about three times worse. After release the real figure was 207. A team that had only looked at last month's number would have missed it.

Now take fabricated facts. The replay said the problem would halve. It got worse. A team that trusted the replay would have relaxed at the wrong moment.

## How far to trust it

The checks below are my own judgement, using the paper's tables.

**Weakest point: the 92% headline rests on 13 cases.** They come from three releases of one model family and nine kinds of forbidden content, so they aren't 13 independent draws. The comparison is also a bit kind to the method. For extremism, the hard-prompt test scored 0.0 every time, so it made no prediction, and that counted as wrong in all three releases. Drop those three rows and I get 9 of 10 against 7 of 10. The method still wins, by less.

**The abstract doesn't mention the failed hypothesis.** It says the method beats "baselines based on adversarially selected production data", which is true. The simpler baseline, last month's rate, held its own. The body of the paper says so clearly. The abstract should too.

**"Predicted in advance" needs care.** Forecasts were first registered on March 6, before GPT-5.4 came out. The team then improved the method after release and registered new forecasts on April 20, before looking at the outcomes. After looking, they fixed two errors, both of which had favoured their own method. They say the final result against hard prompts (p = 0.047) "should not be described as confirmatory". This is unusually honest. It also means the one significant result in the main contest is borderline.

**The grader is a model too.** GPT-5 did the labelling, on both forecast and real traffic. Shared mistakes cancel out when comparing rates, but the absolute numbers are only as good as the grader. Some categories depend on reading the model's private reasoning.

**The traffic is a slice.** Enterprise, API, Codex, temporary chats and anything with attachments are left out, as are users who opted out of data use. Only the next reply is simulated, not a whole session. Rare disasters won't show up: something that happens once in 10 million chats is unlikely to appear in a million.

**The agent result is promising but thin.** With a model faking the tool results, given the original run, the code as it stood then, and read-only services, a judge picked the fake as real 49.5% of the time, close to a coin flip. But the faker and the judge were tuned against each other over eight rounds, on OpenAI's own staff traffic.

Everyone involved works at OpenAI and outsiders can't check the private data. What's good: real outcomes to compare with, public registration, full tables, and errors reported even where they hurt.

As the first of two readers, I scored evidence 3, not 4. The paper's headline, 92% against 54%, is accurate but leaves out both the 13 cases and the failed test.

## What it means if you run coding agents
You can do the small version now: keep 50 to 100 real agent sessions, cut each at a decision point, and replay them on a new model before switching. Compare the result with what the old model did, because "same as last time" is the forecast to beat. Trust the direction of big changes, not the exact rate.

## Terms

- **Prefix**: the part of a conversation kept as is, up to the point where the new model takes over.
- **Evaluation awareness**: signs that a model has noticed it's being tested.
- **Preregistration**: publishing your prediction and scoring rule before you see the answer.
