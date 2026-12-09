# Provider bindings

When configuring a Work Tracker binding, read the [planning artifact model](ARTIFACT-MODEL.md) for artifact roles, Resolution succession, and reconciliation, and [Work Tracker context assembly](WORK-TRACKER-CONTEXT-ASSEMBLY.md) for what an authority read must acquire.

Every configured Git repository owns `docs/agents/code-host.md`. Only a human-confirmed Ticket Origin Repository owns `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, and the [Document Host](#document-host) bindings its tickets read, because a workflow acquiring a ticket's authority knows only that repository before it reads the ticket. `AGENTS.md` or `CLAUDE.md` indexes every binding the repository owns, and only those.

A binding states project facts and provider operations: locators, identities, commands, formats, mappings, and the capabilities this provider does or does not offer. Workflow rules belong to the skills. Do not restate them in a binding, because a restated rule drifts from its source and every agent then reads it twice.

## Code Host

Use this semantic structure:

```markdown
# Code Host: <provider>

## Binding
- Repository ID: `<portable-id>`
- Remote: `<git-remote>`
- Base Branch: `<branch>`

## Repository operations
## Published Delivery Heads
## Review Proposals
## Review Feedback
## Workflow Identity permissions
## Binding validation
```

The binding names the explicit host/repository locator, CLI/API and Git interfaces, permanent repository/revision references, exact-revision fetch and publication, existing-target resolution, one Review Proposal per changed delivery to its selected target, draft/WIP state, proposal source/target/revision verification, actionable feedback reads, human-approved feedback publication, and non-destructive validation. The configured Base Branch remains the default, including when an execution selects another existing target.

For GitLab use `git`, `glab repo view`, `glab api`, and `glab mr`; for GitHub use `git`, `gh repo view`, `gh api`, and `gh pr`. Validate readable repository, Base Branch, proposal, feedback, and draft/revision metadata without creating branches, commits, comments, or proposals.

The default least-privilege envelope permits read/fetch, publishing a delivery head, creating/updating its single proposal, reading feedback, publishing feedback whose exact meaning the human approved, and updating proposal description/draft state. Merge is permitted only under the conditional capability below and explicit execution authority. Autonomous review submission, direct protected-branch push, administration, and deletion of human artifacts remain excluded. Record no account, credential, local path, Work Tracker routing, or ticket scope.

### Conditional merge capability

In Review Proposals and Workflow Identity permissions, state whether explicitly authorized automatic merge is supported. A binding that does not support it remains valid: a delivery under it ends in an ordinary human handoff, and the workflow reports the gap without changing the binding.

Publishing reviewed commits to a specification integration branch is publication, covered by Published Delivery Heads, not acceptance of a Review Proposal. The integration branch is the source branch of the specification's own final proposal. State under Published Delivery Heads whether the Workflow Identity may advance such a branch by a non-forced push.

A supporting binding provides provider-native instructions to read mergeability, source and target revisions, required approvals/checks, actionable blocking feedback, pending operations, and confirmed merge results. It describes the allowed merge strategy, revision guards, asynchronous operation lookup, and retrieval of historical source/result revisions after merge, including squash and rebase. It prevents source-branch deletion by this operation.

Describe how the operation protects the caller-validated source/target pair through merge. A queue or host policy must hold a changed combination until the caller's complete readiness requirements are satisfied for it; host CI alone does not establish workflow readiness. Specify the guard or hold mechanism and how to retrieve the resulting revision and evidence. A preflight read or source-only guard does not protect against target advancement. An unsupported guarantee or unmet host requirement stops automatic merge; it authorizes neither an administrative bypass nor invented approval.

Validate capabilities through read-only metadata and documented operations. Record unavailable or unverified capabilities explicitly; create no probe merge, branch, or proposal. Execution still verifies current policy, checks, permission, and feedback before each merge.

## Document Host

A Document Host binding is optional and prose, one file per provider: `docs/agents/document-host-<Document Host ID>.md`. The Document Host ID is the file key, and a `<Document Host ID>:<permanent reference>` Context Pointer resolves through the binding with that key. A project that keeps every document in Git has no Document Host binding. Use this semantic structure:

```markdown
# Document Host: <provider>

## Binding
- Document Host ID: `<id>`

## Document operations
## Content format
## Workflow Identity permissions
## Binding validation
```

These sections are the fixed questions the workflow asks a Document Host. Each answer may be as detailed as the project needs, including conditions that differ per document tree. The binding states project facts and provider operations only; it adds no rule, stage, or exception to the workflow. A project rule that cannot be expressed as an answer is a reason to revisit the port. It has no executable configuration language and no registry.

- `## Binding` records the Document Host ID, equal to the file key, and the provider, base locator, interface, credential source, permanent reference form, and version form.
- `## Document operations` gives the port operations as ordinary instructions or helper invocations:
  - locate the document for a topic, including what must not be taken as current, such as archives and drafts;
  - read it with its permanent reference and, where the provider has one, its version;
  - create a document or section;
  - update a document or section without silently overwriting changes made since it was read;
  - read back the result of a write.

  It also states what acquisition attaches to a named document, such as linked documents to a stated depth or attachments, and the known gaps. Record each operation or kind of content the binding cannot handle, such as attachments or transcluded content, as an explicit gap; no consumer invents another access path. A deterministic helper is optional; when one exists, the binding names its exact invocation.
