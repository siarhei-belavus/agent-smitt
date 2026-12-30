# Planning artifact model

The provider-neutral meaning of planning and delivery artifacts. Bindings own how a tracker represents them; real Work Trackers and Local Markdown preserve the same meaning.

## Artifact roles

Roles are independent of provider issue types. A binding may distinguish them with native types, labels, relationships, or durable body conventions.

- A **Map** is the durable index for one planning effort. It may also contain the complete Specification.
- A **Decision Ticket** resolves one decision and belongs to exactly one Map through the configured relationship or fallback.
- A **Specification** is durable solution-level planning authority. It may use zero or more Maps as sources.
- A **Delivery Ticket** is executable work derived from planning authority. A binding may require a parent for this role; a ticket derived directly from a [living source](#authority-sources) may use that source.
- A **Task** or **Bug** may be standalone executable work. It needs no parent or planning source when its own content is self-contained.

These shapes are equivalent:

```text
Map = Specification
`-- Delivery Tickets

Map --> Specification
          `-- Delivery Tickets

Self-contained Task or Bug
`-- no Specification or Map
```

A Map is optional. `grill-me` or `grill-with-docs` to `to-spec` to `to-tickets`, `to-spec` to `to-tickets`, and direct `to-tickets` from settled authority are all supported planning paths.

## Authority Sources

An **Authority Source** is an explicit permanent reference from an artifact to what governs it: the Specification, Map, other planning artifact, canonical repository document, or living source. The configured native relationship may carry it. Titles, timestamps, authors, and textual similarity establish neither role nor provenance.

Every artifact records its Authority Sources and preserves each as a permanent reference. A Decision Ticket's owning Map relationship is a required Authority Source. Two forms need none:

- A Specification with no upstream Map or planning artifact, when its own body completely materializes the settled problem, solution, accepted implementation and testing decisions, Repository References, Context Scope, and out-of-scope boundaries. Its permanent identity becomes the provenance root.
- A standalone Task or Bug, when its own body, or its current [Agent Brief](#agent-brief), contains complete expected behavior, scope, acceptance criteria, and validation expectations.

A `None` record never excuses omitting a source the artifact relies on.

A **living source** is a ticket or document that people, not this workflow, keep editing, such as a business story, an issue, or a product page. It may have any format and needs no artifact role. It keeps authority over the behavior it governs after artifacts are derived from it. An accepted answer applies at once, so source text that still shows the older rule is not a conflict of authority.

### Source drift

**Source drift** is a change in a living source that the artifact naming it as an Authority Source neither carries nor records as settled. A delivery checks for it twice: when the context of a ticket is assembled, and before the result is handed to a person. Look at the changes made after that artifact was created, in the list that the binding or Git history gives, or compare the two. A document that Context Scope names follows the baseline rule for [Document Host sources](WORK-TRACKER-CONTEXT-ASSEMBLY.md#document-host-sources) instead.

The workflow that finds drift settles it:

- **Nothing or only the wording changed.** Say nothing.
- **It is unclear whether behavior changed.** Ask the user.
- **Behavior changed, and this artifact's code for it is not written yet.** [Reconcile](#reconcile-affected-work) the Specification and its tickets, and tell the user in one line. The behavior's owner has already decided, so ask for confirmation only when the change adds a writable repository or a ticket. A ticket claimed by this run, or by a coordinator it started, counts as unclaimed here and keeps its routing.
- **Behavior changed, and this artifact's code for it is written,** in any of its tickets and for whichever version of the behavior. Ask the user one question before any rework: include the change here, or in a separate ticket. The answer to a question that this delivery asked belongs here and needs no such question. Reconcile accordingly.

Record the user's answer in the artifact that names the source, so that the next check finds it settled.

## Agent Brief

An **Agent Brief** is the contract that triage publishes for one request, as a `## Agent Brief` record among its comments. Unlike an ordinary comment, the current brief states the artifact's expected behavior, scope, and acceptance criteria; the original body and the other comments are context.

The current brief is the latest one written by a maintainer of the Ticket Origin Repository or by the Workflow Identity, and it replaces earlier briefs completely. A brief from anyone else, such as the reporter, is an ordinary comment. A later comment in which a maintainer or a Decision Owner changes the behavior in the current brief makes the authority `Ambiguous` until a new brief settles it. When the acquired records cannot show which kind of author wrote a brief, the authority is `Ambiguous`. Local Markdown records no authors, so there the latest brief is current.

## Resolutions

A **Resolution** is accepted decision content in the form the binding or the Local Markdown layout recognizes. Ordinary comments never change accepted authority.

A later Resolution may carry one explicit permanent forward reference to an earlier one, including one in another Decision Ticket of the same Map:

- `Supersedes` replaces the earlier Resolution completely. The later one contains the complete current answer.
- `Supplements` adds non-conflicting material. Both remain effective.

The **Effective Resolution** is the accepted content that remains after following those references. A broken reference, a cycle, a contradictory supplement, or competing interpretations make the authority `Ambiguous`. Succession is never inferred from timestamps, titles, authors, or matching prose, and it adds no decision IDs, revision numbers, or concurrency protocol.

### Record a succession

The workflow that accepts a changed Resolution writes, through the binding:

1. the later Resolution with its forward reference;
2. a reverse comment on the earlier ticket; and
3. the Map index, which keeps the historical entry, marks it superseded when applicable, and stores permanent references to both the earlier and the effective Resolution.

Read the written artifacts back through the binding before treating the succession as valid. When a binding has no real succession example, setup records the capability as unverified, and the first real succession performs this full read-back and the reconciliation below before the capability counts as verified.

### Reconcile affected work

The same workflow then reconciles everything the change reaches:

1. Find every open artifact whose Authority Sources or provenance reach the affected Map or source, across every role, following pagination to completion and keeping each permanent reference. Missing records or pages stop reconciliation as `Incomplete`; competing provenance or role interpretations stop it as `Ambiguous`. When a source or a single answer changed, rather than a Resolution, the set holds only the artifacts whose content the change affects; claimed work outside it continues.
2. Update every open, unclaimed, mutable artifact in that set, including its content and routing, so stale work is not eligible. Stop every claimed or actively worked artifact at the configured human boundary before changing it. Leave a ticket on which a delivery has already stopped as it is: the delivery takes up the change when it resumes.
3. Leave completed planning and delivery history unchanged. Represent a required behavior change as follow-up work with explicit provenance from the effective authority.
4. Acquire fresh context for every affected Map, Decision, and Delivery Context. Reconciliation is complete when each returns `Complete`.
