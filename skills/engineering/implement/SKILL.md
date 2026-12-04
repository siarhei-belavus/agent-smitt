---
name: implement
description: "Implement repository deliveries from authoritative specs or tickets. Use for standalone implementation and for one repository delivery narrowed by deliver-ticket."
---

Implement the work described by the user in the authoritative spec or tickets.

Read [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md) before resolving the assignment.

## Resolve the assignment

Classify the assignment before Context Assembly or checkout changes.

- When the user authorizes one or more writable Repository Deliveries directly, read [Standalone assignments](STANDALONE.md).
- When `deliver-ticket` supplies one complete narrowing assignment for exactly one Repository Scope entry, read [Coordinator narrowing](COORDINATOR-NARROWED.md).

Every writable Repository Delivery must supply or resolve:

- Repository ID and Repository Reference;
- writable checkout or Execution Worktree and its branch;
- exact launch commit or Fixed Review Base;
- repository-specific required outcome;
- authoritative sources and repository instructions;
- complete Settled Seam records and their test approaches;
- repository-owned Validation Obligations and the repository sources that define validation commands.

A Fixed Review Base is the exact starting commit against which a Repository Delivery is implemented and reviewed.

Read-only context and validation repositories remain outside writable scope. Missing authority, a worktree that disagrees with the assignment, or a required change to approved scope, acceptance behavior, or a Settled Seam is a **Material contradiction**. Preserve safe work and return the conflicting sources. Authority comes from the assignment, not inference.

**Complete when:** the assignment mode is explicit; the selected branch's authority gate passes; the writable scope, authority, and every required delivery field are complete; or a Material contradiction or explicit authority stop has been returned without repository mutation.

## Prepare each delivery

Validate that the writable path belongs to the Repository Reference and that its starting revision agrees with the supplied launch commit or Fixed Review Base. Read that repository's instructions and resolve its validation commands from the supplied sources. Before each implementation decision, perform configured Domain Orientation for the affected behavior and read the applicable canonical context, ADRs, and nearest relevant prior art. Use the prepared ticket's self-contained contract; follow indexed sources when that decision needs them. Do not repeat publication's planning audit or use one repository's instructions as authority for another.

Use the supplied assignment as the record of Repository ID, writable path, Fixed Review Base, authoritative sources, complete Settled Seams, test approaches, and Validation Obligations. Add resolved validation commands and any missing required facts before editing. Preserve the assignment rather than transcribing a second copy.

Use the authorized isolated writable checkout. Classify existing changes against the assignment. Preserve unrelated content and return a blocker when it cannot be isolated without changing user work.

**Complete when:** the writable path, starting revision, repository instructions, authorized outcomes, seams, and validation approach permit the first implementation slice, and unrelated content is either isolated or reported as a blocker. Required domain reading precedes the slice that depends on it.

## Implement through TDD

Treat each task as an increment to the application's accumulated invariants. Accepted task decisions authorize adding, changing, or removing specific invariants; existing ones otherwise remain in force. Before removing or weakening behavior whose purpose is unclear, investigate the invariant it protects through surrounding code, tests, and relevant commit history. Long-standing code warrants extra scrutiny, though age does not prove correctness. If its purpose remains unclear or conflicts with the task, preserve it and escalate with evidence and the concrete tradeoff. Proceed when an accepted decision authorizes the change or evidence establishes an implementation error within scope. Satisfying the new requirement alone does not justify erasing an existing invariant.

Before the first slice, list the acceptance scenarios that prove every acceptance criterion in scope:

- the normal case;
- each named exception;
- each mixed case where one call combines inputs with different outcomes, such as found and not-found items in one request.

Map every scenario to a planned test or a Validation Obligation.

Work in vertical slices. Use the `tdd` skill with the authoritative sources and complete Settled Seam records, including each seam's owning module, caller-visible interface, location, status, observable behavior, test approach, and nearest prior art.

Run focused tests and typechecking during the work. After each coherent green iteration, commit focused changes to that delivery's branch. Each commit contains changes from one repository only.

**Complete when:** every authorized outcome is implemented in committed green slices, classified unchanged, or represented by an exact blocker or Material contradiction.

## Validate the exact result

Ad hoc validation is allowed. Keep one-off validation code outside the committed delivery. If a check belongs in the MR or PR, implement it as a regular test following the repository's existing test conventions. Do not commit ad hoc runners or their supporting configuration and documentation.

Establish a **Clean delivery state** before final validation: every assignment-owned change is committed and the worktree is clean. Isolate unrelated or uncommitted content safely, or return a blocker with the exact status. Validation from a dirty worktree is not attributable to `HEAD`.

Run the full repository-owned validation suite after implementation. Record every command, outcome, and relevant limitation against the exact commit it validated. For each changed test file, record whether it ran and its passed, failed, and skipped counts. A test skipped for a missing environment variable or prerequisite is unverified; record the missing prerequisite as a limitation. Name the CI job that runs each new suite, or record its absence as a limitation for review and handoff. Resolve the Exact local HEAD and clean-worktree status after validation. A changed head or worktree makes prior validation evidence stale and requires a refresh.

Return one **Repository Delivery result** for each writable entry with:

- Repository ID, Repository Reference, writable path, and branch;
- Fixed Review Base and Exact local HEAD;
- changed, unchanged, or blocked outcome;
- Clean delivery state;
- focused commits;
- acceptance scenarios with their mapped tests or Validation Obligations;
- repository validation commands, outcomes, per-test-file counts, and limitations;
- remaining blockers or Material contradiction details.

**Complete when:** every authorized Repository Delivery satisfies its assignment's completion requirements and the requested result has been returned.
