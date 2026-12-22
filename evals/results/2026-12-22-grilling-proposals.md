# Eval results: grilling proposals, 2026-12-22

`grilling` now chooses a form per decision: a proposal with lettered alternatives when the agent can defend a recommendation, or an open question when only the user has the answer. Rounds put hard-to-undo and plan-changing decisions first, and terse replies settle only what they cover. The new [grilling scenarios](../grilling-scenarios.md) cover direct use and use through `grill-with-docs` and `wayfinder`. Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Gate

| Run | Claude Sonnet 5.5 | Claude Opus 5.5 | GPT-6 Luna, high effort |
| --- | --- | --- | --- |
| Scenarios 1 to 9, first version | 9 pass | 9 pass | not run |
| Scenarios 1 to 10, after the first fixes | 10 pass | 10 pass | 10 pass |
| Scenarios 1, 2, 3, 4, 9, 10, after the last fixes | 6 pass | 6 pass | not run |

The strongest GPT models were not available through Codex, so the GPT run used a smaller one and counts as a signal. Readers could see the Expected lines in the scenario file. The runs test comprehension, not whether sessions become shorter or decisions better.

## Fixed ambiguities

- `ok to 5` could mean item 5 alone; the range form is now `1-5 ok`.
- `grilling` had no state for a branch that `wayfinder` defers to a ticket; naming it as deferred now counts as visited.
- A story reply had no limit on inference; stated decisions are settled and implied ones return as proposals.
- An item made irrelevant by another answer was accepted by a general `ok`; it is now dropped and named.
- The terse-reply example appeared in rounds made only of questions; it now waits for the first round with proposals.

## Open ambiguities

- `grilling` has no threshold for decisions too small to raise, so trivial choices still reach the user.
- `domain-modeling` emits Deltas immediately while `grill-with-docs` returns them at the end (present before this change).
- `wayfinder` does not say whether its two charting steps need separate confirmations (present before this change).
