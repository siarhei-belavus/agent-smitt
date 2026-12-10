---
name: reintegrate
description: Make a merged delivery's canonical changes effective on a Document Host.
disable-model-invocation: true
---

# Reintegrate

Reconcile a delivery's canonical updates on a Document Host with its accepted authority, and make them effective once its final Review Proposals are merged into the Base Branch. Reintegration is the merge for canonical sources that Git does not manage; it works the same whoever merged and whether or not the delivery is closed.

`/reintegrate <ticket or Specification reference>`

It closes no ticket and removes no branch or worktree. Work Tracker and Document Host operations go through the bindings of the Ticket Origin Repository, and each Review Proposal is read through its own repository's Code Host binding, under the read-before-deciding and read-back-after-writing rule in [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).

## 1. Resolve the delivery

Read the Ticket Origin Repository's instructions, its Work Tracker binding, and the Document Host bindings they index.

The delivery is the given ticket or Specification. A ticket that merges into specification integration branches becomes effective with its Specification's final proposals, so reintegrate that Specification instead and say so.

Reuse the caller's accepted pack for the same root when no known authority change has made it stale; otherwise acquire `Complete` Delivery Context for a ticket or Decision Context for a Specification through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Read the active artifact and the accepted decisions that apply, as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes. Its current accepted authority governs every write, including amendments accepted after the merge. Collect the canonical update routes the artifact names among its documentation obligations; for a Specification, include those its tickets name.

Resolve the delivery's final Review Proposals, including agreed follow-up proposals, from the [current state](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#snapshots-and-progress-notes) of its lifecycle records, and read each proposal's current merge state.

**Complete when:** the delivery, its accepted authority, its canonical update routes, and the current merge state of each final proposal are known; or an `Incomplete` or `Ambiguous` pack, or a current state that names no final proposals, is reported to the human with nothing written.

## 2. Reconcile

Take each canonical update route in turn. With no route, nothing remains to do.

- **In Git.** Nothing remains to do: the document changed on the delivery branch and merges with the code. Report that.
- **On a Document Host.** Reconcile each named section with the accepted authority, following [reconciliation](references/bundled/federated-workflow/PROVIDER-BINDINGS.md#reconciliation). While any final proposal is unmerged, the result stays planned: report which merges are missing. Once every final proposal is confirmed merged into the Base Branch, the result is effective.

Report every change made beyond removing markers. Return to the human only a conflict the accepted authority does not decide, such as a concurrent edit that contradicts it, and any write the binding leaves to a person, each as a [Document Host action](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#canonical-updates).

**Complete when:** every route has a reported result: for Git, that nothing remains to do; for a Document Host, each named section read back at its recorded version as planned, effective, or unchanged, or handed to the human as a Document Host action, with a binding that declares no marker reported as not yet written while a final proposal is unmerged.

## 3. Record the result

Append a [Reintegration result](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#reintegration-result) to the coordination log of the ticket or Specification and read it back.

**Complete when:** the record is readable through the coordination log, and the human has the result: what became effective, what remains planned and which merges it waits for, and any Document Host action.
