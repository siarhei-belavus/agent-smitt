# Context reading

A Context Pack is an immutable local snapshot of the Work Tracker authority for one piece of work. Its entry file names the profile, the permanent root, the result, and the sources with their relationships. Full bodies and comments are inline or in linked Markdown files in the same directory. The entry path is the Authority input passed to consumers, and the linked files travel with it.

Use a pack only when its entry says `Complete` for your exact root and its files are readable. Leave every file as it is. The pack is your only tracker source: return missing, unreadable, or conflicting authority to the workflow that gave you the pack instead of reading the provider or assembling context yourself.

## Read for the current action

Before implementing, validating, or reviewing, read in full:

- the entry;
- the active artifact, including its requirements, constraints, acceptance criteria, and validation obligations;
- every accepted decision and piece of execution feedback that applies to your work, including those in linked files; and
- anything a repository instruction makes mandatory.

Open supporting history and rationale when you need them to interpret a decision, resolve a gap or contradiction, or inspect a source. Deferring a source changes when you read it. Every applicable requirement and accepted decision still governs the work and its Spec review.

A prepared ticket is the complete contract for its slice: publication validated it against its planning sources. Work from its scope, outcomes, criteria, settled decisions, and validation obligations as written. Its parent Specification and source Maps are supporting sources; open them to interpret a decision or resolve a gap, not to re-derive the ticket. Decisions accepted after the ticket was published apply in full. Report any gap or conflict you find to the ticket's owner. A review whose coverage is the Specification itself reads the Specification in full.

Lifecycle records in the pack, such as checkpoints, requests, and handoffs on this or other tickets, are coordination history. They are not requirements; read one only when your assignment points to it.

## Authority is not live state

A pack supplies authority. Claims, dependencies, routing, proposals, and merges are current provider state, read by the workflow that owns the action. When authority is known to have changed, the owning workflow reconciles it and supplies a new pack; dependent work waits for it.
