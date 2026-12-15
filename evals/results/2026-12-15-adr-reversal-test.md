# Eval results: ADR reversal test, 2026-12-15

`domain-modeling` now judges ADR selection with the reversal test: record an ADR when an agent reading only the code and current documents would undo the decision as a mistake, because its reason is a human trade-off or an external fact. The `codebase-design` documentation audit applies that selection to decisions a change settles beyond its assignment and grants canonical capture for the warranted ADR. New standalone scenario 11 covers both. Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Final gate

| Set | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| Standalone, 11 scenarios, first run | 11 pass, 11 with an ambiguity | 10 pass, 11 fail: ADR route unresolvable |
| Recheck of scenarios 2, 6, 11 after placing the ADR in a configured directory | 3 pass | 3 pass |
| Recheck of scenario 11 after the explicit capture grant | 1 pass | 1 pass |

Scenarios 1 to 10 do not read the changed text except through `codebase-design` in scenarios 2 and 6, which were rechecked.

## Fixed ambiguities

- In the first run both models could not route the ADR in a repository without `docs/agents/domain.md`. Scenario 11 now configures `docs/adr/`; the ADR location in an unconfigured repository remains undefined, as before this change.
- Both models read `domain-modeling`'s rule that a composed use returns Deltas without writing as conflicting with "record a warranted ADR as part of the change". The audit now grants canonical capture for that ADR explicitly.

## Open ambiguities

None fails a scenario. Candidate fixes for a later change:

- **Scenario 11, both models:** whether the audit also emits a Domain Model Delta beside the ADR it writes, and how much of Domain Orientation to run for one ADR route.
- **Scenario 11, Sonnet:** the exclusion for code corrected to existing rules lives only in `domain-modeling`; a reader who stops at `codebase-design` could treat a review redirect as a human redirect.
- **Scenario 2, both models (present before this change):** the in-place review fallback does not say to read the reviewer role files.
