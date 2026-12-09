---
name: code-review
description: Review fixed Repository Targets. Use when the user asks to review a branch, PR, committed delivery, or worktree; asks for a multi-repository Delivery Bundle review; or asks for Standards-only or Spec-only review.
---

Review committed or worktree changes since fixed points, without modifying the reviewed repositories or external collaboration state. An explicit direction from the user, such as a narrower scope or a skipped axis, outranks this skill's defaults.

This skill has two readers. Decide which one you are before reading further.

- **Reviewer.** Your assignment makes you the Standards or Spec reviewer of supplied targets. Read your role file, [Standards reviewer](STANDARDS-REVIEWER.md) or [Spec reviewer](SPEC-REVIEWER.md), perform that review yourself, and return your result. The rest of this file is for the caller.
- **Caller.** A user asked for a review, or a delivery workflow told you to run one. You pin the targets, start the reviewers, and aggregate their results as described below.

A review runs in a fresh context because a reviewer that has seen the author's reasoning tends to follow it. The caller therefore starts each selected reviewer as a fresh agent, without the caller's conversation, and does not perform a selected axis itself. When the host cannot start a fresh context, review in place and state in the result that the review was not independent.

## Targets

A **Fixed point** is the caller-selected revision that anchors the review bounds. A **Repository Target** is one repository's immutable review input, pinned to a Fixed point and an exact Review head or WIP snapshot. Accept one or more targets; each records:

- Repository ID and repository or worktree path;
- Fixed point and Review head as an exact commit SHA;
- authoritative sources and the Authority input for the authority under review;
- Settled Seams and test approaches relevant to the target;
- repository validation evidence bound to the Review head and the delivery's acceptance scenarios with their mapped tests or Validation Obligations, when supplied; and
- for an explicit WIP review, the Worktree snapshot ID of the captured uncommitted content.

The [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md) defines these records. For Work Tracker-backed authority, the Authority input is the entry path of an accepted Context Pack: reuse a supplied one or acquire it through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md), and pass it unchanged to every reviewer. Otherwise the Authority input is the supplied local specification or current user direction, with no invented pack.

In the single-repository form the user may supply only a fixed point: use the current repository and resolve the current `HEAD` as the Review head. When that worktree is dirty and the user selected neither committed nor WIP review, disclose the dirty state and ask whether those changes are in scope.

Select one mode: **Standards only**, **Spec only**, or **Both**, the standalone default. Review only the selected axes.

## 1. Pin every target

Resolve each Fixed point and Review head once in its repository. Compute `git merge-base <fixed-point> <review-head>` once and record the returned SHA as the target's **Comparison base**; freshness checks reuse it instead of recomputing from moving refs. For a committed review, use `<fixed-point>...<review-head>` and record `git log <comparison-base>..<review-head> --oneline`.

For an explicit worktree review, follow [WIP review capture](WIP-REVIEW.md) before starting reviewers and again before reporting.

Confirm that every target resolves and has a non-empty change set. A bad ref or an empty target fails here; a branch tip or later `HEAD` never stands in for the captured Review head.

## 2. Identify authority and seams

Use the Authority input and sources supplied with the targets. Without them, find non-Work-Tracker authority in this order: a local specification or resolved decision the user supplied; a matching file under `docs/`, `specs/`, or `.scratch/`; and otherwise the intent stated in the user's request, the PR or MR description, and the commit messages, which the Spec reviewer then checks the change against. Report which source the Spec axis used. Ask the user only when none of these states an intent. An issue reference in a commit message is a provenance clue and triggers no provider lookup.

Start from the supplied seam records, or, when none are supplied, from the interfaces the diff adds or changes. Check each against current authority. Explicit current user direction, specifications, and resolved decisions outrank earlier sources and existing public interfaces. A source conflict is a Spec finding. A seam no source settles is marked unsettled; reviewers assess its shape against the `codebase-design` baseline without choosing a design.

**Complete when:** every target has one accepted Authority input, and every seam is settled, explicitly conflicting, or marked unsettled.

## 3. Start the reviewers

Start each reviewer, including every repeat review, as a fresh agent, or review in place under the fallback above. Give it the path of its role file and readable references to its inputs; it does not need this file.

- **Standards:** one reviewer per selected Repository Target, with [Standards reviewer](STANDARDS-REVIEWER.md). Supply the captured target, commit list, seam context, Authority input, and validation claims. The reviewer discovers the repository's standards and chooses its own design reading.
- **Spec:** one reviewer over the complete selected target set, with [Spec reviewer](SPEC-REVIEWER.md). Supply all captured targets and diffs, Authority inputs, authoritative sources, Settled Seams, and repository and cross-repository validation evidence. Say so when expensive Validation Obligations are scheduled after review under [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order) and have no evidence yet.

Refer to repository rules by path instead of restating them in the assignment; a paraphrase can drift from the rule. For a WIP target, include the snapshot ID and the immutable materialized diff with its digest. For a repeat review after a fix, run a [fix review](references/bundled/federated-workflow/EVIDENCE.md#what-a-change-invalidates) when its conditions hold: supply the earlier result with its findings and dispositions and the fix's diff from the previously reviewed head. Otherwise supply the earlier findings with the complete diff.

Run reviewers concurrently where capacity permits. When the Spec axis has no source after the user confirms none exists, skip that reviewer and report `no spec available`.

**Complete when:** every reviewer returned one full-pass result whose Coverage receipt leaves no changed file, Settled Seam, or supplied validation claim unaccounted for.

## 4. Aggregate without merging axes

Report each selected axis separately and keep the reviewers' findings, labels, and order as returned. Use one section per repository for Standards, `## Standards — <Repository ID>`, and one whole-bundle section for Spec, `## Spec — selected targets`. Include each result's Coverage receipt and the governing sources the reviewer used. End with Blocking and Advisory counts and the highest-severity finding of each result.

Report findings and evidence only: this skill publishes no branch, creates or updates no Review Proposal, and changes no Work Tracker state.

## Evidence freshness

Check freshness before starting reviewers and again before reporting. Every finding and pass result is bound to the captured Review heads, review bounds, authority, and, for WIP, the Worktree snapshot ID. [Evidence](references/bundled/federated-workflow/EVIDENCE.md) defines what a change invalidates. A relocated or reacquired pack with equivalent authority preserves results; when equivalence cannot be shown, refresh the affected review against a new fixed target.
