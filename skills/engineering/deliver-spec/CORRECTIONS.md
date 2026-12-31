# Specification corrections

Corrections are code changes that follow a final handoff: changes the human asks for and actionable feedback on the final proposals. A correction should cost about as much as the change itself. Corrections run in a **batch**. The first code correction after a handoff opens a batch, later corrections join it, and the batch closes when the human says it is done, or asks to mark the final proposals ready, to hand over, or to merge. Each Regular correction is reviewed at once, because a defect it leaves costs further corrections; the complete batch is reviewed and validated once, at its close.

Work that changes no delivered code, such as questions, audits, or environment maintenance, does not open a correction batch, require Decision Context, or return ready proposals to draft; handle it directly.

## Resume cheaply

Resume through [recovery](RECOVERY.md), but read only what the next correction needs. The latest specification checkpoint and the progress notes after it give the branches, heads, open proposals, and open batch. Acquire the Specification's Decision Context for the first Regular correction, or at the latest for the batch review, and reuse it until the Specification changes. A Small correction needs none, and no correction needs ticket packs.

Find each repository's specification worktree at its [deterministic path](SKILL.md#2-prepare-shared-branches-and-execution-contexts) and verify its branch and head against the published branch. Commits on top of the published head are earlier corrections from this batch: keep them. Unknown uncommitted changes are preserved and reported, not discarded. When the worktree is missing, recreate it from the published branch.

## Establish correction authority

Read the human's request and any actionable feedback on the final proposals, including resolved or superseded dispositions needed to interpret it. Feedback identifies requested changes; it does not override accepted requirements. Ask the human only when intent is ambiguous or conflicts with accepted requirements.

A change the human asks for is approved by that request. When it changes accepted behavior or a Settled Seam, [the source changes first](references/bundled/federated-workflow/ARTIFACT-MODEL.md#the-source-changes-first): edit the text of the Specification, with a criterion and its verification for new behavior, and the scenario. Then give the implementer the seam as changed, so the change is its assignment rather than a contradiction. Writes stay within the repositories the agreed tickets authorized. Additional writable repositories, or requirements changed by anyone but the human, need explicit human approval, recorded on the Specification, and a fresh Decision Context where authority changed. A still-open final proposal keeps its specification branch. For a final proposal that is already merged, agree a follow-up proposal with the human, unless the project approved it in advance, and prepare its branch from the current target; unaffected merged repositories stay as they are.

## Make each correction

When the Specification has or owes a holdout check, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md) before any correction. It overrides the rules below on what the code author is told, who fixes a defect that the check found, and how a changed check is reviewed.

When earlier corrections already fixed the same behavior, this one is its next [correction round](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds); look for them in the progress notes and in Git. At the limit, list the states of that behavior for the human before changing code.

Before a batch first changes a repository whose final proposal is marked ready, return that proposal to draft so nobody merges a half-finished batch; closing the batch marks it ready again.

Size each correction before starting it by blast radius, not line count.

- **Small:** a localized change in one repository that leaves interfaces, contracts, Settled Seams, core acceptance criteria, persisted data, and dependencies unchanged, such as wording, configuration, visual polish, dead-code removal, or an evident local defect. The human may also call a correction small. Make it yourself in the specification worktree, run fast checks for the touched files (focused tests, lint, typecheck), and commit.
- **Regular:** any other change within the goal of the Specification, also when it replaces or adds a criterion, and any correction whose size is unclear. Start one Implementation Agent per affected repository with Standalone `implement`. Give it the request or feedback by permanent reference or the progress note that records it, the specification worktree, branch, and current head as Fixed Review Base, the applicable Settled Seams and Validation Obligations, and the Decision Context path when accepted behavior or a seam is involved. When an observed defect prompted the correction, include the failing scenario, its verification environment, and the expected result; a committed regression case follows [Suite shape](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape). Tell it that you review the result; the agent returns a head validated with cheap automated checks without running a review of its own. Then run `code-review` in **Both** mode over that correction's diff. Its Spec authority is the request as recorded, plus the Specification as amended by it. Correct Blocking findings as [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order) says, until none remains.
- **Larger than a correction:** when a request brings a new capability outside the goal of the Specification, a broad refactor or dependency migration, or an additional writable repository, offer to turn it into a delivery ticket (amending the Specification and running `deliver-ticket`) instead of folding it into the batch. Ask once as a question, not a hard stop; if the human chooses to keep it in-branch, record the changed authority on the Specification and execute it as a Regular correction.

One writer works in a repository's specification worktree at a time. When independent corrections in one repository justify parallel writers, give each a temporary branch and worktree at a pinned base and integrate their results into the specification branch through one owner.

After each correction, append a progress note to the Specification with the request, the behavior it changed, the repository, the new head, and the checks and reviews that ran. Make sure whatever running build or preview the human is inspecting reflects the committed change before handing back. Publish the specification branch when the human wants to see the change on its proposal; publishing does not mark a proposal ready.

## Close the batch

The close takes its facts from Git, not from the notes or from memory, so that it catches whatever was skipped or lost on the way.

1. In every repository of the Specification, list the commits since the head that the last handoff recorded. All of them are the batch, with or without a note. Bring the Specification and the scenarios up to date with every change of behavior among them, and have the author of each affected holdout check that runs before the merge update it.
2. Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order) on the current heads. Run `code-review` as its caller in **Both** mode over the complete batch, with the Decision Context as authority and without the holdout checks. Treat Blocking findings and failed checks as Regular corrections. Run every expensive check and Validation Obligation that the batch invalidated or that an earlier correction deferred, and make the [pass through the product](references/bundled/federated-workflow/EVIDENCE.md#before-a-person-accepts) once, for the scenarios that the corrections affect.
3. Follow [step 5 of `deliver-spec`](SKILL.md#5-publish-the-final-human-handoff), with the same open proposals or the agreed follow-up proposals, and record the closed batch in a specification checkpoint. A request to merge continues with [merge on request](#merge-on-request).

**Complete when:** every commit since the last handoff is covered by one review of the complete batch on both axes, every correction has an attributable disposition, each change of behavior is in the text of the Specification and its scenario, every check and the pass passed or is named as not run, and step 5 is complete for the updated proposals.

## Merge on request

The final proposals are merged by the human, or by you when the human asks for it and the binding allows it. Before you merge, close the open batch, or without one repeat the checks of [step 5](SKILL.md#5-publish-the-final-human-handoff), and [name what did not run](references/bundled/federated-workflow/EVIDENCE.md#before-a-person-accepts). Then follow [merge and verify](references/bundled/deliver-ticket/AUTOMATIC-MERGE.md#merge-and-verify), with the request as the permission, and after the confirmed merge run [reintegrate](references/bundled/reintegrate/SKILL.reference.md) when a Document Host update is owed. When the human closes a batch, asks to merge, or has merged, start or continue the [checks that wait for it](references/bundled/federated-workflow/HOLDOUT-CHECK.md#after-the-user-accepts).
