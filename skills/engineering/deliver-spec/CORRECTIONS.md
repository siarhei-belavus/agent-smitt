# Specification corrections

Corrections are code changes that follow a final handoff: changes the human asks for and actionable feedback on the final proposals. A correction should cost about as much as the change itself. Corrections run in a **batch**. The first code correction after a handoff opens a batch, later corrections join it, and the batch closes when the human says it is done or asks for the final proposals to be marked ready. Regular corrections get a fresh Standards-only review per correction so serious defects are caught early; full ordered validation, Spec review of the batch, and Standards review of not-yet-reviewed commits run once at batch close.

Work that changes no delivered code, such as questions, audits, or environment maintenance, does not open a correction batch, require Decision Context, or return ready proposals to draft; handle it directly.

## Resume cheaply

Resume through [recovery](RECOVERY.md), but read only what the next correction needs. The latest specification checkpoint and the progress notes after it give the branches, heads, open proposals, and open batch. Acquire the Specification's Decision Context only when a correction touches acceptance behavior, a Settled Seam, or scope, and for the batch review; a correction does not need ticket packs.

Find each repository's specification worktree at its [deterministic path](SKILL.md#2-prepare-shared-branches-and-execution-contexts) and verify its branch and head against the published branch. Commits on top of the published head are earlier corrections from this batch: keep them. Unknown uncommitted changes are preserved and reported, not discarded. When the worktree is missing, recreate it from the published branch.

## Establish correction authority

Read the human's request and any actionable feedback on the final proposals, including resolved or superseded dispositions needed to interpret it. Feedback identifies requested changes; it does not override accepted requirements. Ask the human only when intent is ambiguous or conflicts with accepted requirements.

A change the human asks for is approved by that request. When it changes acceptance behavior or a Settled Seam, record it on the Specification before dispatch and give the implementer the seam as changed, so the change is its assignment rather than a contradiction. Writes stay within the repositories the agreed tickets authorized. Additional writable repositories or changed requirements need explicit human approval, recorded on the Specification, and a fresh Decision Context where authority changed. A still-open final proposal keeps its specification branch. For a final proposal that is already merged, agree a follow-up proposal with the human, unless the project approved it in advance, and prepare its branch from the current target; unaffected merged repositories stay as they are.

## Make each correction

When a ticket wrote a holdout check, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md) before any correction. It overrides the rules below on what the code author is told, who fixes a defect that the check found, and how a changed check is reviewed.

Size each correction before starting it by blast radius, not line count.

- **Small:** a localized change in one repository that leaves interfaces, contracts, Settled Seams, core acceptance criteria, persisted data, and dependencies unchanged, such as wording, configuration, visual polish, dead-code removal, or an evident local defect. The human may also call a correction small. Make it yourself in the specification worktree, run fast checks for the touched files (focused tests, lint, typecheck), and commit.
- **Regular:** any other in-scope correction, and any correction whose size is unclear. Start one Implementation Agent per affected repository with Standalone `implement`. Give it the request or feedback by permanent reference or the progress note that records it, the specification worktree, branch, and current head as Fixed Review Base, the applicable Settled Seams and Validation Obligations, and the Decision Context path when acceptance behavior or a seam is involved. When an observed defect prompted the correction, include the failing scenario, its verification environment, and the expected result; a committed regression case follows [Suite shape](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape). Tell it that you review the result; the agent returns a head validated with cheap automated checks without running a review of its own. Then run a fresh **Standards-only** review (`code-review`) over that correction's diff (from the pre-correction head to the new head), fix any Blocking findings with refreshed cheap checks, and run a Standards fix review until no Blocking finding remains, within the [correction-round limit](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds); a loop that reaches it goes to the human.
- **Larger than a correction:** when a request introduces new scope, such as a new capability or acceptance criterion, a reversed specification decision, a broad refactor or dependency migration, or an additional writable repository, offer to turn it into a delivery ticket (amending the Specification and running `deliver-ticket`) instead of folding it into the batch. Ask once as a question, not a hard stop; if the human chooses to keep it in-branch, record the changed authority on the Specification and execute it as a Regular correction.

One writer works in a repository's specification worktree at a time. When independent corrections in one repository justify parallel writers, give each a temporary branch and worktree at a pinned base and integrate their results into the specification branch through one owner.

Before a batch first changes a repository whose final proposal is marked ready, return that proposal to draft so nobody merges a half-finished batch; closing the batch marks it ready again.

After each correction, append a progress note to the Specification with the request, the repository, the new head, the checks that ran, and any Standards review result. Make sure whatever running build or preview the human is inspecting reflects the committed change before handing back. Publish the specification branch when the human wants to see the change on its proposal; publishing does not mark a proposal ready.

## Close the batch

When the human closes the batch or asks for the final proposals to be marked ready, follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order):

1. Confirm cheap automated checks pass on every changed head.
2. Run `code-review` as its caller with the Specification's Decision Context as authority: **Spec** over the complete batch (each changed repository from its pre-batch head to its current head, without holdout checks), and **Standards** only for commits in the batch not yet covered by a valid Standards review (such as Small corrections or fixes made after an earlier review). Under [evidence](references/bundled/federated-workflow/EVIDENCE.md), this batch review replaces the pre-batch results invalidated by the batch. Treat Blocking findings as Regular corrections, refreshing cheap checks and running Standards and Spec fix reviews.
3. Run expensive automated checks: full repository validation suites deferred earlier, browser automation, computer use, stand end-to-end checks, and every cross-repository Validation Obligation invalidated by the batch (with Validation Agents as in step 4 of `deliver-spec`). If a check fails, fix it, refresh cheap checks, run Standards and Spec fix reviews, and rerun only the checks invalidated by the fix.
4. Run any planned human manual checklist last, on the final reviewed and verified head; if a manual item fails, fix it, run fix reviews and the invalidated automated checks, and have the human re-check only the affected items.
5. Follow step 5 of `deliver-spec` to publish the heads to the same open proposals or the agreed follow-up proposals, mark verified proposals ready, reconcile the Document Host updates the Specification or its tickets owe, which [canonical updates](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#canonical-updates) defer to this point, and record the closed batch in a specification checkpoint.

**Complete when:** every correction in the batch has an attributable disposition, the batch passed its ordered validation and review, each Document Host update the Specification or its tickets owe has the result [canonical updates](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#canonical-updates) set for this handoff (written and recorded, nothing written at this handoff, or a Document Host action), and the updated proposals and remaining human actions are recorded on the Specification.
