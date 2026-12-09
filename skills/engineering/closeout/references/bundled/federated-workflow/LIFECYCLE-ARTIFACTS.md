# Lifecycle records

Delivery state that must outlive a session is published to the Work Tracker coordination log as append-only records. A fresh context must be able to continue from these records and current provider state alone. Each record therefore carries canonical ticket references, permanent provider identifiers, exact revisions, and a stable record ID. A local path, a Context Pack path or payload, or a secret never enters a record: worktrees are identified by Repository Delivery, branch, base, exact Git state, and provenance, and authority by its [identity](EVIDENCE.md#authority-identity).

A **Delivery Bundle** is one ticket's complete delivery state: its Repository Deliveries, any Published Delivery Heads, Review Proposals, and lifecycle records, current validation and review evidence, and handoff state.

An **Execution Attempt** is one interval of delivery work between activation or resumption and the next durable completion or human boundary.

## Snapshots and progress notes

An **Execution Checkpoint** is a complete snapshot of the Delivery Bundle. Write one at the points where another context may have to take over: when execution choices are first resolved, at a human boundary or other interruption, and at the handoff.

A **progress note** records what changed since the latest checkpoint inside one Execution Attempt, with its own ID, the checkpoint it extends, and only the changed facts. Append one where the workflow names it: a verified claim with its execution reference and trigger so a live claim is never mistaken for a standing claim, a prepared delivery with its branch and launch commit, published heads and proposals with the gate results bound to them, a pending merge or publication operation, and a question asked in the session with its answer. A question and answer recorded this way are the Human Action Request and Human Response, and keep their IDs and status. The current state is the latest checkpoint plus the progress notes after it.

Write what applies. A group or field with nothing to report is omitted, and its absence means none; do not add statements about what was left out. A field that is expected and not yet established is recorded as pending, never as an invented value. Pending and absent fields grant no permission.

## Writing a record

Write each record as one comment: a human-readable opening followed by a `Recovery details` section. Both are parts of the same record.

- Open with a short title that states the result, the reason for stopping, or the next action, then a few short paragraphs with the emphasis its record type names below. Link proposals, requests, and evidence descriptively. Use a compact table when several repositories or results need comparison. Write for a reader who has not followed the work.
- Keep blockers, material limitations, and required human actions in the opening. For a required action, give its owner, how to respond, the completion criteria, and what the response enables.
- Put the remaining contract data in `Recovery details`, as labeled fields or tables grouped by delivery, evidence, and lifecycle relationships. Record types, IDs, full revisions, and evidence dependencies stay explicit there; a link label or shortened hash never replaces them. Collapse only this section, and only when the provider's disclosure format leaves it readable through the configured coordination-log operation.

Before publishing, check that the opening agrees with the recorded evidence and separates observed state from pending transitions. After publishing, read the comment back through the provider and verify its fields and relationships. A reader recovering from a record consumes all of it, and reuses an existing valid record whatever its formatting.

## Invariants

- Every record ID is unique, and every relationship resolves in both directions.
- Successors are appended; history stays, and the current record is identifiable.
- One current Execution Checkpoint has at most one active Human Action Request and one linked Human Response.
- Evidence names the inputs it depends on, as [evidence](EVIDENCE.md#dependencies) defines. A mismatch with current state is stale evidence.
- Runtime termination evidence names the provider record, the [execution reference](EXECUTION-HOST.md#capabilities) and its scope when available, the checkpoint, and the observed outcome. A runtime reference supports liveness diagnosis only; it establishes neither a claim nor recovery authority.

## Execution Checkpoint

Open with where work stopped, why, what was verified and preserved, and what permits the next step. After partial success the snapshot still covers every repository.

| Group | Contents |
| --- | --- |
| Identity and authority | Checkpoint and ticket references, Execution Attempt ID, trigger, authority identity, and human decisions accepted during the attempt with their source. |
| Execution choices | Target Branch per writable Repository ID, configured Base Branch, Automatic merge permission as `allowed` or `disabled`, and the instruction or response authorizing them. |
| Repository state | Each delivery's launch commit, current Fixed Review Base, source branch, exact Published Delivery Head, Review Proposal, preserved worktree state, and outcome. |
| Merge state | Only when automatic merge is allowed or a merge exists. Per repository: unattempted, pending or unconfirmed, failed, or confirmed merged; the exact source and observed-target pair, with its proposal when one exists; the operation reference when available. A confirmed merge also records its selected target, provider merge reference, original source, exact result revision, and applicable evidence. |
| Evidence | Exact Validation Source commits; repository, Standards, cross-repository, and Spec results with their dependencies; preserved, invalidated, and pending evidence. |
| Continuation | Affected and preserved deliveries, the active request ID, local-only exclusions, the runtime execution reference and scope when available, limitations, and the next permissible step with its prerequisites. |
| Workflow friction | Problems with the workflow itself that cost the attempt work or forced a workaround, each with its evidence: contradictory or missing instructions, a tool that failed without an error, unavailable access or credentials, an environment that broke. Include those the delegated agents reported. Product defects belong to the delivery, not here. |

Workflow friction is read by retrospectives and pack checkups to find harness problems that transcripts hide, so record it in boundary and handoff checkpoints as it occurred. Record the authority identity in the first checkpoint, whenever it changes, and in every boundary and handoff checkpoint so a fresh context can verify freshness from that checkpoint alone. Ticket routing and claim state are read live when needed and are not snapshotted. When ticket authority or option resolution is incomplete, keep the supplied option instructions and mark their resolution pending.

A **handoff** is the final Execution Checkpoint. Its opening separates proposals ready for human review and merge from confirmed merged results, links the proposals, lists beside them the Document Host documents written as planned content with their permanent references and versions, summarizes verification, and lists the remaining human actions in their required order: merge, reintegration, rollout, acceptance, and closeout. Reintegration is listed when the merge of these proposals makes a canonical update on a Document Host effective and reintegration has not run since, or returned a conflict.

## Human Action Request

A durable request for one accountable human action. Open with the action and how to respond. Record the request ID, status (`active`, `completed`, or `superseded`), reason, checkpoint, ticket, accountable owner, required action, response location, completion criteria, and next routing transition. Complete or supersede the current request before activating a successor; a successor explains what the previous response left unresolved and records both IDs.

An escalation also records its trigger, observed evidence, affected decisions and deliveries, authoritative pointers, and the reconciliation required.

A planned verification also records prerequisites, reproducible steps, pass and fail criteria, and expected evidence, and keeps the complete procedure in the opening. Derive it from the applicable [acceptance criteria](PLANNING-ARTIFACTS.md#acceptance-criteria) and settled Validation Obligations, keeping source references and criterion identifiers. Carry the declared manual procedure and expected results into the request, add verified build and environment details where the method needs them, and link supplied QA cases. A missing prerequisite stays a visible limitation; it is not invented setup or changed acceptance behavior.

## Human Response

One durable reply from the accountable human. On an unattended host it arrives on the request's Work Tracker surface. In an interactive session the human may answer in the conversation; record that answer as the response, with its source, before acting on it. Its prose has no schema. Record its permanent provider ID, or for an answer in the conversation the ID of the progress note that records it, and the request it answers, reconcile it against the requested action and completion criteria, and record whether it completes, supersedes, or leaves the request indeterminate, with the authority and evidence it accepts.

## Resumption Plan

A human-produced or explicitly delegated execution-ready plan for `replan`. Open with the accepted plan, how it changes the remaining work, and what existing work and evidence it keeps or replaces. Record its ID, authority, source response, accepted intent, affected and preserved deliveries, treatment of checkpoint worktrees, heads, proposals, and evidence, next executable work, settled boundaries, and completion criteria.

## Resumption Record

The durable result of a successful Resume Gate, published and read back before the Execution Attempt it names. Open with the source authorizing resumption, where work restarts, what is reused, and which checks run again and why.

Record its ID, ticket, next Execution Attempt ID, the single response, feedback, or runtime source, `continue` or `replan`, checkpoint, plan when applicable, affected and preserved deliveries, previous and launch delivery heads and Validation Source commits, reused proposals, invalidated and preserved evidence, required refresh, next step, and limitations. Carry over the restored execution choices, current review bases, and per-repository merge states, including any explicit reconciliation of changed options. Verify the launch heads against provider state. A merge result never stands in for the required source.

## Reintegration result

The record each run of `reintegrate` appends to the coordination log of the ticket or Specification it ran for, so `closeout` and later runs can tell what is effective. Open with whether the delivery's canonical changes are now effective, still planned, or already current, the merges still missing, and any conflict returned to the human with the decision it needs.

Record its ID, the delivery reference and authority identity, each final Review Proposal with its merge state and, when merged, its source and result revisions, and for each document its permanent reference, the version read, the version written or `unchanged`, the result (`planned`, `effective`, or nothing written), every change beyond removing markers, and any conflict.
