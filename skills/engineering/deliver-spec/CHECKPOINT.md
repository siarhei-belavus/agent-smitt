# Specification checkpoint

Store checkpoints in the Specification's configured coordination log. Write them as [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#writing-a-record).

Append one when another context may have to take over: when the ticket set and branches are agreed, at a specification-level human boundary, and at the final handoff. In between, a progress note records only what the tickets, Git, and the Code Host do not show, such as a human direction. Reuse an equivalent existing snapshot when nothing material changed.

| Group | Contents |
| --- | --- |
| Authority and ownership | Permanent Specification reference, checkpoint identity and predecessor, agreed ticket references, effective authority references and accepted changes, writable repository union, current coordinator execution reference, its scope, and ownership evidence. |
| Repositories | Repository References, specification branch and final target, launch commits, current review bases and exact source heads, worktrees, and confirmed merge source/result revisions. |
| Ticket execution | Running tickets, open human requests, confirmed completion, and outstanding closeout or cleanup actions. The rest is in the ticket. |
| Overall result | Final proposals, Document Host documents written with their permanent references, versions, and planned or effective result, validation and review evidence with exact revision and authority dependencies, invalidated or pending evidence. |
| Continuation | Pending operations and their lookup references, next permissible actions and prerequisites, affected and independent work, open specification decisions and responses, retained resources and limitations. |
