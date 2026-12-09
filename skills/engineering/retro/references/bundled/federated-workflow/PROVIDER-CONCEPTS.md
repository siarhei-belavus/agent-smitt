# Provider concepts

A **Repository ID** identifies one Git repository portably across workflow artifacts and bindings. Its configured remote locates the repository, and its **Base Branch** is the default branch for delivery work and review. A local path is host state: it never identifies a repository and never enters a durable record.

A **Code Host** is the configured provider repository that owns Git revisions and review artifacts for one Repository ID. A **Work Tracker** is the configured provider location that owns ticket lifecycle, dependencies, claims, routing, and durable coordination state. They are independent authorities even when one provider supplies both. The **Ticket Origin Repository** is the human-confirmed repository whose Work Tracker owns a ticket.

A **Document Host** is an optional configured provider of maintained documents outside Git, together with their revisions, such as Confluence, Figma, Notion, or Google Docs. It owns document revisions, not authority: authority comes from a Canonical Source assignment in [Domain Orientation](DOMAIN-ORIENTATION.md). A project may have no Document Host. The Work Tracker stays the record of changes and is not a maintained description of the current product.

A **Published Delivery Head** is the exact provider-retrievable commit at the tip of a published delivery branch. A **Review Proposal** is one provider review artifact, a PR or MR, from that branch to its selected Target Branch, which defaults to the Base Branch. **Review Feedback** is durable actionable provider feedback attached to that proposal. After a merge, the exact source revision and the provider-confirmed merge result are both kept as recorded; later target advancement changes neither.

A **Routing Label** is one configured Work Tracker label that marks an actionable ticket's workflow state. Routing Labels are mutually exclusive.

A **Workflow Identity** is the logical actor whose provider identity, permissions, and claim ownership are verified before it mutates provider state.

The **Delivery frontier** is the binding-defined ordered set of tickets currently eligible for claim.

## Working with provider state

Repository-owned bindings under `docs/agents/` define every provider operation. Use them instead of inferring a provider from a Git remote or checkout layout.

Read the current state immediately before a decision that depends on it. Read a mutation back before building on it when another actor can change that state concurrently, as with claims, routing, merges, and branch publication, or when the response does not show the resulting state; a response that returns the resulting state is its read-back. A record that later sessions recover from is read back as its record contract says. After an uncertain write, read the state before retrying.
