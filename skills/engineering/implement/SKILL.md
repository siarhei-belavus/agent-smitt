---
name: implement
description: "Implement repository deliveries from authoritative specs or tickets. Use for standalone implementation and for one repository assigned by a delivery coordinator."
---

Implement the work described by the user in the authoritative spec or tickets. An explicit direction from the user outranks this skill's defaults and procedures. When a specification or ticket supplies the authority, first read the [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md), which defines the delivery records named below.

## Resolve the assignment

Classify the assignment before any Context Assembly or checkout change.

- When the user authorizes one or more writable Repository Deliveries directly, read [Standalone assignments](STANDALONE.md).
- When a coordinator assigns exactly one repository, for a ticket, a correction, or a check, read [Coordinator narrowing](COORDINATOR-NARROWED.md).

Every writable Repository Delivery supplies or resolves:

- Repository ID and Repository Reference;
- writable checkout or Execution Worktree and its branch;
- exact launch commit or Fixed Review Base;
- repository-specific required outcome;
- authoritative sources and repository instructions;
- complete Settled Seam records and their test approaches; and
- repository-owned Validation Obligations, if any, and the repository sources that define validation commands.

Authority comes from the assignment, not from inference. Read-only context and validation repositories stay outside writable scope. Conflicting authority, a worktree that disagrees with the assignment, or a required change to approved scope, acceptance behavior, or a Settled Seam is a **Material contradiction**: keep safe work and return the conflicting sources. A fact that is merely missing is a question for whoever gave the assignment; a standalone assignment asks it as [Standalone assignments](STANDALONE.md) describes.

## Prepare each delivery

Check that the writable path belongs to the Repository Reference and that its starting revision agrees with the supplied launch commit or Fixed Review Base. Read that repository's instructions and resolve its validation commands from the supplied sources. One repository's instructions are never authority for another.

Work from the prepared contract as written and open its indexed sources when a decision needs them; re-auditing its planning is not part of implementation. Before each implementation decision about domain behavior, read the applicable canonical context, ADRs, and nearest relevant prior art. When the repository has `docs/agents/domain.md`, find them through [Domain Orientation](references/bundled/federated-workflow/DOMAIN-ORIENTATION.md#consult-relevant-documents).

Use only the authorized isolated writable checkout. Classify existing changes against the assignment, keep unrelated content, and return a blocker when it cannot be isolated without changing user work.

## Implement through TDD

Treat each task as an increment to the application's accumulated invariants. Before removing or weakening behavior whose purpose is unclear, find the invariant it protects in surrounding code, tests, and commit history. Proceed when an accepted decision authorizes the change or evidence establishes an implementation error within scope. Otherwise keep the behavior and escalate with the evidence and the concrete tradeoff. Satisfying the new requirement alone does not justify erasing an existing invariant.

Before the first slice, list the acceptance scenarios that prove every acceptance criterion in scope:

- the normal case;
- each named exception; and
- each mixed case where one call combines inputs with different outcomes, such as found and not-found items in one request.

Map every scenario to the test that will prove it, new or existing, or to a Validation Obligation. Several scenarios of one rule can share one table-driven case set.

Work in vertical slices through the Settled Seams: one failing check, then only the code that passes it. A failing check is not always a new test. Extend the case that already proves the rule until it fails, and add a case only for a rule no case proves yet. Before returning, shape the touched suites as [Test surface](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape) says. Run focused tests and typechecking as you go. After each coherent green iteration, commit focused changes to the delivery's branch; a commit contains changes from one repository only.

**Complete when:** every authorized outcome is implemented in committed green slices, except for checks that the ticket says stay red, classified unchanged, or represented by an exact blocker or Material contradiction.

## Validate the exact result

Ad hoc validation is welcome. Keep one-off validation code, runners, and their configuration out of the committed delivery; a check that belongs in the MR or PR is written as a regular test under the repository's conventions.

Establish a **Clean delivery state** before final validation: every assignment-owned change is committed and the worktree is clean. Validation from a dirty worktree is not attributable to `HEAD`, so isolate unrelated or uncommitted content safely or return a blocker with the exact status.

Run the repository's cheap automated validation (focused and unit tests, lint, typecheck, fast builds) and fast repository-owned obligations, so review starts from a working result. When a coordinator owns the review, record expensive checks, such as browser automation, stand end-to-end, slow full-repository suites, and live-model runs, as deferred to it. Record every command, outcome, and relevant limitation against the exact commit it validated. For each changed test file, record whether it ran and its passed, failed, and skipped counts. A test skipped for a missing environment variable or prerequisite is unverified: record the missing prerequisite as a limitation. Name the CI job that runs each new suite, or record its absence as a limitation for review and handoff. Resolve the exact local `HEAD` and the clean-worktree status after validation; a changed head or worktree makes the earlier evidence stale and requires a refresh.

Return one **Repository Delivery result** for each writable entry with:

- Repository ID, Repository Reference, writable path, and branch;
- Fixed Review Base and exact local `HEAD`;
- changed, unchanged, or blocked outcome;
- Clean delivery state;
- focused commits;
- acceptance scenarios with their mapped tests or Validation Obligations;
- repository validation commands, outcomes, per-test-file counts, and limitations; and
- remaining blockers or Material contradiction details.
