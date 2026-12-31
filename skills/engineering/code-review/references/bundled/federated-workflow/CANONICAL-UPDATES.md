# Canonical updates on a Document Host

For a delivery that owes a canonical update on a Document Host, and for the binding of that host. A canonical document in Git changes on the delivery branch and needs none of this.

## When an update is due

A canonical update a delivery owes is a route that [planning records in Context Scope](PLANNING-ARTIFACTS.md#context-scope). It becomes effective with the merge into the Base Branch that makes the described behavior true:

- a ticket's merge, when the ticket merges into the Base Branch directly;
- the merge of the Specification's final proposals, when its tickets merge into a specification integration branch. A ticket closed while its changes are only on an integration branch publishes nothing as effective.

Planned content carries the key of the delivery whose merge that is: a ticket that merges directly uses its own key, and a ticket that merges into a specification integration branch uses its Specification's key.

On a Document Host the delivery may write planned content as part of its work, as it would edit a file. A page belongs to no Review Proposal, so nothing would catch a missed or stale update. [Reconciliation](#reconciliation) is therefore required at two points, whoever wrote first:

1. **When the delivery's final Review Proposals are marked ready for human merge:** the handoff of a ticket that merges directly, and the final handoff of a Specification, which repeats each time a batch of corrections closes. The result is planned content. Without a declared marker this point writes nothing. A ticket whose automatic merge into the Base Branch is allowed skips it, because nothing waits for a human merge. A ticket that merges into a specification integration branch has no point of its own: the Specification's final handoff is that point, so the ticket's handoff writes nothing.
2. **After the merge,** by `reintegrate`. The human runs it after merging by hand, a workflow that merged into the Base Branch itself runs it right after the confirmed merge, and `closeout` runs it when it has not run.

Between these points, amendments of the Specification and corrections on the integration branch owe the Document Host nothing; the next reconciliation works from the authority as it then stands. The delivery whose merge makes the update effective is not complete until reintegration has run after its final proposals merged. A ticket inside a Specification completes without it.

Record every Document Host write, because its version is the baseline of the next reconciliation: in a progress note during a delivery, and in the Reintegration result of a `reintegrate` run. A **Document Host action** is a required human action for one document. It arises when the binding's Workflow Identity permissions do not allow a write, or leave it to a person who publishes the document; it then names the document, its owner when the binding names one, and the content to publish. It also arises when reconciliation finds a conflict: the conflicting content stays unwritten, the rest is written, and the action names the document, the conflict, and the decision it needs. In a handoff it is a remaining human action; in `reintegrate` and `closeout` it is part of the reported result.

The handoff lists each document written as planned content beside the proposals, with its permanent reference and version. In its remaining human actions, Document Host actions on planned content come before the merge. Reintegration, when this merge makes an update effective and it has not run since, and Document Host actions on effective content come right after it.

## Planned and effective content

Unmarked content of a Canonical Source describes behavior merged to the Base Branch. The skill pack fixes this meaning; no binding configures it. It makes no claim about release or deployment.

A Document Host is a source Git does not manage. **Reintegration** is the merge for a source Git does not manage: after the delivery's final proposals merge, it makes the planned content effective.

A binding may declare one planned marker: a form that marks undelivered content and carries the Work Tracker key of the delivery that will deliver it. Without a declared marker, the source is effective-only: nothing is written before merge, and reintegration performs the whole write. Where a marker is declared:

- content marked with a delivery's key, or with the key of one of its Authority Sources, belongs to that delivery;
- content marked with any other key is someone else's undelivered work;
- marked content is never read as current behavior, whoever it belongs to;
- a delivery writes its own canonical change before merge as planned content carrying its key, so the change is reviewed in place, and may rewrite it any number of times before merge;
- reintegration makes that content effective after merge.

## Reconciliation

A write to a Document Host is a reconciliation, not the publication of a text prepared earlier: the agent brings the sections the canonical update names into agreement with the delivery's current accepted authority. The same operation serves a page nobody has written yet, a page an analyst wrote before implementation, and a page the delivery wrote before its authority was amended. Content that belongs to the delivery, including unmarked content the accepted authority assigns to it, is rewritten in place, so the page never gains a second description of the same behavior. Reconciliation is repeatable: when the page already agrees, it changes nothing.

Perform every write through the binding's `## Document operations`:

1. Read the current version immediately before the update.
2. Compare it with the baseline: the version the delivery last wrote and recorded, or, before its first write, the baseline version of the Context Pointer. When the source changed since then, keep every compatible change, inside the sections the delivery rewrites as well as outside them. A change that contradicts the accepted authority is a conflict unless the authority itself decides it, as an amendment accepted after the change does. Leave conflicting content as it is and return the conflict to the owning decision, normally the human who accepted the authority. Never replace a newer document with an older whole-document snapshot.
3. Write only the accepted scope: the named sections, as the delivery's accepted authority decides them.
4. Read the result back and record its permanent reference and version. A successful transport response alone proves nothing.

The result depends on the merge state of the delivery as a whole, not of one repository or criterion, because behavior that spans several repositories is true only when all of them are merged:

- **While any final proposal is unmerged,** the result is planned: the delivery's content carries its key, and no marker is removed. Without a declared marker nothing is written.
- **Once every final proposal is confirmed merged into the Base Branch,** the result is effective: the delivery's markers are removed and the text it supersedes is replaced. Without a declared marker this is the whole write.

Authorization follows what the write claims. Planned content is marked, keyed, and reviewed in place, so a delivery writes it without a separate confirmation when the binding's `## Workflow Identity permissions` allow it. Making content effective is authorized by the merge it describes: a human merge, or an automatic merge the human allowed. When the permissions do not allow a write, or name a person who publishes the document, the agent leaves the write to that person, or otherwise to the human who receives the workflow's result, instead of performing it.

## Reintegration result

The record each run of `reintegrate` appends to the coordination log of the ticket or Specification it ran for, so `closeout` and later runs can tell what is effective. Open with whether the delivery's canonical changes are now effective, still planned, or already current, the merges still missing, and any Document Host action.

Record its ID, the delivery reference and authority identity, each final Review Proposal with its merge state and, when merged, its source and result revisions, and for each document its permanent reference, the version read, the version written or `unchanged`, the result (`planned`, `effective`, or nothing written), every change beyond removing markers, and any Document Host action.
