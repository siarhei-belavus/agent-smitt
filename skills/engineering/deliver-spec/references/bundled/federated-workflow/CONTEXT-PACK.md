# Context Pack ownership

For a workflow that acquires Work Tracker authority or passes it on. A consumer of a supplied pack needs only [Context reading](CONTEXT-READING.md).

## Acquire

Reuse an explicitly supplied accepted pack for the same root while its files are readable and no known authority change has made it stale. Otherwise run Context Assembly once for the work:

1. Create a fresh private directory through the execution host's temporary-file facility, outside every worktree.
2. Start one Context Assembly Agent in a fresh context without your conversation. Give it the Ticket Origin Repository, one profile, the permanent root reference, the directory, a readable path to the [assembly contract](WORK-TRACKER-CONTEXT-ASSEMBLY.md), the path to that repository's Work Tracker binding when one exists, and the paths of the Document Host bindings, `docs/agents/document-host-*.md`, that its instructions index, if any. Without a Work Tracker binding, the agent reads Local Markdown artifacts by the contract's own recipe. The agent owns acquisition and classification. The contract is the agent's instructions: pass its path and leave it unread, since reading it only spends your context.
3. The agent returns `Complete`, `Incomplete`, or `Ambiguous` with the entry path. The pack holds only a pointer to a source in Git, so look for [changes](ARTIFACT-MODEL.md#when-a-source-changes) in one that people maintain before accepting the result. Continue only on `Complete`. When the only reason for `Ambiguous` is a source that people changed, settle it as [the artifact model](ARTIFACT-MODEL.md#when-a-source-changes) says and assemble again. Take the diagnostics of any other result to the workflow's clarification, planning, or human boundary.

Select the profile by intent, not by provider issue type. These three are the whole set:

| Profile | Use it for |
| --- | --- |
| `Delivery Context` | Implementing or reviewing a Delivery Ticket, Task, or Bug. |
| `Decision Context` | Resolving, revising, or reviewing a Specification or Decision Ticket, deriving a Specification or a single ticket from a ticket or document that people maintain, or reading the scenario of a holdout check. |
| `Map Context` | Orientation, planning, and navigation across a Wayfinder Map. |

A review reuses the profile of the authority under review.

## Share and retain

Pass the entry path unchanged to every consumer, and supply [Context reading](CONTEXT-READING.md) to delegated ones. Consumers read the pack instead of the provider.

Keep packs outside worktrees and out of durable records. Parallel coordinators may read an explicitly shared pack; each owns any acquisition it starts, so no shared cache, directory search, or lock is needed. Acquire a ticket's pack when the ticket becomes eligible, without delaying work that is already ready.

Retain the directory until its last consumer finishes, including a paused coordinator that can still resume. The acquiring workflow cleans it up; borrowers leave shared files alone. To use a pack on another host, copy the complete directory unchanged and pass that host's entry path. A lost directory is simply reacquired from its permanent sources and consumers receive the new entry path, while results bound to unchanged content identities stay valid; inside a live activation that is not a recovery event and needs no Resumption Record.

## Freshness

A pack never changes after a consumer receives it. When authority is known to have changed, reconcile it and acquire a new pack in a new directory for the affected work. Tracker unavailability may leave independent local implementation usable; it never waives a live check that an action requires.

On resume, identify the next action from durable execution state first. Reacquire authority only when that action needs it and no usable pack remains: continuing implementation, validation, or review needs the full active contract, while reporting a terminal state or completing missing handoff effects can rely on recorded authority and evidence once current observations show their prerequisites unchanged. Whether earlier results survive a reacquisition follows [evidence](EVIDENCE.md#authority-identity).
