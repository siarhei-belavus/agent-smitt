# Lifecycle records

Delivery state that must outlive a session is published to the Work Tracker coordination log as append-only records. A fresh context must be able to continue from these records and current provider state alone. Each record therefore carries canonical ticket references, permanent provider identifiers, exact revisions, and a stable record ID. A local path, a Context Pack path or payload, a secret, or an account identity never enters a record: worktrees are identified by Repository Delivery, branch, base, exact Git state, and provenance, and authority by its [identity](EVIDENCE.md#authority-identity).

A **Delivery Bundle** is one ticket's complete delivery state: its Repository Deliveries, any Published Delivery Heads, Review Proposals, and lifecycle records, current validation and review evidence, and handoff state.

A **final delivery** is what merges into the Base Branch and is handed to a person: a Specification with its tickets, or a ticket that merges there itself. The pass through the product, the check for source drift before the handoff, corrections after it, checks that wait for the merge, and canonical updates belong to it. A ticket that merges into a specification integration branch leaves them to its Specification.

An **Execution Attempt** is one interval of delivery work between activation or resumption and the next durable completion or human boundary.

## Snapshots and progress notes

An **Execution Checkpoint** is a complete snapshot of the Delivery Bundle. Write one at the points where another context may have to take over: when execution choices are first resolved, at a human boundary or other interruption, and at the handoff.

A **progress note** records what changed since the latest checkpoint inside one Execution Attempt, with its own ID, the checkpoint it extends, and only the changed facts. Append one where the workflow names it: a verified claim with its execution reference and trigger so a live claim is never mistaken for a standing claim, a prepared delivery with its branch and launch commit, published heads and proposals with the gate results bound to them, a pending merge or publication operation, a [Document Host write](CANONICAL-UPDATES.md) with the document, its permanent reference and version, and whether the content is planned or effective, and a question asked in the session with its answer. A question and answer recorded this way are the Human Action Request and Human Response, and keep their IDs and status. The current state is the latest checkpoint plus the progress notes after it.

Write what applies. A group or field with nothing to report is omitted, and its absence means none. A field that is expected and not yet established is recorded as pending, never as an invented value. Pending and absent fields grant no permission.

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
- Evidence names the inputs it depends on, as [evidence](EVIDENCE.md#dependencies) defines.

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

A **handoff** is the final Execution Checkpoint. Its opening separates proposals ready for human review and merge from confirmed merged results, links the proposals, summarizes verification, and lists the remaining human actions in their required order: merge, rollout, acceptance, and closeout. A delivery that owes a [canonical update](CANONICAL-UPDATES.md) on a Document Host adds what that file lists.
