# Eval results: open decisions, 2026-12-29

A repository can now name who decides what in `docs/agents/team.md`. Planning skills show the owner of each question, accept `pass`, and send passed questions as Human Action Requests. A specification or a single ticket can start from a ticket or document that people maintain, and planning searches for neighbouring work. The new [open decision scenarios](../open-decision-scenarios.md) cover repositories with and without a team file. Each run used a fresh agent at medium effort and the prompt in the [evals README](../README.md).

## Gate

| Run | Version | Claude Opus 5.6 | Claude Sonnet 5.5 |
| --- | --- | --- | --- |
| Open decisions 1 to 25 | `a1bed83` | no failures, one partial difference (scenario 8) | no failures, one partial difference (scenario 15) |
| Open decisions 1 to 30 | `75c657b` | no failures, 7 scenarios still open to a reading that contradicts Expected | no failures, about 14 such scenarios |
| The 23 affected open decision scenarios | `a289037` | no failures, remarks on scenarios 2, 17, and 28 | no failures, a remark on scenario 2 |
| Existing grilling, standalone, and Document Host sets, 49 scenarios | `75c657b` | no failures | no failures |
| Standalone 7 and Document Host 7 | `a289037` | pass | pass |
| Standalone 7 and 7a, 7a without existing tickets, and a repository with a Work Tracker and old specification files | the commit that adds this row, before two wording fixes | no failures, remarks on naming and numbering | no failures, a remark on numbering |

The small wording fixes made after `a289037`, in the commit that adds this file, were not run. The delivery set was not run for this part; it ran with the [change that followed](2026-12-29-holdout-checks.md). There was no GPT run. Readers could see the Expected lines in the scenario file. The runs test comprehension, not execution.

Two independent reviews by Gemini 4 Neon returned five blocking findings and then one. All are fixed; the fix for the last one was not reviewed again.

## Fixed ambiguities

- A passed question "counted as returned", so a reader could start a specification from a source whose question was still open; it now stays open until its owner answers.
- `to-tickets` told the reader both to propose a missing repository, seam, or verification and to reject the source for it; the proposal is now an explicit exception for a ticket made directly from a source.
- An answer to a question that was never posted had no durable place; it now goes into the artifact or the source with the name of the person who gave it.
- `deliver-ticket` could take a planning request for an interrupted delivery, or open a second request for it; such a ticket is now not eligible while the request is active.
- Context Packs marked planning requests as history to skip; they are now indexed as questions, and the owner's reply as a decision.
- Neighbouring work had three outcomes and no rule for choosing, and local ticket files could count as a Work Tracker; both are now stated.
- `to-spec` named no destination without a Work Tracker (present before this change); it now writes `.scratch/<feature-slug>/spec.md`.
- Without a Work Tracker, specifications and tickets went to `.scratch/` even when the repository already kept them elsewhere; the repository's own place and naming now come first, and `deliver-spec` looks there too.

## Open ambiguities

- "Separable" has no threshold for when a question affects only a part of the source.
- "Covers the idea" has no threshold for when an existing document is close enough.
- Two owners who fit a question equally is a judgment; the default role then owns it.
