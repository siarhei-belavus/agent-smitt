# Human boundary

The delivery stops here when it needs something only a human can supply: planned human verification, a fail-closed stop, or one of these named conditions.

- An **Environment Preparation Blocker** is a preparation failure that still needs human action after bounded recovery without destructive repair.
- A **Specification Contradiction** is conflicting or missing authority that execution cannot resolve, including a Material contradiction returned by an Implementation Agent.
- A **Material Design Opportunity** is an evidence-backed alternative that would reopen a settled decision. Record the settled decision and the choice the human must make. The cost of a behavior rule is not one by itself: build the rule as written and name a much cheaper version in the handoff.
- A **Non-converging Review** is a correction loop that reached the [correction-round limit](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds). Record the open findings or failures, the attempted fixes, both positions, and your recommendation.

Automatic merge permission never waives this boundary or a planned manual check.

Before writing a request, a response, or a checkpoint, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md) and [requests to people](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md).

## Ask in the session first

A human is reachable in this session when a person started this activation in the current conversation, or when a coordinator started it and relays your questions to that person. Nobody is reachable when the activation was started by a scheduler, a CI job, or another unattended host, including any host the repository describes in `docs/agents/execution-host.md`, or when the invocation says that no one is watching. In that case go straight to the durable boundary below.

When a human is reachable, ask there before ending the attempt: state the obstacle, the options, and your recommendation. Record the question in a progress note as the Human Action Request, continue independent safe work, and when nothing else remains, end your turn with the question. Record the answer as its Human Response and continue with the same claim; no routing change and no Resumption Record are needed.

If the session ends before the answer arrives and no durable response was posted, the resumed activation re-asks the question (reusing the active request) when a human is reachable, or takes the durable boundary below when nobody is reachable. The answer to the re-asked question is the single Human Response that completes the request and unblocks continuation.

Use the durable boundary below when nobody is reachable, when the human asks to pause or passes the question to its owner, or when the session will end before the answer arrives.

## Settle delegated work

Pause affected and dependent work. Independent children may finish their authorized work while you keep the claim. Collect each child's result, or stop the child and prove its termination through [execution host liveness](references/bundled/federated-workflow/EXECUTION-HOST.md#liveness-and-termination), and record its last attributable result.

A child that is still running, or whose termination is unknown, is an unresolved owner. Record its execution reference, scope, and the reconciliation needed in the checkpoint and request, keep the claim, and report the unresolved ownership. The claim is released only after every child is verified complete or terminated.

## Preserve the work

Publish each recoverable changed head when that is authorized and safe. A confirmed unmerged delivery with no pending merge operation gets its single draft Review Proposal created or updated to the recorded Target Branch before the boundary, unless it will merge by fast-forward publication, where its published delivery branch is enough; when publication is blocked, record the exact limitation. Record local-only work as local-only, never as a Published Delivery Head.

Confirmed merged proposals keep their source and result revisions; leave their draft state alone and do not republish or reuse them for corrections. While a merge is queued or uncertain, only read and record its operation until the outcome is established: no draft-state change, new head, or resubmission.

Keep every worktree and provider artifact, including unrelated valid work. Contradictory state is resolved by human reconciliation, not destructive repair.

## Record the request

Create or refresh one [Execution Checkpoint](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#execution-checkpoint) that keeps the execution choices and each repository's merge state, including repositories that already merged. Reuse the active [Human Action Request](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md#human-action-request) when it already asks for the required action, and create one only when none is active. State the exact obstacle, the evidence, the affected authority and deliveries, the required human action, and the next permissible step.

Planned human verification uses the complete request contract. When its response cannot decide the declared result after bounded diagnosis, complete and supersede that request, create one linked escalation that states the exact missing evidence and keeps the response as observed, and stay at this boundary. Inference never turns an undecided result into pass, fail, `continue`, or `replan`.

## Release

Once every child is settled, read the final checkpoint and request back, transition the open ticket to exactly `ready-for-human`, release the Workflow Identity claim, verify that the ticket is unassigned, and end the Execution Attempt. A claim this activation did not acquire or adopt stays as it is: record the request, set the routing to `ready-for-human` so the ticket reaches a human, and leave the assignment unchanged.

**Complete when:** all dispatched children are terminal, one current checkpoint and exactly one active request are durable, safe work is preserved, and the ticket is open, unassigned, and exactly `ready-for-human`, or, for a claim this activation did not acquire or adopt, the ticket is `ready-for-human` with its assignment unchanged. Unknown child termination leaves an explicit ownership blocker, not a completed boundary.
