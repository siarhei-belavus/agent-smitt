# Execution preparation

## Repository Store

Bind each Repository Reference the delivery needs to one validated Repository Store. Reuse a matching current checkout, supplied checkout, known worktree, execution-host checkout, or nearby store. Otherwise prepare a checkout from the reference's declared remote at an execution-host location. A candidate matches when its Repository ID, remote, Git and worktree identity, and repository-local Code Host binding agree. Folder proximity proves neither relevance nor identity, and there is no repository registry or broad filesystem scan to consult. Record an inferred or newly prepared binding by its portable repository identity and validation evidence.

## Worktree location

A provenance-verified existing Execution Worktree stays assigned to its Repository Delivery wherever it lives. Choose a location only for a new worktree.

Use an absolute destination supplied by the execution host. Otherwise resolve one persistent root from the first of these that is set and non-empty:

1. `AGENT_WORKTREES_ROOT`;
2. `XDG_STATE_HOME`, as `$XDG_STATE_HOME/agent-worktrees`;
3. `HOME`, as `$HOME/.local/state/agent-worktrees`.

The selected variable must hold an absolute path. A relative value, or a missing `HOME` when it is the one needed, is an [Environment Preparation Blocker](HUMAN-BOUNDARY.md), not a reason to fall through to the next option.

Create the worktree at `<root>/<ticket-origin-key>/<ticket-key>/<repository-key>` and reuse that path across Execution Attempts; an attempt ID never enters it. Each key is `<slug>-<digest>` of its portable identity or canonical reference. The slug is the lowercased source with every run of characters outside `a-z0-9` replaced by `-`, trimmed of leading and trailing `-`, capped at 48 characters, and `item` when empty. The digest is the first 12 hexadecimal characters of the source's SHA-256.

## Before mutating a repository

Check the delivery's preparation prerequisites: its Repository Store and remote, the selected Target Branch's existence and access, destination availability, known branch conflicts, worktree provenance, and immediate bootstrap requirements. Surface a known prohibition that prevents the requested delivery at once.

Prepare independent deliveries as their prerequisites become available. Resolve a read-only context source before the implementation decision that needs it, and resolve and bootstrap a validation-only source before its validation. Future environment readiness is not a prerequisite for unrelated implementation.

A destination that holds unrelated content, an accidental branch collision, or unknown dirty or untracked state is preserved and goes to the human boundary. Do not pick a replacement location. Concurrent preparation relies on Git's own locking: retry lock contention within the retry rule below, and leave every foreign lock, worktree registration, and checkout intact.

## Create or reuse the worktree

Fetching and registering a worktree may update a Repository Store's shared Git metadata. Everything else about the store stays as it was: its checked-out branch, index, tracked and untracked content, remotes, hooks, Git identity, and local and global Git configuration. The store is never switched, reset, cleaned, pruned, repaired, or used as a delivery workspace.

For a new Repository Delivery, fetch the selected Target Branch, record its exact tip as the launch commit and initial Fixed Review Base, create the unique delivery branch, and create one persistent Execution Worktree at the destination. A missing or inaccessible target goes to the human boundary; it is neither created nor replaced by the configured Base Branch.

Reuse an existing worktree only when its Repository Reference, selected target, delivery branch, launch commit, and current review base match provenance from the current context, an Execution Checkpoint, a handoff, a completed Human Response, or a Resumption Record. Unknown state is preserved for human reconciliation.

## Bootstrap

Bootstrap from the Execution Worktree. Follow, in order, the repository's agent instructions (`AGENTS.md` or `CLAUDE.md`), the scripts and documents they reference, and checked-in README, devcontainer, or CI guidance. Materialize an ignored or untracked input only when repository instructions require it and define a safe method. Secrets come from host facilities and never enter a durable artifact. External package caches may be shared; repository-local mutable outputs stay in their worktree.

## Validation sources

Resolve a validation-only source through the same Repository Store rules, read its validation instructions, and give it an isolated working state at its exact commit, outside Repository Scope and outside its store, so mutable validation output cannot pollute the store.

## When preparation fails

Diagnose the failure and apply documented remediation before retrying. An unchanged command gets at most two more attempts. A documented remediation that materially changes the environment starts one new series of attempts. When recovery still needs a human, keep every safely prepared delivery and enter the human boundary with an Execution Checkpoint and one Environment Preparation Blocker request. Cleanup, disk reclamation, destructive repair, worktree pruning, and lock deletion belong to the execution host or a human.
