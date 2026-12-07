# Human boundary

The delivery stops here when it needs something only a human can supply: planned human verification, a fail-closed stop, or one of these named conditions.

- An **Environment Preparation Blocker** is a preparation failure that still needs human action after bounded recovery without destructive repair.
- A **Specification Contradiction** is conflicting or missing authority that execution cannot resolve, including a Material contradiction returned by an Implementation Agent.
- A **Material Design Opportunity** is an evidence-backed alternative that would reopen a settled decision. Record the settled decision and the choice the human must make.

Automatic merge permission never waives this boundary or a planned manual check.

## Ask in the session first

When the human who can decide is reachable in this session, directly or through the coordinator that started you, ask there before ending the attempt. State the obstacle, the options, and your recommendation, and continue independent safe work while you wait. Record the question and the answer in a progress note as the Human Action Request and its Human Response. The attempt continues with its claim, so no routing change and no Resumption Record are needed.

Use the durable boundary below when no one can answer in the session, the human asks to pause, or the session will end before the answer arrives. Before writing a checkpoint or request, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md).

## Settle delegated work

Pause affected and dependent work. Independent children may finish their authorized work while you keep the claim. Collect each child's result, or stop the child and prove its termination through [execution host liveness](references/bundled/federated-workflow/EXECUTION-HOST.md#liveness-and-termination), and record its last attributable result.

A child that is still running, or whose termination is unknown, is an unresolved owner. Record its execution reference, scope, and the reconciliation needed in the checkpoint and request, keep the claim, and report the unresolved ownership. The claim is released only after every child is verified complete or terminated.

## Preserve the work

Publish each recoverable changed head when that is authorized and safe. A confirmed unmerged delivery with no pending merge operation gets its single draft Review Proposal created or updated to the recorded Target Branch before the boundary; when publication is blocked, record the exact limitation. Record local-only work as local-only, never as a Published Delivery Head.

Confirmed merged proposals keep their source and result revisions; leave their draft state alone and do not republish or reuse them for corrections. While a merge is queued or uncertain, only read and record its operation until the outcome is established: no draft-state change, new head, or resubmission.

Keep every worktree and provider artifact, including unrelated valid work. Contradictory state is resolved by human reconciliation, not destructive repair.

## Record the request

Create or refresh one [Execution Checkpoint](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#execution-checkpoint) that keeps the execution choices and each repository's merge state, including repositories that already merged. Reuse the active [Human Action Request](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#human-action-request) when it already asks for the required action, and create one only when none is active. State the exact obstacle, the evidence, the affected authority and deliveries, the required human action, and the next permissible step.

Planned human verification uses the complete request contract. When its response cannot decide the declared result after bounded diagnosis, read [Validation Indeterminacy](VALIDATION-INDETERMINACY.md).

## Release

Once every child is settled, read the final checkpoint and request back, transition the open ticket to exactly `ready-for-human`, release the Workflow Identity claim, verify that the ticket is unassigned, and end the Execution Attempt. A claim this activation did not acquire or adopt stays as it is: record the request and leave the ticket's assignment and routing unchanged.

**Complete when:** all dispatched children are terminal, one current checkpoint and exactly one active request are durable, safe work is preserved, and the ticket is open, unassigned, and exactly `ready-for-human`. Unknown child termination leaves an explicit ownership blocker, not a completed boundary.
