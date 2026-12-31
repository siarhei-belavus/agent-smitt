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

- A changed delivery head invalidates that repository's validation and Standards review, every cross-repository result it influences, and the Spec review. A commit that changes only wording, comments, or documentation and no behavior, or that follows an Advisory finding within the lines it names, invalidates only the validation.
- A changed Fixed Review Base invalidates the affected Standards review and the Spec review. Synchronizing a target into a delivery also changes its head.
- A changed Validation Source commit invalidates the cross-repository results that used it and the Spec review.
- Changed governing authority invalidates the reviews that depend on it, and validation only where an obligation's meaning changed.
- Target advancement alone changes merge readiness. It is neither a new delivery head nor proof of integration.
- A **fix review** reviews only a fix's diff, from the previously reviewed head to the changed head, against the same Fixed Review Base, the same authority, and the earlier results with their findings and dispositions. One reviewer covers every axis that reviewed the earlier head and refreshes those results for the changed head. When the base or the authority changed, or an earlier result is no longer valid, review the complete diff instead.

When a dependency cannot be established, refresh the result instead of assuming it still holds. A refresh never erases implementation, publication, or a confirmed merge.

## Verification order

**Nobody confirms their own work,** because an author who checks it repeats their own reading of the Specification. Order verification by cost so defects are caught before expensive harnesses run:

1. **Cheap automated checks:** focused and unit tests, linting, typechecking, and fast builds, so every review starts from a working result.
2. **Independent review** (`code-review`). **A review judges the behavior and the whole of what changed,** on both the Spec and the Standards axis, because many defects come from an earlier fix. Drop a preliminary Spec pass when a full Spec review follows soon after.
3. **Expensive automated checks** after review passes: browser automation, computer use, end-to-end suites on a stand, slow full-repository suites, and live-model runs. They use the access that the obligation or the project's instructions name. Access that fails is reported and not replaced, because another credential may prove another role.
4. **[Pass through the product](#before-a-person-accepts).**
5. **Manual checks,** the obligations that a person owns, last, on the final reviewed and verified head.

A check that can run only after the merge, by an agent or a person, holds neither the handoff nor the merge: the handoff names it, and `closeout` waits for it. An automated one is written [after the user accepts](HOLDOUT-CHECK.md#after-the-user-accepts).

When a review finds something Blocking or a later check fails, return the specific failure to the implementer; when a holdout check or a pass along its scenario failed, [judge the failure](HOLDOUT-CHECK.md#judge-a-failure) first. After the fix, run cheap automated checks on the changed head, one fix review, and only the checks invalidated by the fix. Advisory findings open no round: a fix may take them along, and the rest go into the handoff. After a failed manual check is fixed, the person repeats only the affected items.

## Size

Judge a change by blast radius, not line count. A **Small** change is localized in one repository and leaves interfaces, contracts, Settled Seams, accepted criteria, persisted data, and dependencies as they are, such as wording, configuration, visual polish, dead-code removal, or an evident local defect. The human may also call a change small. A change of unclear size is not Small.

Whoever holds the work makes a Small change directly, runs fast checks for the touched files (focused tests, lint, typecheck), and asks nothing about seams. One fresh agent reviews it on both axes and makes the [pass through the product](#before-a-person-accepts) when one is owed. The close of a batch takes the place of that review.

## Before a person accepts

**Before a person accepts a change, an agent has used the product through the surface its users see,** such as a browser, a command line, or an API, because a journey that breaks between tested parts shows at the first use. After the reviews, an agent that wrote neither the code nor its checks makes this pass, even when the plan forgot it, along the scenarios that planning wrote, or the acceptance criteria without them, and any accepted prototype. An end-to-end check that passed on the same head through the same surface already covers its journey, unless the code's author wrote it. A change that users cannot notice needs no pass. The pass belongs to the [final delivery](LIFECYCLE-ARTIFACTS.md), so an implementer leaves it to the coordinator.

**What did not run is named before the decision.** When no environment can run the pass, the handoff still happens and says so. Before you merge into the Base Branch, name again every check and pass that was due before the merge and did not run, and merge only once the user explicitly skips them; a merge permission given earlier does not count.

## Correction rounds

A **correction round** is one fix and the checks and fix review that follow it. An unchanged check may be repeated once without a fix, and a pass after a failure is reported with that failure. Allow two rounds for the same finding, failing check, or behavior, counted together across reviews, checks, and separate corrections. When a third would be needed, or each fix raises a new finding, the loop is not converging: nobody has thought that behavior through as a whole. Before code changes again, list its states with the expected result of each, and take the list, the open findings, the attempted fixes, and the implementer's and reviewer's positions to the user who leads the delivery, with a recommendation: accept a finding as Advisory follow-up, direct a specific fix, or change the approach.

## Authority identity

Authority is identified by content, not location. Identify each governing source and effective Resolution by its permanent reference and the content revision or fingerprint that the Context Pack records for it, together with the profile and permanent root. Add accepted human directions and the revisions of repository instructions, canonical context, and ADRs a result used. Use the identities the pack supplies; do not compute your own, because a fingerprint taken over a different extent of the source silently disagrees with every other record.

When the pack supplies no content identity for a source, say so in the record. Reusing a result across a reacquisition then requires comparing the governing bodies directly, or refreshing the result.

A different Context Pack path or acquisition time changes nothing. Routing, claim state, and lifecycle records are not requirements. Check new or edited comments for accepted decisions or actionable feedback before setting them aside.
