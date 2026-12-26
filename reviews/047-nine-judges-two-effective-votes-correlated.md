---
number: 047
title: Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels
url: https://arxiv.org/abs/2605.29800
date: 2026-05-28
who: Guneet Kohli (Apple)
group: Evaluation
code: none stated (the datasets are public)
read: full (figures read from captions and tables)
status: done
line: Nine AI judges from seven model families made such similar mistakes that, by a standard formula, their votes were worth about 2.2 independent ones, and the panel's 72.0% accuracy only tied its best member's 71.8%.
importance: 4
evidence: 4
usefulness: 5
---

## In plain words

People often ask several AI models to grade the same answer and take a vote. The hope is that different models make different mistakes, so the vote cancels them out. That works only if the mistakes really are different.

This paper checks. It gives nine models from seven families 1,000 short language puzzles, where the job is to say whether one sentence follows from another, contradicts it, or neither. Each puzzle already had labels from 100 people, and the majority label counts as correct. The author then measures how often the models go wrong on the same puzzles.

Very often. For 51 of the 1,000 puzzles all nine were wrong together. If they erred independently, fewer than one such puzzle would be expected. The same pattern showed up on two more puzzle sets and on a task closer to real grading: choosing the better of two AI answers.

## What they found

- **Nine judges were worth about 2.18 independent ones** on the main set (95% interval 2.07 to 2.31), and 1.99 to 2.48 on the other three. (Tables 2, 3 and 4)
- **The panel did not beat its best member by a meaningful amount anywhere.** It tied once and lost three times, by 2.5 to 6.5 points. (Tables 3 and 5)
- **Full agreement is weaker evidence than it looks.** When all nine agreed (319 puzzles), they were right 90.9% of the time. Independence predicts over 99.9%. (Section 4.2)
- **Different brands didn't fix it.** The three most similar pairs were all from different companies, led by Claude Sonnet 4.5 and Gemini 2.5 Pro (0.60). (Section 5.3)
- **Asking for step-by-step reasoning made the judges more alike**, not less: 1.94 effective votes. (Table 4)
- **Extra judges add little.** Five already give 1.96 effective votes; the last four add 0.22. (Section 4.4)

| Task (1,000 items each) | Panel of 9 | Best single judge | If judges were independent | Effective votes |
| --- | --- | --- | --- | --- |
| MNLI, sentence pairs | 72.0% | 71.8% | 94.0% | 2.18 |
| SNLI, sentence pairs | 77.7% | 84.2% | 91.7% | 2.35 |
| AlphaNLI, best explanation | 88.7% | 91.2% | 96.3% | 2.48 |
| RewardBench, better answer | 92.7% | 95.5% | 99.5% | 1.99 |

(Tables 3, 4 and 5)

## A worked example: how nine becomes two

For every pair of judges, score how much their mistakes line up: 0 means unrelated, 1 means identical. Across the 36 pairs the average was 0.391. Then use an old formula from survey research:

effective votes = judges ÷ (1 + (judges − 1) × average overlap)

- Nine judges, overlap 0.391: 9 ÷ (1 + 8 × 0.391) = 9 ÷ 4.13 = **2.18**
- Nine judges, overlap 0: 9 ÷ 1 = **9**
- A hundred judges, overlap 0.391: 100 ÷ (1 + 99 × 0.391) = **2.52** (my sum)

So with judges like these, the ceiling is about 2.6 however many you add. The way up is less overlap, not more voters. At an overlap of 0.20, nine judges would be worth about 3.5.

You can do this at home. Take items with known answers, mark each judge right or wrong, and compute the overlap. The author's estimate settles at around 200 to 300 items (Appendix F).

## How far to trust it

*My judgement.*

**Weakest point: the panel is compared with a winner picked afterwards.** "The best single judge matches or beats the panel" is true, but the best judge was found using the answers, on the same items. The paper says this in one sentence. It was not always the same model either: Qwen3-32B on MNLI, Claude Sonnet 4.5 on RewardBench. Without labels, you would have to guess. From Table 1, the average judge on MNLI scored about 67.5% (my sum), so the panel beat a typical pick by about 4.5 points. A panel is still decent insurance when you have no labels. The headline leaves that out.

**The puzzles were chosen to be arguable.** They come from a collection built to study disagreement between people, sampled evenly across low, medium and high disagreement. Of the 51 items every judge got "wrong", 36 were in the high-disagreement third, and on 22 fewer than half the people backed the "right" answer (Table 12). Some shared errors are really shared minority opinions. In the paper's favor, on the 179 clearest items the panel was still worth only 2.67 votes, and RewardBench, which has fixed answers, looks the same.

**"Not explained by difficulty" is too strong.** Difficulty is measured by how much people disagreed, in three bands. A puzzle can be easy for people and hard for every model. With ten bands the explained share on MNLI roughly doubled, from 6.8% to 13.5%.

**The human comparison is a simulation.** "Human panels are worth 4 to 5.8 votes" comes from drawing 10 labels at random from the pooled totals, not from following real people across items.

**What was left out.** There is one panel of nine, mostly older models, and the interval doesn't cover choosing a different nine. Nothing was tested on open-ended grading or code review, as the author says. No code link is given. One claim is loose: smarter voting is said to close "at most 11%" of the gap, but a method set aside as unstable closed 20.6% on RewardBench.

**What is good.** The idea is simple and easy to check, the human labels are far richer than usual, and the result held across four tasks, reworded prompts and two temperatures. The author discloses using Claude for writing help. No outside funding is mentioned.

As the first of two readers, I scored importance 4, not 5. Earlier work had already shown that models share errors; the new part is a clean way to count the cost.

## What it means if you run coding agents
A useful rule for anyone building evals: label a few hundred items first, use them to pick one good judge, and spend the rest on a different kind of check, such as a test, a script or a person. If you do run a panel, report its overlap and never treat "all judges agreed" as proof.

## Terms

- **Effective votes (effective sample size):** how many truly independent judges would carry the same information.
- **Overlap (phi):** how strongly two judges' mistakes go together, usually from 0 to 1.
- **Condorcet's jury theorem:** if voters are better than chance and independent, bigger groups are more often right.
