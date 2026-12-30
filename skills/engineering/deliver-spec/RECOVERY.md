# Specification recovery

## Specification checkpoint

Store checkpoints in the Specification's configured coordination log. With Local Markdown, declare an append-only coordination section or linked comment file on the Specification and keep it outside disposable worktrees. Write them as [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#writing-a-record): a human-readable opening, then recovery details, read back after publishing.

A specification checkpoint is an orchestration snapshot, not a ticket Execution Checkpoint. Append one when another context may have to take over: when the ticket set and branches are agreed, at a specification-level human boundary, and at the final handoff. In between, a short progress note records one change, such as a launch reference, a closed ticket, or a pending operation. Reuse an equivalent existing snapshot when nothing material changed, and reconcile an uncertain write before retrying it. Omit what does not apply and mark expected facts that are not yet established as pending.

| Group | Contents |
| --- | --- |
| Authority and ownership | Permanent Specification reference, checkpoint identity and predecessor, agreed ticket references, effective authority references and accepted changes, writable repository union, current coordinator execution reference, its scope, and ownership evidence. |
| Repositories | Repository References, specification branch and final target, immutable launch commits, current review bases and exact source heads, attributable adopted results, preserved worktree ownership, and confirmed merge source/result revisions. |
| Ticket execution | Ticket-to-execution references and their scopes, observed liveness, latest ticket checkpoint or human request references, confirmed completion and outstanding closeout or cleanup actions. Detailed delivery state remains in the ticket. |
| Overall result | Final proposals, Document Host documents written with their permanent references, versions, and planned or effective result, correction assignments and their feedback references, validation and review evidence with exact revision and authority dependencies, invalidated or pending evidence. |
| Continuation | Pending operations and their lookup references, next permissible actions and prerequisites, affected and independent work, open specification decisions and responses, retained resources and limitations. |

Authority and reusable results are recorded by their [identity](references/bundled/federated-workflow/EVIDENCE.md#authority-identity). Successors are appended without erasing history.

## Reconcile observed state

On resume, read the latest specification checkpoint plus the progress notes after it, with their linked active operations, requests, and ticket executions. Reconcile the observations required for the next action through the tracker, Code Host, and runtime before mutation. Read predecessors when a missing or contradictory link requires them. Acquire accepted authority through step 1 only when the continuation needs it; reporting an unchanged boundary or repairing a missing orchestration record does not require all ticket contexts. A checkpoint identifies what to inspect; it does not override current external evidence.

Establish whether an existing specification coordinator is still active before starting another writer. Observe or continue a live coordinator. Judge liveness through [execution host liveness](references/bundled/federated-workflow/EXECUTION-HOST.md#liveness-and-termination). When the human invokes this skill in a new conversation and the earlier coordinator was also a direct human invocation, that invocation confirms the earlier coordinator conversation has ended, unless a recorded execution reference shows a live coordinator. Otherwise, if liveness or ownership is indeterminate, preserve state and request reconciliation. Use confirmed termination and current external state to recover only missing orchestration actions. Ticket claim and recovery authority remain with `deliver-ticket`.

| Observed state | Authorized continuation |
| --- | --- |
| Branch or worktree already exists | Verify repository identity, ownership, branch, exact head, and recorded provenance. Reuse suitable state. Preserve unknown dirty work or a collision for reconciliation. Reconstruct a missing local worktree from the attributable published revision; a former local path is not required. |
| Completed ticket, including one merged to the final target before this run | Verify acceptance and source/result provenance and prove its outcome is represented in the specification result through Git or equivalent content evidence. Do not rerun or reopen it. Missing representation requires explicit integration reconciliation. |
| Active ticket on the selected specification target | Reuse its runtime reference and observe or continue it. An interrupted ticket resumes through `deliver-ticket`, which decides its next valid step. |
| Active ticket on another target, or conflicting execution choices | Pause affected scheduling and reconcile the live execution and intended result with the human. Any changed ticket choices go through its existing recovery gate. Do not start a replacement or silently retarget. |
| Ticket coordinator returned a Capability Blocker | Record the result; the ticket remains unclaimed and unchanged. Relaunch it under the [delegated-context rule](references/bundled/federated-workflow/EXECUTION-HOST.md#delegated-contexts). |
| Launch response lost or runtime liveness unknown | Look up the recorded launch intent through the execution host's references. Reuse the found execution. Retry only after proving no launch occurred or the earlier execution terminated and recovery permits it. An unavailable lookup requires a human boundary. |
| Ticket merge confirmed but handoff absent | Resume `deliver-ticket` for missing handoff effects. A merge does not itself authorize bypassing its Resume Gate. |
| Ticket handoff complete, closure pending | Apply the [closeout procedure](references/bundled/closeout/SKILL.reference.md) only after its completion conditions pass. Retain missing acceptance or deployment as a human boundary. |
| Tracker closure confirmed, cleanup or spec checkpoint absent | Preserve closure and dependent eligibility. Apply the [closeout procedure](references/bundled/closeout/SKILL.reference.md) for remaining safe ticket cleanup, retain specification resources, and record observed completion without duplicating records. |
| Final proposal or checkpoint response lost | Read actual proposal or coordination-log state before retry. Reuse the matching result, or perform only the proven missing authorized effect. |
| Some or all final proposals merged | Preserve exact source/result revisions and current open proposals. Start or continue each [check that waits for the merge](references/bundled/federated-workflow/HOLDOUT-CHECK.md#after-the-user-accepts) once the proposals it needs are merged. Correct only affected repositories through the correction branch; a historical target tip is not today's tip. |
| Repeated matching handoff or unchanged human boundary | Report the existing state and next human action without another launch, proposal, request, or equivalent checkpoint, unless the human asks for a [change](CORRECTIONS.md) or a [merge](SKILL.md#5-publish-the-final-human-handoff), or a check waits for the merge, as above. |

Confirm partial success per repository. No multi-repository operation is atomic; failure elsewhere authorizes neither rollback nor replay of a completed effect. Reconcile changed composition or requirements before affected mutation, preserving valid independent progress. Persist the reconciled snapshot and next action before resuming side effects.

**Complete when:** every pending action has an attributable observed state, no live or indeterminate writer will be duplicated, and only missing authorized effects remain scheduled through their owning skill.

## Evidence freshness

Refresh only what [evidence](references/bundled/federated-workflow/EVIDENCE.md) says a changed or unverifiable dependency affects. A changed final target or review bound also needs a renewed integration and readiness assessment. Reacquire a pack when the next action needs authority and no usable pack remains.

In the specification checkpoint, distinguish three groups: checks whose passing evidence still has valid dependencies; earlier passes that need a targeted rerun, with the reason; and checks that have yet to pass, each with why it failed or remains pending. Before reporting final readiness, check the full evidence set and the actual source, target, and head of every proposal again.
