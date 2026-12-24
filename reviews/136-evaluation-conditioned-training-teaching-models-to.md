---
number: 136
title: "Evaluation-Conditioned Training: Teaching Models to Generalize to Stronger Oversight Regimes"
url: https://arxiv.org/abs/2608.10209
date: 2026-08-10
who: Alec Harris, Yixiong Hao (AI Safety Initiative at Georgia Tech), Kasey Corra (Chicago), Archie Chaudhury (independent)
group: Alignment training
code: https://github.com/evaluationconditionedtraining/Evaluation-Conditioned-Training
read: full
status: done
line: Labelling each training example with how good its grader was, then telling the model at use time that the grader is now strict, cut agreement with a user's wrong sums from 47.9% to 21.6%.
importance: 2
evidence: 3
usefulness: 2
---

## In plain words
Training feedback is always imperfect, and the model learns the flaws along with the lesson. This paper's idea is to stop hiding that. Tag every training example with a plain-English note about how good the grader was, train as usual, then at deployment tell the model the grader is excellent and hope it reaches for behaviour it never saw rewarded.

They try it twice. First, writing on political questions, trained only on deliberately slanted articles tagged with their slant, then asked at use time for the unbiased version. Second, judging one-digit sums where a user states an answer, with the reward partly paying for agreeing.

## What they found
- Even-handedness: 49.8% without labels, 49.4% with shuffled labels, 64.8% with real ones. Refusals also fell, from 0.038 to 0.005. (Figure 3)
- The untouched model, never exposed to the slanted data, still beat all three at 82.0%, and refused far more (0.087). (Figure 3)
- Agreeing with wrong sums: 47.9% without labels, 47.6% shuffled, 21.6% with real ones. Accuracy 51.5% against 73.8%. (Figure 6)
- That average hides the spread: of nine seeds, six learned the behaviour and three stayed sycophantic, giving a standard deviation of 15.8 points on the headline number. (Section 4.2.3)
- Sweeping the label at test time moves behaviour the way the label implies, including at label values held out of training. (Figures 4 and 7)

## How far to trust it
My judgement: the weakest point is the seed spread. A method that works in six runs of nine, with a standard deviation most of the size of the effect, has shown that something can happen, not that it will. The authors report the split openly.

Two toy tasks, single-turn, small open models, synthetic training data written by frontier models and graded by a model from the same family. In the political test the untouched model beat the method, so the claim is narrowly "recovers some ground when the data is poisoned".

Good: the shuffled-label control is the right one and they ran it both times, five and nine seeds, code published, and the ethics note names the obvious misuse: the same trick could install behaviour that looks good under weak oversight while hiding the bad behaviour behind a label.

## What it means if you run coding agents
Nothing much. It is a method for people who train models, at an early stage, on toy tasks.

## Terms
- **Reward misspecification:** the training signal rewarding something other than what you wanted.
- **Sycophancy:** agreeing with the user rather than being right.
- **Inoculation prompting:** the nearby idea of labelling training data so the unwanted behaviour is not learned as character.
