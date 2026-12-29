# Implementation contract

These records describe executable work. Planning writes them into tickets, a coordinator narrows them into assignments, and implementers and reviewers consume them. Module, Interface, and Seam follow the [module vocabulary](../codebase-design/MODULE-VOCABULARY.md).

## Repository Reference

A Repository Reference makes one repository resolvable. It contains the Repository ID, remote, and Base Branch. The Repository ID is the repository's portable identity; a local path never identifies it. A reference grants no write authority.

A repository without a Code Host binding still has these fields: its Repository ID is the repository name from its `origin` remote, or its directory name when it has no remote, and its Base Branch is the branch the user names, or otherwise the remote's default branch.

## Repository Scope

A Repository Scope entry authorizes writes to exactly one referenced Repository ID and produces one Repository Delivery. It records:

- the required repository-owned outcome;
- the applicable repository-local Settled Seams; and
- the repository-owned Validation Obligations.

Every executable delivery artifact has a non-empty Repository Scope drawn from its Repository References. Read-only context, validation, and decision sources stay references outside the scope. A required canonical documentation change in Git places its owning repository in scope, as a documentation-only Repository Delivery when no code changes there. A canonical update on a Document Host places no repository in scope; it is written outside every Repository Delivery.

## Repository Delivery

A Repository Delivery is one repository's authorized unit of work, from a fixed base to an attributable exact head with its repository-owned validation evidence.

- The **Target Branch** is the existing remote branch selected for the delivery. It supplies the launch commit and receives the Review Proposal. It defaults to the Base Branch; selecting another branch changes neither the Repository Reference nor the scope.
- The **launch commit** is the exact commit where execution began. It never changes.
- The **Fixed Review Base** is the exact commit that bounds the delivery diff. It starts as the launch commit and advances only when the target is synchronized into the delivery, which makes review evidence for the earlier bounds stale.
- The **Execution Worktree** is the isolated writable Git worktree assigned to the delivery across its attempts. It persists until explicit cleanup. Its path is host state; the Repository Scope entry, not the worktree, grants write authority.
- A **Repository Store** is the validated checkout that supplies Git storage for worktrees. Preparation may fetch into it and register worktrees. Its checked-out branch, index, files, remotes, hooks, and configuration stay as they were, and it is never a delivery workspace.

## Authority input

Authority input names the authority that governs an assignment or review. For Work Tracker-backed work it is the entry path of one accepted `Complete` Context Pack; consume it through [Context reading](CONTEXT-READING.md). Otherwise it is the supplied specification or user direction. The path locates the snapshot; the requirements are identified by their content.

## Settled Seam

A Settled Seam is an accepted caller-visible Interface contract at a Seam. Execution preserves it unless authoritative input explicitly changes it. It records:

- owning module and Repository ID;
- providers and consumers by Repository ID;
- caller-visible and test-visible interface;
- location;
- status: `new`, `changed`, or `unchanged`;
- observable behavior;
- selected repository-native test approach;
- nearest prior art; and
- each applicable Validation Obligation.

A cross-repository seam uses the same record with providers or consumers in different repositories. Its Validation Obligations stay with the seam.

## Validation Obligation

A Validation Obligation is an authority-backed behavior claim that one named owner must prove with reproducible evidence. It records the behavior to prove, its owner, affected Repository Deliveries, Validation Source, prerequisites, method, scenario, expected result, and required evidence. A cross-repository obligation uses the same record.

When an obligation proves acceptance criteria, it names their source and criterion identifiers. The reference supplements the behavior claim, scenario, and expected result; it does not replace them. Only a scenario kept in a document that people maintain is linked instead of repeated, together with its expected result. The automated test then names the same reference, and work that changes the behavior updates both.

An end-to-end check runs in the nearest environment that can prove the behavior. Its prerequisites also name what has to be real there, such as the database or an external service, and say when the only such environment exists after the merge into the Base Branch. Read [holdout check](HOLDOUT-CHECK.md) when your ticket or assignment marks an obligation `holdout` or says that a holdout check exists, or when you plan a new or changed one and the work has several tickets under a Specification or is one ticket whose check lives in a repository of its own.

When the behavior depends on a nondeterministic component, such as an LLM provider, the obligation also records:

- the exact model or deployment;
- the number of runs;
- the pass criterion, such as 3 of 3, or at least 2 of 3 with no critical failure; and
- the failure artifacts every failed run keeps: request trace, raw reply, and parsed result.

An obligation missing any required field is incomplete. Return it to its planning owner or the user before implementation; execution does not choose the values.

A **Validation Source** is the exact repository revision or identified external harness or environment used to produce the evidence. An unchanged repository may be a read-only Validation Source. Creating or changing its validation entrypoint, assertions, or setup requires a Repository Scope entry for that repository.
