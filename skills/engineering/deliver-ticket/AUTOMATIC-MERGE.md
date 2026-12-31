# Automatic merge

Use this branch only when the recorded Automatic merge permission is `allowed`.

## How a delivery merges

The Code Host binding and the kind of target decide the operation for each changed repository:

- **Provider merge.** The binding declares guarded automatic merge. A binding that forbids the Workflow Identity to accept or merge proposals offers none. Merge the delivery's Review Proposal through the binding's revision-safe operation.
- **Fast-forward publication.** The Target Branch is a specification integration branch: a branch that a `deliver-spec` coordinator created, recorded, and supplied to this ticket as its target. It is the source branch of the specification's own final Review Proposal, so advancing it with reviewed commits is publication, not acceptance of a proposal. When the binding offers no provider merge for it and does not prohibit publishing to it, which a binding that is silent about integration branches does not, publish the validated delivery head to the integration branch with an ordinary non-forced push, which the host accepts only as a fast-forward of the synchronized target. The confirmed result revision is that head.
- **Neither.** Automatic merge is unavailable. Step 3 of the delivery workflow records the permission as `disabled`, and the delivery ends in an ordinary human handoff.

A protected branch is never advanced by a direct push, and host protection that rejects a push is a human boundary, not an obstacle to work around.

## Prepare the current result

For every unmerged changed delivery, fetch and pin the current Target Branch tip. When it differs from the current Fixed Review Base, synchronize that tip into the delivery's isolated source branch, preserving concurrent work. Inspect both intents and resolve only conflicts whose result follows from accepted requirements. A semantic conflict that needs new authority stops at the [human boundary](HUMAN-BOUNDARY.md) with the unresolved state preserved.

Keep the original launch commit and record the synchronized target commit as the new Fixed Review Base. [Evidence](references/bundled/federated-workflow/EVIDENCE.md) decides what the synchronization invalidated: rerun that repository validation and resume [the delivery workflow](SKILL.md) at the earliest remaining step, so reviews and bundle validation are refreshed there before you continue here. Review the current target-to-source diff so unrelated target changes are not attributed to this ticket. Already merged deliveries stay as they are throughout.

**Complete when:** one current bundle has all required evidence and reviews for its recorded source revisions, review bases, and validation sources, with no unresolved blocker. Textual mergeability alone does not meet this criterion.

## Merge and verify

Honor the declared merge order; without one, process repositories in stable Repository ID order. For each repository:

1. Read the current claim, or after a handoff the matching handoff in its place, and the permission, requests, source revision, target tip, host checks, approvals, and blocking feedback. Anything stale returns to its earliest invalidated prerequisite. For a provider merge, mark the verified open proposal ready.
2. Append a progress note with the exact source and target pair, its proposal when one exists, and this merge as the next permissible operation, so a lost response can be reconciled.
3. Submit the verified source and target pair through the operation selected above. A provider merge uses the repository's selected strategy and the binding's verified guard or hold mechanism; a fast-forward publication is guarded by the host rejecting any non-fast-forward push. Every prerequisite from the preparation above, including Standards, Bundle Spec, an owed pass through the product, and applicable manual evidence, must already pass, except what the user explicitly skipped. If a queue changes the combination, hold it and repeat preparation and that readiness check before permitting the merge. A guarantee the binding cannot provide goes to the human boundary.
4. [Reconcile the outcome](#reconcile-the-outcome). A confirmed non-merge returns to preparation for an authorized retry. Move to the next repository only after a confirmed merge.
5. Append a progress note with the confirmed result before the next repository.

A target that moves before a guarded merge returns to preparation and evidence refresh. When that needs a new head for a ticket already handed off, the user's request resumes the delivery through the [Resume Gate](RECOVERY.md#resume-gate) as its completed Human Response.

**Complete when:** every changed delivery has a provider-confirmed merge into its selected target, with recorded source and result revisions and applicable evidence. Unchanged deliveries need no merge. An unresolved operation enters the human boundary instead of the final handoff.

## Reconcile the outcome

Read the provider's current state for the recorded proposal and operation. A queued operation, timeout, or lost response stays unconfirmed until the provider establishes its outcome. After bounded diagnosis of a persistent unknown or failed state, enter the human boundary with the operation reference and remaining work preserved. Looking up an outcome grants no permission to submit another operation.

For a confirmed merge, verify that its source and target match the recorded pair and obtain the exact result revision. For merge, squash, or rebase alike, show that the resulting tree matches the combination whose validation and reviews passed before the merge. Retrieval after the merge verifies that evidence; it never supplies a missing pre-merge check or review. A discrepancy goes to the human boundary, and a merge that already happened is preserved.

Merges across repositories are not atomic. A merged repository stays merged: its revisions remain available for read-only checks and reviews, and it is never re-implemented, republished, or merged again. Completing a bundle by changing merged code needs an explicit human-approved follow-up; a project's instructions may give that approval in advance.

**Complete when:** the operation is confirmed merged with its revisions and evidence, or confirmed not merged with no pending operation. Only the latter may return to preparation for a separately authorized retry. An indeterminate outcome stays at the human boundary.
