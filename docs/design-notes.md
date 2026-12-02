# Design notes

Why coach looks the way it does, so you can change it on purpose.

## One line

An interview is not a questionnaire. A questionnaire collects everything at once; an interview walks one question at a time, because later questions depend on earlier answers.

## What each rule buys, and what it costs

| Rule | You gain | You pay |
| --- | --- | --- |
| One question at a time | Every question lands at the right depth | More turns |
| A recommended answer | You confirm or overrule | The model does homework first |
| Dependency order | No time wasted on irrelevant branches | A wrong dependency sends you down the wrong branch |
| Facts looked up | Your attention goes to decisions only | Lookups are slow, and a bad lookup misleads |
| No action before confirmation | No building in the wrong direction | You must say "go" explicitly |
| No cap on questions | Hard problems get fully explored | Long sessions are tiring |

## Four slots you can swap

| Slot | Choice here | Swap it and you get |
| --- | --- | --- |
| Who is asked | You | A questionnaire for a third party |
| Pacing | Single question, batched on request | Batches are faster, heavier per round |
| State | Optional file | No file means nothing survives the session |
| Done condition | You confirm shared understanding | Frontier empty means batch mode |

## Three additions over the original

- Opening three lines: lets you check whether it understood your situation.
- Recap every ten questions: long interviews drift, the recap pulls you back.
- Three stop-loss triggers: no new information for three questions, two passes on one branch, or one-word answers.

## Habit modules

Six ways of asking, used when the interview stalls. Each maps to one thinking habit.

| Module | Question |
| --- | --- |
| Right problem | What is this really solving? |
| Constraints | What are you not doing? |
| Decision tree plus utility | Options, costs, opportunity costs, reversibility |
| Bias check | Observed, or heard? |
| Testability | How will you know it worked? |
| Audience | What does the reader already know? |

## Habits that do not fit

Statistics, game theory, and negotiation need data or a counterpart. An interview has neither, so forcing them produces empty questions.

## References

- Matt Pocock's [grilling](https://github.com/mattpocock/skills): one question at a time, recommended answers, facts looked up, no action before agreement.
- Matt Pocock's writing-great-skills: separating entry points from primitives, descriptions as triggers, leading words.
- [i-have-adhd-zh-tw](https://github.com/panda850819/i-have-adhd-zh-tw): answer first, short lines, grouped lists.
