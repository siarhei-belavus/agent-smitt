# Corrections after a handoff

Corrections are code changes that follow the handoff of a [final delivery](LIFECYCLE-ARTIFACTS.md): changes the human asks for, actionable feedback on its final proposals, and product defects that a check after the merge found. A correction should cost about as much as the change itself. The ticket or Specification must still be open: once it is closed, a change is a new ticket.

Corrections run in a **batch**. The first one after a handoff opens it, and later ones join it. Only the human closes it, by saying that it is done or by asking to mark the proposals ready, to hand over, or to merge. An open batch shows as a final proposal back in draft, or as commits after the head that the last handoff recorded.

A ticket keeps `ready-for-human` during a batch and stays unclaimed, because it is not in a queue. Its handoff stands in for the claim, and no Resume Gate or Resumption Record is needed.

Work that changes no delivered code, such as questions, audits, or environment maintenance, opens no batch, needs no Context Pack, and returns no proposal to draft; handle it directly.

Below, the **source** is the text that [changes first](ARTIFACT-MODEL.md#the-source-changes-first): the Specification, or the ticket without one.

## Resume cheaply

Read only what the next correction needs. The latest handoff gives the branches and proposals, and Git the heads and the open batch. Acquire the Context Pack of the source for the first Regular correction, or at the latest for the batch review, and reuse it until the source changes. A Small correction needs none, and a correction of a Specification needs no ticket packs.

Find each repository's worktree at its [deterministic path](../deliver-ticket/EXECUTION-PREPARATION.md#worktree-location), under the key of the Specification or the ticket, and verify its branch and head against the published branch. Commits on top of the published head are earlier corrections from this batch: keep them. Unknown uncommitted changes are preserved and reported, not discarded. When the worktree is missing, recreate it from the published branch. When the published branch is ahead, somebody else changed it: fast-forward a clean worktree to it. When both have commits of their own, keep both and ask the human.

## Establish correction authority

Read the human's request and any actionable feedback on the final proposals, including resolved or superseded dispositions needed to interpret it. Feedback identifies requested changes; it does not override accepted requirements. Ask the human only when the intent is ambiguous, or when feedback from someone else conflicts with accepted requirements.

A change the human asks for is approved by that request. When it changes accepted behavior or a Settled Seam, edit the source first, with a criterion and its verification for new behavior, and the scenario and any living source in the same step. Then give the implementer the seam as changed, so the change is its assignment rather than a contradiction. Writes stay within the repositories that the tickets of the delivery authorized. Additional writable repositories, or requirements changed by anyone but the human, need explicit human approval, recorded in the source, and a fresh Context Pack where authority changed.

A still-open final proposal keeps its branch. One that is already merged stays as it is, and the correction gets a follow-up proposal on a new branch from the current target. The human's own request for the change, or an approval that the project gave in advance, covers it; otherwise agree it with the human first; unaffected merged repositories stay as they are.

## Make each correction

When the source has or owes a holdout check, read [holdout check](HOLDOUT-CHECK.md) before any correction. It overrides the rules below on who makes even a Small change, what the code author is told, who fixes a defect that the check found, and how a changed check is reviewed.

When earlier corrections already fixed the same behavior, this one is its next [correction round](EVIDENCE.md#correction-rounds); look for them in Git. At the limit, list the states of that behavior for the human before changing code.

Before a batch first changes a repository whose final proposal is marked ready, return that proposal to draft so nobody merges a half-finished batch; closing the batch marks it ready again.

Judge the [size](EVIDENCE.md#size) of each correction before starting it.

- **Small:** make it yourself in the worktree and commit.
- **Regular:** any other change within the goal of the source, also when it replaces or adds a criterion. Continue the Implementation Agent of each affected repository, or start one, with `implement`. Give it the human's request in their words or the feedback by permanent reference, the worktree, branch, and current head as Fixed Review Base, the applicable Settled Seams and Validation Obligations, and the Context Pack when accepted behavior or a seam is involved. When an observed defect prompted the correction, include the failing scenario, its verification environment, and the expected result; a committed regression case follows [Suite shape](../codebase-design/TEST-SURFACE.md#suite-shape). Review the result at once, because a defect it leaves costs further corrections: run `code-review` in **Both** mode over that correction's diff, against the request and the source as amended by it, and correct Blocking findings as [verification order](EVIDENCE.md#verification-order) says, until none remains.
- **Larger than a correction:** a new capability outside the goal of the source, a broad refactor or dependency migration, or an additional writable repository. Offer to make it a delivery ticket, which the user prepares with `to-tickets`, instead of folding it into the batch. Ask once as a question, not a hard stop; if the human chooses to keep it in-branch, record the changed authority in the source and make it as a Regular correction.

One writer works in a repository's worktree at a time. When independent corrections in one repository justify parallel writers, give each a temporary branch and worktree at a pinned base and integrate their results through one owner.

Say in the commit message what was asked and which behavior changed. Make sure whatever running build or preview the human is inspecting reflects the committed change before handing back. Publish the branch when the human wants to see the change on its proposal; publishing does not mark a proposal ready. When a failed check and not the human opened the batch, publish the correction as a draft and tell the human that it waits for their word.

## Close the batch

The close takes its facts from Git, not from memory, so that it catches whatever was skipped or lost on the way.

1. In every repository of the delivery, fetch and check the worktree against its published branch as above. List the commits since the head that the last handoff recorded, or since the base of a follow-up branch that no handoff names yet, without those that came in from the target. All of them are the batch. Compare every change of behavior among them with the source, the scenarios, and any living source: write it there when the human asked for it, and ask about it when no request explains it, neither in the conversation, the feedback, nor quoted in the commit. Have the author of each affected holdout check that runs before the merge update it.
2. Follow [verification order](EVIDENCE.md#verification-order) on the current heads, with `code-review` in **Both** mode, the Context Pack as authority, and no holdout checks. With several Regular corrections, review the complete batch. Otherwise review only the range of commits that no review has covered, which may include a reviewed one between them, and nothing when there are none. Correct Blocking findings and failed checks with a fix review each; such a fix does not call for a new review of the batch. Run every expensive check and Validation Obligation that the batch invalidated or an earlier correction deferred, and make the [pass through the product](EVIDENCE.md#before-a-person-accepts) once, for the scenarios that the corrections affect.
3. Publish each changed branch and update its open proposal, or create the follow-up proposal, with the current review and check results. On a request to merge, continue below. Otherwise finish the handoff step of your skill.

**Complete when:** every commit of the batch is reviewed on both axes, and several Regular corrections also together; every correction has an attributable disposition; each change of behavior is in the text of the source, and in its scenario and living source or proposed to the person who writes them; every check and the pass passed or is named as not run; and the updated proposals are published, with the handoff step complete unless a merge follows.

## Merge on request

The final proposals are merged by the human, or by you when the human asks for it and the binding offers a merge. The request is the permission. First close an open batch up to its published proposals. Then repeat the checks of your skill's handoff step and [name what did not run](EVIDENCE.md#before-a-person-accepts). When the binding offers no merge, or the human does not skip a check that is still due, finish the handoff step instead and say why. Otherwise follow [merge and verify](../deliver-ticket/AUTOMATIC-MERGE.md#merge-and-verify), and after the confirmed merge run [reintegrate](../reintegrate/SKILL.reference.md) when a Document Host update is owed. Refresh the handoff with the permission, the merge, and what the human skipped.

When the human closes a batch, asks to merge, or has merged, start or continue the [checks that wait for it](HOLDOUT-CHECK.md#after-the-user-accepts).
