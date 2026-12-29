---
name: implement
description: "Implement repository deliveries from authoritative specs or tickets. Use for standalone implementation and for one repository delivery narrowed by deliver-ticket."
---

Implement the work described by the user in the authoritative spec or tickets. An explicit direction from the user outranks this skill's defaults and procedures. The [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md) defines the delivery records named below; read it before resolving the assignment.

## Resolve the assignment

Classify the assignment before any Context Assembly or checkout change.

- When the user authorizes one or more writable Repository Deliveries directly, read [Standalone assignments](STANDALONE.md).
- When a coordinator supplies one complete narrowing assignment for exactly one Repository Scope entry, read [Coordinator narrowing](COORDINATOR-NARROWED.md).

Every writable Repository Delivery supplies or resolves:

- Repository ID and Repository Reference;
- writable checkout or Execution Worktree and its branch;
- exact launch commit or Fixed Review Base;
- repository-specific required outcome;
- authoritative sources and repository instructions;
- complete Settled Seam records and their test approaches; and
- repository-owned Validation Obligations, if any, and the repository sources that define validation commands.

Authority comes from the assignment, not from inference. Read-only context and validation repositories stay outside writable scope. Conflicting authority, a worktree that disagrees with the assignment, or a required change to approved scope, acceptance behavior, or a Settled Seam is a **Material contradiction**: keep safe work and return the conflicting sources. A fact that is merely missing is a question for whoever gave the assignment; a standalone assignment asks it as [Standalone assignments](STANDALONE.md) describes.

When the assignment writes a holdout check, or says that one exists, [Holdout check](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md#holdout-check) sets what you leave unopened and what you return.

**Complete when:** the assignment mode is explicit and its authority gate passed, with the writable scope, authority, and every required delivery field complete; or a Material contradiction or explicit authority stop was returned without repository mutation.

## Prepare each delivery

Check that the writable path belongs to the Repository Reference and that its starting revision agrees with the supplied launch commit or Fixed Review Base. Read that repository's instructions and resolve its validation commands from the supplied sources. One repository's instructions are never authority for another.

The assignment is the record of the delivery's identity, base, sources, seams, test approaches, and obligations. Add the resolved validation commands and any missing required fact to it before editing, instead of transcribing a second copy.

Work from the prepared contract as written and open its indexed sources when a decision needs them; re-auditing its planning is not part of implementation. Before each implementation decision about domain behavior, read the applicable canonical context, ADRs, and nearest relevant prior art. When the repository has `docs/agents/domain.md`, find them through [Domain Orientation](references/bundled/federated-workflow/DOMAIN-ORIENTATION.md#consult-relevant-documents).

Use only the authorized isolated writable checkout. Classify existing changes against the assignment, keep unrelated content, and return a blocker when it cannot be isolated without changing user work.

**Complete when:** the writable path, starting revision, repository instructions, authorized outcomes, seams, and validation approach permit the first implementation slice, and unrelated content is isolated or reported as a blocker. Required domain reading precedes the slice that depends on it.

## Implement through TDD

Treat each task as an increment to the application's accumulated invariants. Accepted task decisions authorize adding, changing, or removing specific invariants; the others stay in force. Before removing or weakening behavior whose purpose is unclear, investigate the invariant it protects through surrounding code, tests, and relevant commit history. Long-standing code warrants extra scrutiny, though age does not prove correctness. If the purpose stays unclear or conflicts with the task, keep the behavior and escalate with evidence and the concrete tradeoff. Proceed when an accepted decision authorizes the change or evidence establishes an implementation error within scope. Satisfying the new requirement alone does not justify erasing an existing invariant.

Before the first slice, list the acceptance scenarios that prove every acceptance criterion in scope:

- the normal case;
- each named exception; and
- each mixed case where one call combines inputs with different outcomes, such as found and not-found items in one request.

Map every scenario to the test that will prove it, new or existing, or to a Validation Obligation. Several scenarios of one rule can share one table-driven case set.

Work in vertical slices, following the [TDD loop](references/bundled/tdd/SKILL.reference.md) with the authoritative sources and the complete Settled Seam records. Run focused tests and typechecking as you go. After each coherent green iteration, commit focused changes to the delivery's branch; a commit contains changes from one repository only.

**Complete when:** every authorized outcome is implemented in committed green slices, classified unchanged, or represented by an exact blocker or Material contradiction.

## Validate the exact result

Ad hoc validation is welcome. Keep one-off validation code, runners, and their configuration out of the committed delivery; a check that belongs in the MR or PR is written as a regular test under the repository's conventions.

Establish a **Clean delivery state** before final validation: every assignment-owned change is committed and the worktree is clean. Validation from a dirty worktree is not attributable to `HEAD`, so isolate unrelated or uncommitted content safely or return a blocker with the exact status.

Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order): run the repository's cheap automated validation (focused and unit tests, lint, typecheck, fast builds) and fast repository-owned obligations so review starts from a working result. When a coordinator owns review and post-review expensive automated checks (such as browser automation, computer use, stand end-to-end, slow full-repository suites, or live-model runs), defer those expensive checks to that stage and record them as deferred. Record every command, outcome, and relevant limitation against the exact commit it validated. For each changed test file, record whether it ran and its passed, failed, and skipped counts. A test skipped for a missing environment variable or prerequisite is unverified: record the missing prerequisite as a limitation. Name the CI job that runs each new suite, or record its absence as a limitation for review and handoff. Resolve the exact local `HEAD` and the clean-worktree status after validation; a changed head or worktree makes the earlier evidence stale and requires a refresh.

Return one **Repository Delivery result** for each writable entry with:

- Repository ID, Repository Reference, writable path, and branch;
- Fixed Review Base and exact local `HEAD`;
- changed, unchanged, or blocked outcome;
- Clean delivery state;
- focused commits;
- acceptance scenarios with their mapped tests or Validation Obligations;
- repository validation commands, outcomes, per-test-file counts, and limitations; and
- remaining blockers or Material contradiction details.

**Complete when:** every authorized Repository Delivery satisfies its assignment's completion requirements and the requested result has been returned.
