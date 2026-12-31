# Recovery

Recovery classifies an existing delivery from its durable records and current provider state. It ends by reporting the delivery terminal or by authorizing exactly one next Execution Attempt. Recovery consumes prepared authority; revised planning belongs to the workflow that accepts the revision.

Read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md) and [requests and resumption](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md) first.

## Read the recorded execution

Read the current state, the latest checkpoint plus the progress notes after it, with its linked active requests, responses, feedback, and pending operations, and check that chain against the [record invariants](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#invariants). Consult predecessors only when a link is missing or contradictory. Reconcile the ticket's current eligibility and claim, the relevant proposals and heads, and the evidence the proposed next action needs.

Durable provider state must suffice for a fresh context; memory of an earlier session supplies no missing fact. Local-only dirty work is preserved and stays outside authority until a human establishes its provenance.

## Restore execution choices

Before applying invocation defaults or classifying a handoff, restore the selected targets, launch commits, current Fixed Review Bases, and merge permission from the latest complete checkpoint and the progress notes after it, so a later note's branch, launch commit, or `disabled` merge permission wins. Omitted arguments keep those choices. Conflicting arguments go to the [human boundary](HUMAN-BOUNDARY.md) and change nothing: only a Human Response, with a Resumption Plan when one is required, authorizes a change. A request to merge after the handoff is such a response.

A checkpoint whose option resolution is pending keeps its supplied instructions. After the Resume Gate resolves its authority boundary, finish resolving them against the accepted ticket scope before preparation; they are not legacy defaults. A legacy record without choices keeps its historical configured target and disabled merge permission only when proposal targets and recorded provenance agree. Missing or contradictory historical target evidence needs reconciliation, not a guess from today's configuration.

## Reconcile merges and worktrees

Reconcile every proposal's merge state against the provider before any retry or handoff. For a recorded merge operation, use only [outcome reconciliation](AUTOMATIC-MERGE.md#reconcile-the-outcome) with its operation reference. A merge that the provider confirms and no record mentions keeps its exact source, target, result revision, and evidence; repair the missing record after the Resume Gate. An observed merge without recorded permission does not authorize automatic merge retroactively.

An accessible Execution Worktree is reusable host state, not recovery authority. Verify its Repository Reference, selected target, delivery branch, launch commit, current Fixed Review Base, current head, and provenance from the current context, an Execution Checkpoint, a handoff, a completed Human Response, or a Resumption Record. An identity mismatch or unknown dirty state is preserved and goes to the human boundary. When the worktree is absent, reconstruct it from its latest Published Delivery Head, the provider-retained source revision of a merged proposal, or the recorded launch commit; the old local path is not required state.

## Terminal handoff

Classify an existing handoff before runtime termination and before the Resume Gate. The delivery is terminal when the handoff matches: its ticket, per-repository exact source heads, execution choices, proposal states, and evidence equal provider state, and no lifecycle record is unresolved. With automatic merge allowed, it also requires every changed delivery's confirmed merge result. Compare recorded source and result revisions, not the current target tip. With merge disabled, a matching handoff stays terminal after a human merges its proposals or assigns the ticket to themselves for review. For a terminal delivery, report the existing handoff and return: no new request, claim, Resume Gate, or mutation. What the user asks for or the delivery owes [after the handoff](SKILL.md#after-the-handoff) goes on from there.

When the delivery results are complete and only the handoff note or its final effects are missing, continue through the Resume Gate, normally with runtime termination as its source, and then read [handoff-only recovery](HANDOFF-ONLY.md). A contradictory handoff goes to the human boundary.

## Resume Gate

The Resume Gate proves that exactly one durable source authorizes the next Execution Attempt:

- an Execution Checkpoint plus a completed Human Response;
- [actionable Review Feedback](REVIEW-FEEDBACK.md) after a completed review round; or
- [runtime-proven termination](RUNTIME-TERMINATION.md) plus a reconstructed Execution Checkpoint.

For the last two, read the linked branch to qualify the source, then continue here. An unresolved escalation request takes precedence over any other source, except when runtime termination recovers a session that ended with an unanswered in-session question: resume through runtime termination and settle that question through the [human boundary](HUMAN-BOUNDARY.md#ask-in-the-session-first). Mixed sources, multiple active requests, incomplete chains, contradictory revisions, missing records, or unreconciled local-only work go to the human boundary.

The ticket must be open and explicitly returned to exactly `ready-for-agent`; a person who starts this skill for the ticket after the answer returns it by doing so. Keep a claim this activation already acquired and verified; otherwise require the ticket unassigned, then acquire and verify the Workflow Identity claim. A foreign or interrupted claim qualifies only through runtime termination.

Review Feedback and runtime termination resume as `continue`. A completed Human Response resumes as `continue` or `replan`; `replan` requires an execution-ready Resumption Plan that is human-produced or explicitly delegated.

## Decide what is still valid

Compare every recorded result's dependencies with current provider revisions under [evidence](references/bundled/federated-workflow/EVIDENCE.md), and refresh exactly what a change invalidated. For the mechanical part of that comparison, the optional [delivery validator](references/bundled/federated-workflow/MECHANICAL-VALIDATION.md) can help; it does not authorize a Resume Gate. Confirmed merged repositories follow its merged-results rules: they are preserved through partial success, which grants neither rollback authority nor whole-bundle completion. A moved target before an outstanding automatic merge returns to target synchronization and evidence refresh.

Authority follows [Context Pack freshness](references/bundled/federated-workflow/CONTEXT-PACK.md#freshness): reuse a usable accepted pack, or acquire one once when the next action needs it. A human response, Review Feedback, or a new chat does not by itself invalidate authority, and a terminal handoff or handoff-only continuation does not require rebuilding planning history.

## Resume

Publish the [Resumption Record](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md#resumption-record) before any new Execution Attempt or downstream mutation. Continue at its next permissible step, the earliest invalidated prerequisite. Validate the repository identity, worktree provenance, instructions, and binding that step needs, and consult changed domain sources before the decisions they affect. Reuse preparation, implementation, publication, and evidence whose dependencies still hold. An unchanged prepared contract needs no new planning audit, and a deferred validation environment is checked when validation resumes.

**Complete when:** the matching handoff is proven terminal; or exactly one source and its allowed disposition are proven, the claim and launch heads match provider state, the next action has its required authority and evidence, and the Resumption Record precedes the next attempt.
