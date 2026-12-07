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

When a dependency cannot be established, refresh the result instead of assuming it still holds. A refresh never erases implementation, publication, or a confirmed merge.

## Authority identity

Authority is identified by content, not location. Identify each governing source and effective Resolution by its permanent reference and the content revision or fingerprint that the Context Pack records for it, together with the profile and permanent root. Add accepted human directions and the revisions of repository instructions, canonical context, and ADRs a result used. Use the identities the pack supplies; do not compute your own, because a fingerprint taken over a different extent of the source silently disagrees with every other record.

When the pack supplies no content identity for a source, say so in the record. Reusing a result across a reacquisition then requires comparing the governing bodies directly, or refreshing the result.

A different Context Pack path or acquisition time changes nothing. Routing, claim state, and lifecycle records are not requirements. Check new or edited comments for accepted decisions or actionable feedback before setting them aside, because an unchanged old source set cannot show that no governing decision was added.

## Merged results

A confirmed merge keeps its exact source revision and its provider-confirmed result revision as history. Later target advancement does not reopen it. Squash and rebase change commit IDs without changing validated content: show that the result matches the combination that was validated and reviewed. When that relationship cannot be shown, a human decides.

Merges across repositories are not atomic. A merged repository stays merged: its revisions remain available for read-only checks and reviews, and it is never re-implemented, republished, or merged again. Completing a bundle by changing merged code needs an explicit human-approved follow-up.

## Mechanical comparison

Comparing recorded dependencies with current observations is mechanical once you have established the complete dependency set. The bundled [delivery validator](MECHANICAL-VALIDATION.md) can do that comparison. It is optional, and its `consistent` report replaces neither scope and completeness checks nor review. Open its guide only when you choose to use it.
