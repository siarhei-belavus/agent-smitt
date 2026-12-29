# Evidence

Evidence is a validation or review result bound to the exact inputs it was produced from. It stays valid while every one of those inputs is unchanged. When an input changes, refresh the results that depend on it and keep the rest.

## Dependencies

Record each result's dependencies with the result, not in a separate registry.

| Result | Depends on |
| --- | --- |
| Repository validation | The repository's exact head. |
| Standards review | The exact head, its Fixed Review Base, the governing authority, and the standards sources applied. |
| Cross-repository validation | Every influencing delivery head, each repository-backed Validation Source at its exact commit, and the meaning of its Validation Obligation. |
| Spec review | The complete head set and review bases under review, the validation evidence it read, and the governing authority. |

A review of uncommitted work also depends on its Worktree snapshot ID.

## What a change invalidates

- A changed delivery head invalidates that repository's validation and Standards review, every cross-repository result it influences, and the Spec review.
- A changed Fixed Review Base invalidates the affected Standards review and the Spec review. Synchronizing a target into a delivery also changes its head.
- A changed Validation Source commit invalidates the cross-repository results that used it and the Spec review.
- Changed governing authority invalidates the reviews that depend on it, and validation only where an obligation's meaning changed.
- Target advancement alone changes merge readiness. It is neither a new delivery head nor proof of integration.
- A **fix review** reviews only a fix's diff, from the previously reviewed head to the changed head, against the same Fixed Review Base, the same authority, and the earlier result of that axis with its findings and dispositions. It refreshes that axis's result for the changed head, so a fix needs neither a whole-delivery Standards review nor a whole-bundle Spec review. When the base or the authority changed, or the earlier result is no longer valid, review the complete diff instead.
- A correction-level Standards review covers only that correction's diff. At batch close, Spec review over the batch replaces the pre-batch Spec result invalidated by the batch, and Standards review covers every commit in the batch not already covered by a valid Standards review.

When a dependency cannot be established, refresh the result instead of assuming it still holds. A refresh never erases implementation, publication, or a confirmed merge.

## Verification order

Order verification by cost so defects are caught before expensive harnesses run:

1. **Cheap automated checks** before review: focused and unit tests, linting, typechecking, and fast builds, so every review starts from a working result.
2. **Independent review** (`code-review`): Standards and Spec review catch design, standards, and requirement defects before slow verification runs. Drop a preliminary Spec pass when a full Spec review follows soon after.
3. **Expensive automated checks** after review passes: browser automation, computer use, end-to-end suites on a stand, slow full-repository suites, and live-model runs. A check whose obligation names an environment that exists only after the merge into the Base Branch does not hold the merge: it is reviewed and merged with the product, and the handoff lists its run as pending. A later failure is judged like any other, and its fix follows [merged results](#merged-results).
4. **Human manual checklist** last, on the final reviewed and verified head.

When a review finding or a later check fails, return the specific failure to the implementer; when a holdout check failed, [judge the failure](HOLDOUT-CHECK.md#judge-a-failure) first. After the fix, run cheap automated checks on the changed head, a fix review of each affected axis, and only the checks invalidated by the fix. After a manual failure is fixed, the human re-checks only the affected checklist items.

## Correction rounds

A **correction round** is one fix and the checks and fix reviews that follow it. Allow two rounds per delivery for the same review or check. When a third would be needed because a Blocking finding or failure persists, or each fix raises a new one, the loop is not converging: another round mostly spends review without settling the disagreement. Stop correcting and take the open findings, the attempted fixes, and the implementer's and reviewer's positions to the user who leads the delivery, with a recommendation: accept a finding as Advisory follow-up, direct a specific fix, or change the approach.

## Authority identity

Authority is identified by content, not location. Identify each governing source and effective Resolution by its permanent reference and the content revision or fingerprint that the Context Pack records for it, together with the profile and permanent root. Add accepted human directions and the revisions of repository instructions, canonical context, and ADRs a result used. Use the identities the pack supplies; do not compute your own, because a fingerprint taken over a different extent of the source silently disagrees with every other record.

When the pack supplies no content identity for a source, say so in the record. Reusing a result across a reacquisition then requires comparing the governing bodies directly, or refreshing the result.

A different Context Pack path or acquisition time changes nothing. Routing, claim state, and lifecycle records are not requirements. Check new or edited comments for accepted decisions or actionable feedback before setting them aside, because an unchanged old source set cannot show that no governing decision was added.

## Merged results

A confirmed merge keeps its exact source revision and its provider-confirmed result revision as history. Later target advancement does not reopen it. Squash and rebase change commit IDs without changing validated content: show that the result matches the combination that was validated and reviewed. When that relationship cannot be shown, a human decides.

Merges across repositories are not atomic. A merged repository stays merged: its revisions remain available for read-only checks and reviews, and it is never re-implemented, republished, or merged again. Completing a bundle by changing merged code needs an explicit human-approved follow-up; a project's instructions may give that approval in advance.

## Mechanical comparison

Comparing recorded dependencies with current observations is mechanical once you have established the complete dependency set. The optional delivery validator that `deliver-ticket` bundles can do that comparison; its `consistent` report replaces neither scope and completeness checks nor review.
