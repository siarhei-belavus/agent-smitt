# Evidence

Evidence is a validation or review result bound to the exact inputs it was produced from. It stays valid while every one of those inputs is unchanged. When an input changes, refresh the results that depend on it and keep the rest.

## Dependencies

Record each result's dependencies with the result, not in a separate registry.

| Result | Depends on |
| --- | --- |
| Repository validation | The repository's exact head. |
| Standards review | The exact head, its Fixed Review Base, the governing authority, and the standards sources applied. |
| Cross-repository validation, and the pass through the product | Every influencing delivery head, each repository-backed Validation Source at its exact commit, and the meaning of its Validation Obligation. |
| Spec review | The complete head set and review bases under review, the validation evidence it read, and the governing authority. |

A review of uncommitted work also depends on its Worktree snapshot ID.

## What a change invalidates

- A changed delivery head invalidates that repository's validation and Standards review, every cross-repository result it influences, and the Spec review.
- A changed Fixed Review Base invalidates the affected Standards review and the Spec review. Synchronizing a target into a delivery also changes its head.
- A changed Validation Source commit invalidates the cross-repository results that used it and the Spec review.
- Changed governing authority invalidates the reviews that depend on it, and validation only where an obligation's meaning changed.
- Target advancement alone changes merge readiness. It is neither a new delivery head nor proof of integration.
- A **fix review** reviews only a fix's diff, from the previously reviewed head to the changed head, against the same Fixed Review Base, the same authority, and the earlier result of that axis with its findings and dispositions. It refreshes that axis's result for the changed head. When the base or the authority changed, or the earlier result is no longer valid, review the complete diff instead.
- The review of one correction after a handoff covers that correction's diff. The review at batch close covers the complete batch and replaces the results that the batch invalidated.

When a dependency cannot be established, refresh the result instead of assuming it still holds. A refresh never erases implementation, publication, or a confirmed merge.

## Verification order

Order verification by cost so defects are caught before expensive harnesses run:

1. **Cheap automated checks:** focused and unit tests, linting, typechecking, and fast builds, so every review starts from a working result.
2. **Independent review** (`code-review`). **A review judges the behavior and the whole of what changed,** on both the Spec and the Standards axis, because many defects come from an earlier fix. Drop a preliminary Spec pass when a full Spec review follows soon after.
3. **Expensive automated checks** after review passes: browser automation, computer use, end-to-end suites on a stand, slow full-repository suites, and live-model runs. A check that can run only after the merge is written and run [after the user accepts](HOLDOUT-CHECK.md#after-the-user-accepts).
4. **[Pass through the product](#before-a-person-accepts).**
5. **Human manual checklist** last, on the final reviewed and verified head.

When a review finding or a later check fails, return the specific failure to the implementer; when a holdout check or a pass along its scenario failed, [judge the failure](HOLDOUT-CHECK.md#judge-a-failure) first. After the fix, run cheap automated checks on the changed head, a fix review of each affected axis, and only the checks invalidated by the fix. After a manual failure is fixed, the human re-checks only the affected checklist items.

## Before a person accepts

**Before a person accepts a change, an agent has used the product through the surface its users see,** such as a browser, a command line, or an API, because a journey that breaks between tested parts shows at the first use. After the reviews, an agent that wrote neither the code nor its checks makes this pass, even when the plan forgot it, along the scenarios, or the acceptance criteria without them, and any accepted prototype. An end-to-end check that passed on the same head through the same surface already covers its journey, unless the code's author wrote it. A change that users cannot notice needs no pass. A ticket that merges into a specification integration branch leaves it to the Specification, and Standalone `implement` to its caller.

**What did not run is named before the decision.** When no environment can run the pass, the handoff still happens and says so. Before you merge into the Base Branch, name again every check and pass that was due before the merge and did not run, and merge only once the user explicitly skips them; a merge permission given earlier does not count. A check that can run only after the merge needs no skip.

## Correction rounds

A **correction round** is one fix and the checks and fix reviews that follow it. Allow two rounds for the same finding, failing check, or behavior, counted together across reviews, checks, and separate corrections. When a third would be needed, or each fix raises a new finding, the loop is not converging: nobody has thought that behavior through as a whole. Before code changes again, list its states with the expected result of each, and take the list, the open findings, the attempted fixes, and the implementer's and reviewer's positions to the user who leads the delivery, with a recommendation: accept a finding as Advisory follow-up, direct a specific fix, or change the approach.

## Authority identity

Authority is identified by content, not location. Identify each governing source and effective Resolution by its permanent reference and the content revision or fingerprint that the Context Pack records for it, together with the profile and permanent root. Add accepted human directions and the revisions of repository instructions, canonical context, and ADRs a result used. Use the identities the pack supplies; do not compute your own, because a fingerprint taken over a different extent of the source silently disagrees with every other record.

When the pack supplies no content identity for a source, say so in the record. Reusing a result across a reacquisition then requires comparing the governing bodies directly, or refreshing the result.

A different Context Pack path or acquisition time changes nothing. Routing, claim state, and lifecycle records are not requirements. Check new or edited comments for accepted decisions or actionable feedback before setting them aside.

## Merged results

A confirmed merge keeps its exact source revision and its provider-confirmed result revision as history. Squash and rebase change commit IDs without changing validated content: show that the result matches the combination that was validated and reviewed. When that relationship cannot be shown, a human decides.

Merges across repositories are not atomic. A merged repository stays merged: its revisions remain available for read-only checks and reviews, and it is never re-implemented, republished, or merged again. Completing a bundle by changing merged code needs an explicit human-approved follow-up; a project's instructions may give that approval in advance.
