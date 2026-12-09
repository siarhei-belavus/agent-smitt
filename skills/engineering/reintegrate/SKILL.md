---
name: reintegrate
description: Make a merged delivery's canonical changes effective on a Document Host.
disable-model-invocation: true
---

# Reintegrate

Reintegration is the merge for canonical sources that Git does not manage. Given a ticket or a Specification, it makes the delivery's canonical changes effective once the delivery is merged, whoever merged it and whether or not the delivery is closed.

`/reintegrate <ticket or Specification reference>`

It runs at three points: when a human invokes it after merging by hand, at any time, including before manual testing and long before closeout; when `deliver-ticket` or `deliver-spec` completes an allowed automatic merge into the Base Branch; and when `closeout` finds that it has not run. A project may also trigger it from its merge event.

It is repeatable: a second run finds nothing to change, and a run after the follow-up proposals of an amended delivery merge brings the page up to date. It closes no ticket and removes no branch or worktree. Every provider operation goes through the Ticket Origin Repository's bindings, under the read-before-deciding and read-back-after-writing rule in [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).

## 1. Resolve the delivery

Read the Ticket Origin Repository's instructions, its Work Tracker binding, and the Document Host bindings they index.

The delivery is the given ticket or Specification. A ticket whose Target Branches are specification integration branches becomes effective with its Specification's final proposals, so reintegrate that Specification instead and say so.

Reuse the caller's accepted pack for the same root when no known authority change has made it stale; otherwise acquire `Complete` Delivery Context for a ticket or Decision Context for a Specification through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Read the active artifact and the accepted decisions that apply, as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes. Its current accepted authority governs every write, including amendments accepted after the merge. Collect the canonical update routes the artifact names among its documentation obligations.

Resolve the delivery's final Review Proposals from its lifecycle records: the latest handoff of a ticket, or the latest Specification checkpoint, including agreed follow-up proposals. Read each proposal's current state through its repository's Code Host binding.

**Complete when:** the delivery, its accepted authority, its canonical update routes, and the current merge state of each final proposal are known; or an `Incomplete` or `Ambiguous` pack, or missing lifecycle records, are reported to the human with nothing written.

## 2. Reconcile

Take each canonical update route in turn. With no route, nothing remains to do.

- **In Git.** Nothing remains to do: the document changed on the delivery branch and merges with the code. Report that.
- **On a Document Host.** Reconcile each named section with the accepted authority, following [reconciliation](references/bundled/federated-workflow/PROVIDER-BINDINGS.md#reconciliation). While any final proposal is unmerged, the result stays planned: report which merges are missing. Once every final proposal is confirmed merged into the Base Branch, the result is effective.

Report every change made beyond removing markers. Return to the human only a conflict the accepted authority does not decide, such as a concurrent edit that contradicts it.

**Complete when:** every named section was read back at its recorded version as planned, effective, or unchanged, and each conflict left unwritten is reported with the decision it needs.

## 3. Record the result

Append a [Reintegration result](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#reintegration-result) to the coordination log of the ticket or Specification and read it back.

**Complete when:** the record is readable through the coordination log, and the human has the result: what became effective, what remains planned and which merges it waits for, and any conflict to decide.
