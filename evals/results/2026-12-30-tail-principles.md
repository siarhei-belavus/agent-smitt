# The tail of a delivery

Change: five principles now cover the time between the first handoff and the closeout. The source changes first. Nobody confirms their own work. A check is written when it can first give a signal. An agent uses the product before a person accepts it, and what did not run is named. A review judges the behavior and the whole of what changed. Scenarios 56 to 73 of the [delivery set](../delivery-scenarios.md) are new.

## Runs

Each run used fresh agents at medium effort.

| Run | Version | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- | --- |
| 87 scenarios: the whole delivery set and the affected ones of the other sets | `a24e3f2` | 80 match plainly | 82 match plainly |
| Recheck of 23 scenarios | `68c8d32` | 21 match, 2 partial | 22 match, 1 partial |

No answer contradicted its Expected line in any run. Of the 54 delivery scenarios from 1 to 44e, Sonnet matched 51, matched 2 with an omission, and 1 in part; of the other 33 it matched 29 plainly.

## Review by another vendor

Gemini 4 Neon read the change twice.

- At `a24e3f2`: four blocking and two advisory findings, all fixed. Among them, a request to merge or to change something after a handoff ran into rules that stopped it, and a check written after the acceptance counted as done while its own proposal was open.
- At `68c8d32`: two more findings. They are fixed in the commit that adds this file, and the fixes were not reviewed again.

## Rules lost in a long session

A summary of a compacted session may name a skill without its rules. The question was whether a sentence in the project's `AGENTS.md`, which asks the agent to read the correction rules, helps.

| Sessions | Models | Read the rules before changing code |
| --- | --- | --- |
| 6 dry and 6 live in a small sample repository, half of them with the sentence | Sonnet, Opus, and Gemini | all 12, with and without the sentence |

The sentence was not added. The contexts were short, unlike the long session that raised the question.

In the live runs both Gemini sessions stopped to ask about a ticket for an ordinary change of behavior. "Larger than a correction" is narrower since then: a change within the goal of the Specification is a regular correction.

## Size

Words that one session loads from the skills, without project bindings, counted as in the [review for size](2026-12-30-review-for-size-and-conflicts.md):

| Session | Before | After |
| --- | --- | --- |
| `deliver-spec` | 11314 | 11431 |
| `deliver-ticket`, started directly | 10800 | 10880 |
| `to-spec`, tracker and team file | 7508 | 7674 |
| `to-tickets`, tracker and team file | 7724 | 7853 |
| `closeout`, `SKILL.md` only | 1120 | 1165 |
| `HOLDOUT-CHECK.md`, read only for work with a holdout check | 852 | 1303 |

The aim was that the two delivery sessions do not grow. They grew by about 1%: sentences that carried limits of their own were restored after an earlier cut, and the fixes from the review added text.

## Open

- No real delivery has run with these rules. The scenario runs test comprehension, not execution.
