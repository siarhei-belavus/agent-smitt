# Recovery

Recovery classifies an existing delivery from its durable records and current provider state. It ends by reporting the delivery terminal or by authorizing exactly one next Execution Attempt. Recovery consumes prepared authority; revised planning belongs to the workflow that accepts the revision.

Read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md) and [requests and resumption](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md) first.

## Read the recorded execution

Read the current state, the latest checkpoint plus the progress notes after it, with its linked active requests, responses, feedback, and pending operations, and check that chain against the [record invariants](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#invariants). Consult predecessors only when a link is missing or contradictory. Reconcile the ticket's current eligibility and claim, the relevant proposals and heads, and the evidence the proposed next action needs.

Durable provider state must suffice for a fresh context; memory of an earlier session supplies no missing fact. Local-only dirty work is preserved and stays outside authority until a human establishes its provenance.

## Restore execution choices

Before applying invocation defaults or classifying a handoff, restore the selected targets and merge permission from the latest checkpoint and the progress notes after it, where the latest one wins. The current Fixed Review Base is the merge base of the delivery branch with its target. Omitted arguments keep those choices. Conflicting arguments go to the [human boundary](HUMAN-BOUNDARY.md) and change nothing: only a Human Response authorizes a change. A request to merge after the handoff is such a response.

A record whose option resolution is pending keeps its supplied instructions. After the Resume Gate resolves its authority boundary, finish resolving them against the accepted ticket scope before preparation.

## Reconcile merges and worktrees

Reconcile every proposal's merge state against the provider before any retry or handoff. For a merge that may have been submitted, use only [outcome reconciliation](AUTOMATIC-MERGE.md#reconcile-the-outcome). A confirmed merge keeps its exact source, target, result revision, and evidence. An observed merge without recorded permission does not authorize automatic merge retroactively.

An accessible Execution Worktree is reusable host state, not recovery authority. Verify its Repository Reference, selected target, delivery branch, current Fixed Review Base, current head, and provenance from the current context, an Execution Checkpoint, a handoff, a completed Human Response, a Resumption Record, or, at this ticket's own worktree path, its claim note. An identity mismatch or unknown dirty state is preserved and goes to the human boundary. When the worktree is absent, reconstruct it from its latest Published Delivery Head, which without a proposal is on the remote branch that carries the ticket's key, the provider-retained source revision of a merged proposal, or the current target tip when nothing was published; the old local path is not required state.

## Terminal handoff

Classify an existing handoff before runtime termination and before the Resume Gate. The delivery is terminal when the ticket is not `ready-for-agent` and the handoff matches: its ticket, per-repository exact source heads, execution choices, proposal states, and evidence equal provider state, and no lifecycle record is unresolved. With automatic merge allowed, it also requires every changed delivery's confirmed merge result. Compare recorded source and result revisions, not the current target tip. With merge disabled, a matching handoff stays terminal after a human merges its proposals or assigns the ticket to themselves for review, and with either permission while a batch of [corrections](references/bundled/federated-workflow/CORRECTIONS.md) is open. For a terminal delivery, report the existing handoff and return: no new request, claim, Resume Gate, or mutation. What the user asks for or the delivery owes [after the handoff](SKILL.md#after-the-handoff) goes on from there.

When the delivery results are complete and only the handoff note or its final effects are missing, continue through the Resume Gate, normally with runtime termination as its source, and then run an Execution Attempt without Implementation Agents that applies only the missing effects of [step 9](SKILL.md#9-hand-off-idempotently). Evidence that recovery invalidated returns the work to its earliest prerequisite first. A contradictory handoff goes to the human boundary.

## Resume Gate

The Resume Gate proves that exactly one durable source authorizes the next Execution Attempt:

- an Execution Checkpoint plus the completed Human Response to each of its requests;
- [actionable Review Feedback](REVIEW-FEEDBACK.md) after a completed review round; or
- [runtime-proven termination](RUNTIME-TERMINATION.md) plus a reconstructed Execution Checkpoint.

For the last two, read the linked branch to qualify the source, then continue here. An unresolved escalation request takes precedence over any other source, except when runtime termination recovers a session that ended with an unanswered in-session question: resume through runtime termination and settle that question through the [human boundary](HUMAN-BOUNDARY.md#ask-in-the-session-first). Mixed sources, a request still without its answer, incomplete chains, contradictory revisions, missing records, or unreconciled local-only work go to the human boundary.

The ticket must be open and explicitly returned to exactly `ready-for-agent`; a person who starts this skill for the ticket after the answer, or a `deliver-spec` run that resumes it with that answer, returns it by doing so. Keep a claim this activation already acquired and verified; otherwise require the ticket unassigned, then acquire and verify the Workflow Identity claim. A foreign or interrupted claim qualifies only through runtime termination.

When the answer changes what is built, [the source changes first](references/bundled/federated-workflow/ARTIFACT-MODEL.md#the-source-changes-first), and fresh authority is acquired.

## Decide what is still valid

Compare every recorded result's dependencies with current provider revisions under [evidence](references/bundled/federated-workflow/EVIDENCE.md), and refresh exactly what a change invalidated. Confirmed merged repositories stay merged, as [reconcile the outcome](AUTOMATIC-MERGE.md#reconcile-the-outcome) says; partial success grants neither rollback authority nor whole-bundle completion. A moved target before an outstanding automatic merge returns to target synchronization and evidence refresh.

Authority follows [Context Pack freshness](references/bundled/federated-workflow/CONTEXT-PACK.md#freshness): reuse a usable accepted pack, or acquire one once when the next action needs it. A human response, Review Feedback, or a new chat does not by itself invalidate authority, and a terminal handoff or handoff-only continuation does not require rebuilding planning history.

## Resume

Publish the [Resumption Record](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md#resumption-record) before any new Execution Attempt or downstream mutation. Continue at its next permissible step, the earliest invalidated prerequisite. Validate the repository identity, worktree provenance, instructions, and binding that step needs, and consult changed domain sources before the decisions they affect. Reuse preparation, implementation, publication, and evidence whose dependencies still hold. An unchanged prepared contract needs no new planning audit, and a deferred validation environment is checked when validation resumes.

**Complete when:** the matching handoff is proven terminal; or exactly one source is proven, the claim and launch heads match provider state, the next action has its required authority and evidence, and the Resumption Record precedes the next attempt.
