# Eval results: holdout checks and changed sources, 2026-12-29

In work with several tickets under a specification, or in one ticket whose check lives in a repository of its own, a new or changed end-to-end check is now written by an agent that does not see the product code. A delivery notices when people change a source after the specification was published. Setup asks who decides what and which documents people use. New scenarios are in the [delivery](../delivery-scenarios.md), [standalone](../standalone-scenarios.md), [Document Host](../document-host-scenarios.md), and [open decision](../open-decision-scenarios.md) sets. Each run used a fresh agent at medium effort and the prompt in the [evals README](../README.md).

## Gate

| Run | Version | Claude Opus 5.6 | Claude Sonnet 5.5 |
| --- | --- | --- | --- |
| Delivery, all 52 scenarios | `2f3b875` | no failures, remarks on scenarios 37, 39, and 41 | no failures, remarks on about 11 scenarios |
| Standalone, 10 Document Host, and 19 open decision scenarios | `2f3b875` | no failures | no failures |
| The 41 affected scenarios | `7859438` | no failures, remarks on five | open decision scenarios 31, 32, and 33 failed |
| Rerun of the 35 affected scenarios | `613d645` | no failures, remarks on scenarios 39a, 40, 44a, 44c, and 52 | no failures, a remark on scenario 41 |
| Delivery scenarios 37 to 39a, 40, 42, 44c to 44e, and 52 | `3097202` | no failures, remarks on 37, 40, 44e, and 52 | no failures, a remark on scenario 40 |
| Ticket classification: delivery 1 to 3, 14, 15, 24, 25, and 27, open decision 30, and three variants of it (answered, completed, on the frontier) | `78e2165` | no failures, a remark on delivery 3 | no failures, a remark on delivery 3 |

The three failures had one cause: the condition for a separate check ticket was ambiguous. All three scenarios pass on `613d645`. The row for `3097202` covers the small wording fixes made after it and the rule for a check whose environment exists only after the merge (scenarios 44d and 44e). The Expected line of scenario 40 was then corrected to match the text; it was not run again. There was no GPT run. Readers could see the Expected lines in the scenario files. The runs test comprehension, not execution.

Two reviews by Gemini 4 Neon returned five blocking findings and then three. All are fixed; the fixes after the second review were not reviewed again.

## Fixed ambiguities

- "Several tickets need a check" could be read as a check that spans several slices; the condition is now that the work has several tickets under a specification.
- A holdout check could run between two tickets or without a specification, and each variant needed its own rules; only two shapes remain.
- The agent that corrects product code after a handoff was not told that a holdout check exists.
- A check found wrong after its ticket closed had no author; a fresh one now gets the obligation and the scenario.
- A scenario that contradicts the specification had no route; it is now an Open Decision.
- A failing check conflicted with the green slices of `implement`, and its author had no source for a running build; both are now stated.
- A changed product page fell under two rules with opposite results; a document named in Context Scope now follows only its baseline.
- The user's answer about an unclear source change was not recorded, so the next reread would have asked again.
- With a team file, a question about the run itself, such as whether an earlier execution has ended, fell to the default role; it now goes to the user who leads the work. Claude Sonnet 5.5 confirmed the new wording on delivery 3 and two variants; Claude Opus 5.6 did not read it again.

## Open ambiguities

- A worktree may contain the other side's work. The separation rests on instructions, and an agent that has seen the other side reports it.
- A project whose CI runs end-to-end tests on every push may see the holdout check fail while the product is unfinished.
- How to verify that a commenter holds a role is left to the team's own list.
- For a run started by a schedule, the text does not say how to find the user who leads the work.
