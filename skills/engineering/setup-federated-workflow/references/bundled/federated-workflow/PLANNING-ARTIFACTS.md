# Planning artifact contracts

What a published Specification, executable ticket, or Agent Brief must contain. Before authoring one, read the [planning artifact model](ARTIFACT-MODEL.md) for artifact roles and Authority Sources, and the [implementation contract](IMPLEMENTATION-CONTRACT.md) for Repository References, Repository Scope, Settled Seams, and Validation Obligations.

Every record must be verifiable from the published artifact and the resulting Work Tracker state. Prior chat, hidden invocation history, checkout layout, and private prompt structure are not authority.

## Source authority

`docs/agents/issue-tracker.md` and `docs/agents/domain.md`, when present, select the Work Tracker, [Domain Orientation](DOMAIN-ORIENTATION.md), canonical sources, and artifact owners. Git remotes and checkout layout select none of them.

Transform only the repositories, contexts, seams, validation methods, and decisions present in the supplied conversation, accepted Resolutions, canonical context, ADRs, configured bindings, or another authoritative source artifact. A missing material record or an unsettled choice goes back to discovery, planning, or the user instead of being invented.

A [living source](ARTIFACT-MODEL.md#authority-sources) is ready to derive from once no question about behavior, scope, or size is open in it, except one whose answer affects only a separable part. A question the source contained counts even when it is found late, and a question that waits for an answer is still open.

Planning proceeds around such a separable question, or one that planning itself raised and that waits for someone other than the user. The Specification or ticket names the open question where its answer belongs. A ticket whose criteria, scope, or seams the answer could change may be published but is not execution-ready; other tickets proceed.

## Planning records

### Acceptance criteria

A Specification, executable ticket, or Agent Brief states acceptance behavior in its Acceptance criteria section, under stable identifiers such as `AC-1`. Reuse source identifiers when they exist; otherwise assign them in the artifact being authored, without requiring a source rewrite. Qualify a reference to another artifact's criterion with that artifact's permanent reference, since different sources may use the same identifier. Reordering preserves identifiers.

Write each criterion in plain language with its starting conditions, action, and observable expected result. Include roles, data, errors, boundaries, and exceptions where they affect acceptance. Group criteria by user-visible or caller-visible behavior. Use short prose, and add a concrete example or reproducible manual steps beside a criterion only when an already authorized check would otherwise be ambiguous.

Specifications and derived tickets carry the complete changed behavior and its acceptance criteria. Derived criteria are self-contained, faithful excerpts of the governing authority: they carry the complete applicable behavior, exceptions, and declared manual procedure, with source identifiers and provenance. A reference alone does not replace the instructions needed to perform the check, and product requirements are never reduced to an unexplained list of links. The one exception is a Validation Obligation's link to its scenario document. Unchanged canonical context is referenced by a Context Pointer to its document or section, with the baseline version for a Document Host pointer, instead of being copied. A derived ticket keeps its source's baseline version: the Context Assembly read during planning compares versions and does not move that baseline.

### Context Scope

Context Scope is the complete artifact-relevant set of:

- Context Pointers, in either form of [Domain Orientation](DOMAIN-ORIENTATION.md#domain-orientation): `<Repository ID>:<path>` or `<Document Host ID>:<permanent reference>` with its baseline version; and
- accepted [Domain Model Deltas](../domain-modeling/DOMAIN-MODEL-DELTA.md) that govern the artifact.

Every pointer and delta owner resolves through a Repository Reference, and a Document Host pointer through the Ticket Origin Repository's Document Host binding. Only the sections Context Scope names are requirements; an ordinary link in prose is reference material. When a Domain Orientation reading condition applies, preparation locates the governing documents and names them in Context Scope, or, when none of them governs the change, adds a Context Scope line `None — <reason>` for that condition alongside any other pointers. A condition that does not apply needs no record. A reading condition never makes Context Assembly read a whole tree. Write `None — <reason>` as the whole Context Scope only when no canonical context applies, never to bypass unresolved product language.

Effective planning language is the oriented Canonical Context Documents plus the accepted Domain Model Deltas of the current effort, in that order. Promote every relevant delta without reducing its meaning.

Before publication or revision, use `domain-modeling` in output-only mode for accepted domain-language or architecture decisions whose documentation destination is unresolved, including decisions supplied as conversation prose. Carry the resulting documentation obligations through the Delta routes and the composition invariants below. This classifies accepted decisions; it grants no design authority and no canonical write authority during planning. Ordinary implementation choices need no canonical record.

A canonical update the work owes, such as a Product Specification update, is recorded and carried the way a Delta's route is: the Specification or ticket names it among its documentation obligations with its route and the sections it changes. A Product Specification update is such a route on either host; only the form of the route differs, `<Repository ID>:<path>` in Git or `<Document Host ID>:<permanent reference>` with its baseline version on a Document Host. An update becomes effective only when the whole delivery merges into the Base Branch, so a part that must become effective earlier is delivered as its own ticket that merges directly into the Base Branch, outside the ticket set that `deliver-spec` schedules into the Specification's integration branches.

### Dependency

A dependency is a durable Work Tracker reference represented through the configured native blocking relationship or its fallback. When an artifact requires the field and has no dependency, write its `None — <reason>` form.

## Composition invariants

- A specification carries the complete confirmed solution-level Repository References, has no Repository Scope, and grants no write authority beyond a [check that runs only after the merge](HOLDOUT-CHECK.md#plan). Its Testing Decisions are the sole owner of all repository-local and cross-repository Settled Seams.
- An executable ticket or Agent Brief carries the minimal complete Repository References required by its writable scope, Context Scope, repository-backed Validation Sources, and explicit read-only authorities.
- Ticket creation narrows Context Scope and Settled Seams from source authority. It performs no new discovery or design beyond the proposals and the search below.
- A small change needs no Specification. One executable ticket may derive directly from a living source when it names that source and carries the complete contract itself. When the source omits the repository, the existing seam, or the verification, propose them for the user to settle before publication.
- Every relevant requirement, constraint, exception, accepted decision and rationale, Domain Model Delta, architecture decision, Settled Seam, Validation Obligation, and provenance record survives transformation at full fidelity. A Delta's route survives with it, and so does the route of a canonical update. Exactly one executable ticket owns each unapplied canonical route. For a route in Git, the outcome in its Repository Scope entry says what changes in which document.
- Portable repository descriptors, Context Pointers in either form with the baseline version of each Document Host pointer, canonical artifact pointers, and Settled Seam locations are durable contract data, not stale implementation-path guidance.
- **Neighbouring work.** When `docs/agents/issue-tracker.md` exists, before a ticket becomes ready, search open tickets and the unmerged branches of the repositories in scope for work that changes the same behavior or code, or touches the same feature closely enough for a reader to ask, linked or not. When both results cannot hold, the overlap is an unsettled choice. When they can but one must come first, it is a dependency. Otherwise it is harmless: say why in What to build.
- **Holdout check.** Read [holdout check](HOLDOUT-CHECK.md) when the work needs a new or changed end-to-end check and has several tickets under a Specification, or when that check can run only after the merge or lives in a repository without product changes. Read it also while the number of tickets is not known, and when the user asks for a holdout. The implementer writes any other end-to-end check with the code, as an ordinary part of the ticket. An end-to-end check exercises the assembled product through the surface its users see. A test that runs one service of a larger product, with containers or stand-ins for the rest, is an ordinary test of that service, even when the repository calls it e2e.
- **Pass through the product.** When users can notice the change, a Validation Obligation owned by an agent covers the [pass before the handoff](EVIDENCE.md#before-a-person-accepts) and names the environment it needs, or says that none is known, which leaves the ticket ready. A manual check by people comes in addition.
- A Routing Label that asserts execution readiness is applied only after the complete public executable artifact and its dependency state satisfy these invariants.

## Readiness is proven at publication

The publishing or revising workflow owns the readiness proof. Before publication or revision, check preservation in both directions: account for every applicable source fact in the output, and ground every output requirement and decision in accepted authority. Concise stories and summaries do not replace complete criteria or technical records. Use effective decisions, keep their provenance and history, and reconcile superseded wording only within the authorized revision scope. This check produces no extra published artifact or coverage matrix.

Execution then works from the prepared contract. It checks current eligibility and the prerequisites of its next action without repeating this audit, and it still reports any missing requirement, conflicting authority, or unsafe state it discovers. The workflow that accepts changed authority owns [reconciliation](RESOLUTIONS.md#reconcile-affected-work) and the removal of stale readiness before affected execution continues.
