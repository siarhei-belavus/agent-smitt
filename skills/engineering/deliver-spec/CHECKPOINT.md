# Specification checkpoint

Store checkpoints in the Specification's configured coordination log. With Local Markdown, declare an append-only coordination section or linked comment file on the Specification and keep it outside disposable worktrees. Write them as [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#writing-a-record): a human-readable opening, then recovery details, read back after publishing.

A specification checkpoint is an orchestration snapshot, not a ticket Execution Checkpoint. Append one when another context may have to take over: when the ticket set and branches are agreed, at a specification-level human boundary, and at the final handoff. In between, a short progress note records one change, such as a launch reference, a closed ticket, or a pending operation. Reuse an equivalent existing snapshot when nothing material changed, and reconcile an uncertain write before retrying it. Omit what does not apply and mark expected facts that are not yet established as pending.

| Group | Contents |
| --- | --- |
| Authority and ownership | Permanent Specification reference, checkpoint identity and predecessor, agreed ticket references, effective authority references and accepted changes, writable repository union, current coordinator execution reference, its scope, and ownership evidence. |
| Repositories | Repository References, specification branch and final target, immutable launch commits, current review bases and exact source heads, attributable adopted results, preserved worktree ownership, and confirmed merge source/result revisions. |
| Ticket execution | Ticket-to-execution references and their scopes (`session` when an execution ends with the hosting session, `durable` when it survives it), observed liveness, latest ticket checkpoint or human request references, confirmed completion and outstanding closeout or cleanup actions. Detailed delivery state remains in the ticket. |
| Overall result | Final proposals, Document Host documents written with their permanent references, versions, and planned or effective result, correction assignments and their feedback references, validation and review evidence with exact revision and authority dependencies, invalidated or pending evidence. |
| Continuation | Pending operations and their lookup references, next permissible actions and prerequisites, affected and independent work, open specification decisions and responses, retained resources and limitations. |

Authority and reusable results are recorded by their [identity](references/bundled/federated-workflow/EVIDENCE.md#authority-identity). Successors are appended without erasing history.
