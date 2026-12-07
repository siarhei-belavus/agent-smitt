# Specification corrections

Corrections are the work that follows a final handoff: changes the human asks for and actionable feedback on the final proposals. A correction should cost about as much as the change itself. Corrections run in a **batch**. The first request after a handoff opens a batch, later requests join it, and the batch closes when the human says it is done or asks for the final proposals to be marked ready. Review and full validation run once per batch, not once per correction.

## Resume cheaply

Resume through [recovery](RECOVERY.md), but read only what the next correction needs. The latest specification checkpoint and the progress notes after it give the branches, heads, open proposals, and open batch. Acquire the Specification's Decision Context only when a correction touches acceptance behavior, a Settled Seam, or scope, and for the batch review; a correction does not need ticket packs.

Find each repository's specification worktree at its [deterministic path](SKILL.md#2-prepare-shared-branches-and-execution-contexts) and verify its branch and head against the published branch. Commits on top of the published head are earlier corrections from this batch: keep them. Unknown uncommitted changes are preserved and reported, not discarded. When the worktree is missing, recreate it from the published branch.

## Establish correction authority

Read the human's request and any actionable feedback on the final proposals, including resolved or superseded dispositions needed to interpret it. Feedback identifies requested changes; it does not override accepted requirements. Ask the human only when intent is ambiguous or conflicts with accepted requirements.

A change the human asks for is approved by that request. When it changes acceptance behavior or a Settled Seam, record it on the Specification before dispatch and give the implementer the seam as changed, so the change is its assignment rather than a contradiction. Writes stay within the repositories the agreed tickets authorized. Additional writable repositories or changed requirements need explicit human approval, recorded on the Specification, and a fresh Decision Context where authority changed. A still-open final proposal keeps its specification branch. For a final proposal that is already merged, agree a follow-up proposal with the human and prepare its branch from the current target; unaffected merged repositories stay as they are.

## Make each correction

Size each correction before starting it.

- **Small:** a change of a few lines in one repository that leaves interfaces, contracts, Settled Seams, acceptance behavior, persisted data, and dependencies unchanged, such as wording, a configuration value, styling, or an evident local defect. The human may also call a correction small. Make it yourself in the specification worktree, run the repository's checks for the touched files (focused tests, lint, typecheck), and commit.
- **Regular:** everything else, and any correction whose size is unclear. Start one Implementation Agent per affected repository with Standalone `implement`. Give it the request or feedback by permanent reference, the specification worktree, branch, and current head as Fixed Review Base, the applicable Settled Seams and Validation Obligations, and the Decision Context path when acceptance behavior or a seam is involved. When an observed defect prompted the correction, include the failing scenario, its verification environment, and the expected result; a committed regression case follows [Suite shape](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape). Tell it that you review the result; the agent returns a validated head without running a review of its own.

One writer works in a repository's specification worktree at a time. When independent corrections in one repository justify parallel writers, give each a temporary branch and worktree at a pinned base and integrate their results into the specification branch through one owner.

When the batch's first correction touches a final proposal that is marked ready, return that proposal to draft, so nobody merges a half-finished batch; closing the batch marks it ready again.

After each correction, append a progress note to the Specification with the request, the repository, the new head, and the checks that ran. Publish the specification branch when the human wants to see the change on its proposal; publishing does not mark a proposal ready.

## Close the batch

When the human closes the batch or asks for the final proposals to be marked ready:

1. Run full repository validation on every changed head yourself, and rerun the Validation Obligations and acceptance checks that the batch's changes invalidate under [evidence](references/bundled/federated-workflow/EVIDENCE.md), with Validation Agents for cross-repository obligations as in step 4 of `deliver-spec`.
2. Run `code-review` in **Both** mode as its caller, with each changed repository's head from before the batch as its fixed point, and with the Specification's Decision Context as authority. The Standards reviewers see the batch's changes, and the Spec reviewer checks them against the whole Specification.
3. Treat Blocking findings as regular corrections, then refresh only what their changed heads invalidate under the evidence contract: the corrected repository's validation and Standards review, the cross-repository obligations it influences, and the Spec review.
4. Follow step 5 of `deliver-spec` to publish the heads to the same open proposals or the agreed follow-up proposals, and record the closed batch in a specification checkpoint.

**Complete when:** every correction in the batch has an attributable disposition, the batch passed its validation and review, and the updated proposals and remaining human actions are recorded on the Specification.