- `## Content format` records the markup, the planned marker if the binding declares one, and links to project templates and style pages instead of restating them.
- `## Workflow Identity permissions` states whether and how the Workflow Identity writes, including who publishes when a person owns the document. It records no credentials.
- `## Binding validation` reads the locator and a representative document through non-destructive operations and records unverified capabilities as gaps.

### Planned and effective content

Unmarked content of a Canonical Source describes behavior merged to the Base Branch. The skill pack fixes this meaning; no binding configures it. It makes no claim about release or deployment.

In Git the rule holds by construction: undelivered canonical changes stay on the delivery branch and merge with the code.

A Document Host is a source Git does not manage. A write to a Document Host is a [reconciliation](#reconciliation) of the named sections with the delivery's accepted authority. **Reintegration** is the merge for a source Git does not manage: after the delivery's final proposals merge, it makes the planned content effective.

A binding may declare one planned marker: a form that marks undelivered content and carries the Work Tracker key of the delivery that will deliver it. Without a declared marker, the source is effective-only: nothing is written before merge, and reintegration performs the whole write. Where a marker is declared:

- content marked with a delivery's key, or with the key of one of its Authority Sources, belongs to that delivery;
- content marked with any other key is someone else's undelivered work;
- marked content is never read as current behavior, whoever it belongs to;
- a delivery writes its own canonical change before merge as planned content carrying its key, so the change is reviewed in place, and may rewrite it any number of times before merge;
- reintegration makes that content effective after merge.

People and agents therefore work the same way, and the order of work is not configured.

### Canonical updates

A canonical update a delivery owes is a documentation obligation with a route, recorded in the planning artifact's Context Scope and owned by exactly one executable ticket. It becomes effective with the merge into the Base Branch that makes the described behavior true:

- a ticket's merge, when the ticket merges into the Base Branch directly;
- the merge of the Specification's final proposals, when its tickets merge into a specification integration branch. A ticket closed while its changes are only on an integration branch publishes nothing as effective.

In Git the owning ticket changes the document on its delivery branch. Review and merge do the rest, and no separate step exists.

On a Document Host the owning ticket may write planned content as part of its work, as it would edit a file. A page belongs to no Review Proposal, so nothing would catch a missed or stale update. Reconciliation is therefore required at two points, whoever wrote first:

1. **When the delivery's final Review Proposals are marked ready for human merge.** This is the handoff of a ticket that merges directly, and the final handoff of a Specification, which repeats each time a batch of corrections closes. The result is planned content carrying the delivery's key, and the handoff lists the documents beside the proposals. Without a declared marker this point writes nothing. It is also skipped when automatic merge into the Base Branch is allowed: nothing waits for a human merge, so reintegration performs the whole write right after the merge.
2. **After the merge,** by the `reintegrate` skill. It runs when a human invokes it after merging, when `deliver-ticket` or `deliver-spec` completes an allowed automatic merge into the Base Branch, and when `closeout` finds that it has not run.

Between these points, amendments of the Specification and corrections on the integration branch owe the Document Host nothing; the next reconciliation works from the authority as it then stands. The delivery whose merge makes a Document Host update effective, a ticket that merges directly or a Specification, is not complete until reintegration has run after its final proposals merged; a ticket inside a Specification is completed without it.

### Reconciliation

Git-hosted canonical changes follow the delivery branch and Review Proposal. A write to a Document Host is a reconciliation, not the publication of a text prepared earlier: the agent brings the sections the canonical update names into agreement with the delivery's current accepted authority. The same operation serves a page nobody has written yet, a page an analyst wrote before implementation, and a page the delivery wrote before its authority was amended. Content that belongs to the delivery, including unmarked content the accepted authority assigns to it, is rewritten in place, so the page never gains a second description of the same behavior. Reconciliation is repeatable: when the page already agrees, it changes nothing.

Perform every write through the binding's `## Document operations`:

1. Read the current version immediately before the update.
2. Compare it with the baseline: the version the delivery last wrote and recorded, or, before its first write, the baseline version of the Context Pointer. When the source changed since then, keep every compatible change, inside the sections the delivery rewrites as well as outside them. A change that contradicts the accepted authority is a conflict unless the authority itself decides it, as an amendment accepted after the change does. Leave conflicting content as it is and return the conflict to the owning decision, normally the human who accepted the authority. Never replace a newer document with an older whole-document snapshot.
3. Write only the accepted scope: the named sections, as the delivery's accepted authority decides them.
4. Read the result back and record its permanent reference and version. A successful transport response alone proves nothing.

The result depends on the merge state of the delivery as a whole, not of one repository or criterion, because behavior that spans several repositories is true only when all of them are merged:

- **While any final proposal is unmerged,** the result is planned: the delivery's content carries its key, and no marker is removed. Without a declared marker nothing is written.
- **Once every final proposal is confirmed merged into the Base Branch,** the result is effective: the delivery's markers are removed and the text it supersedes is replaced. Without a declared marker this is the whole write.

Authorization follows what the write claims. Planned content is marked, keyed, and reviewed in place, so a delivery writes it without a separate confirmation when the binding's `## Workflow Identity permissions` allow it; its handoff lists the documents for review beside the Review Proposals. Making content effective is authorized by the merge it describes: a human merge, or an automatic merge the human allowed. When the binding says a person publishes a document, that person performs the write.

## Work Tracker

Use this semantic structure:

```markdown
# Work Tracker: <provider>

## Binding
## Ticket operations
## Artifact mapping
## Context assembly
## Resolution succession and reconciliation
## Routing
## Dependencies
## Claims
## Delivery frontier
## Coordination log
## Triage request surfaces
## Wayfinding operations
## Workflow Identity permissions
## Binding validation
```

The Binding records provider, explicit authoritative locator, CLI/API, and canonical ticket-reference form. Git remotes may inform setup but never select the configured Work Tracker at runtime.

Describe the operational sections as ordinary instructions an agent can read:

- `## Ticket operations` gives provider-native create, read, list, comment, label, assign, transition, and close operations. It requires an authoritative re-read after each mutation.
- `## Artifact mapping` maps Map, Decision Ticket, Specification, Delivery Ticket, standalone Task, and standalone Bug to provider artifacts and relationships. It states which delivery role requires a parent and how every role and Authority Source is proven by permanent reference.
- `## Context assembly` gives one complete provider-native acquisition and deterministic translation procedure for each public profile and permanent root. It owns every command, operation, credential use, relationship traversal, pagination rule, and authorized fallback. The procedure preserves exact bodies and permanent references, removes credentials and irrelevant transport metadata, and emits technical and structural diagnostics without judging semantic agreement in arbitrary prose. Describe indexed source output when available, including its entry path and complete linked files; acquisition does not itself grant semantic acceptance. Name the authorized procedure: a deterministic helper with its exact invocation, a complete manual recipe, or both, and say whether the manual recipe is an allowed fallback. When no authorized procedure can produce the requested profile, it reports the gap so the Context Assembly Agent returns `Incomplete`; no consumer invents another access path.
- `## Resolution succession and reconciliation` maps every read and mutation required by the shared procedures to provider-native operations or durable fallbacks.
- `## Routing` points to `docs/agents/triage-labels.md` as the sole mapping for `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, and `wontfix`. Provider events may narrow a read, but they are hints.
- `## Dependencies` uses native blocking relationships when available and names any provider-required fallback. It normalizes provider direction to `blocker -> blocked`, defines complete relationship pagination and the provider's open or resolved state mapping, and bases decisions on current blocker state.
- `## Claims` resolves the Workflow Identity, acquires a claim for only that identity, verifies authoritative assignee state after acquisition, and releases only that identity's claim at an authorized transition.
- `## Delivery frontier` defines the provider query, eligibility and blocker treatment, ordering, authoritative exact-candidate re-read immediately before claim, race recovery, and successful empty-frontier behavior. It uses the claim procedure from `## Claims`; failed verification restarts selection from current provider state.
- `## Coordination log` uses append-only comments and permanent provider references.
- `## Triage request surfaces` identifies the provider objects triage may use.
- `## Wayfinding operations` defines its planning-only map and child-ticket operations separately from the Delivery frontier.
- `## Workflow Identity permissions` grants least-privilege ticket and dependency reads, coordination comments, Routing Label transitions, and the identity's own claims. It excludes administration and records no credentials.
- `## Binding validation` reads the locator, tickets, comments, labels, assignees, dependencies, exposed Workflow Identity, and provider capability metadata. It creates no probe or other mutation.

Base every provider decision on an authoritative re-read. Context Assembly freshness comes from a new invocation only where a workflow contract requires that re-read; the binding does not poll. Keep the binding itself as prose, without an executable Markdown schema. A project may back a procedure with a deterministic helper; the binding then names its invocation. Validate every mapped Routing Label. Create a missing label only after preview and confirmation; preserve existing labels.

Use native provider mechanisms when they preserve the shared semantics. Durable body and comment conventions are valid fallbacks. Reject a mapping that cannot implement the shared read and mutation contracts. Create no probe artifact.

Local Markdown is a provider representation governed by the shared [read recipe](WORK-TRACKER-CONTEXT-ASSEMBLY.md#local-markdown). Define no consumer-specific substitute.
