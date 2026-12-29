---
name: to-tickets
description: Split settled planning authority into tracer-bullet delivery tickets.
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets** — tracer-bullet vertical slices, each declaring the tickets that **block** it.

Read [planning artifact contracts](references/bundled/federated-workflow/PLANNING-ARTIFACTS.md) first. Wherever a step invokes Context Assembly, run it through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md).
Use the configured Work Tracker, Routing Label mapping, and Domain Orientation when their bindings exist; preserve standalone Local Markdown behavior when they do not.

When `docs/agents/team.md` exists, read [open decisions](references/bundled/federated-workflow/OPEN-DECISIONS.md) before step 1. A question this skill would return to clarification is then an Open Decision, which the user answers or passes to its owner. Work that step 1 returns to planning or `to-spec` is not.

## Process

### 1. Gather context

Work from accepted authority already in the conversation, a supplied reference, or both. A settled conversation or plan needs no Wayfinder Map.

For a Work Tracker Specification, including a Map that is also the Specification, invoke the shared Context Assembly contract with the Ticket Origin Repository, `Decision Context`, and the Specification's permanent reference. For a local spec path, invoke the same shared contract with the repository, `Decision Context`, and its permanent Local Markdown reference. Accept only `Complete` and retain the returned file path unchanged. Use accepted planning Resolutions, Domain Model Deltas, and architecture decisions as authority rather than background summaries. Do not repeat provider reads. Return conflicts between conversation and durable authority to clarification instead of choosing one.

For a small change, the reference may be a ticket or document that people maintain, such as a business story, on the Work Tracker or a Document Host. Load it the same way, with its own permanent reference, and publish nothing until it is ready under [source authority](references/bundled/federated-workflow/PLANNING-ARTIFACTS.md#source-authority). On its own it is a source for exactly one ticket, besides a holdout ticket that the user asks for, with the proposals the [composition invariants](references/bundled/federated-workflow/PLANNING-ARTIFACTS.md#composition-invariants) allow shown in step 4. When the work needs several tickets or a technical decision that nobody has settled, publish nothing and return it to planning or `to-spec`.

Context gathering is complete when every selected source is accepted authority and every requested Context Assembly gate has passed.

### 2. Explore the codebase (optional)

If needed, inspect the current code only to understand and faithfully narrow the accepted source authority. Ticket titles and descriptions should use the project's domain glossary vocabulary and respect ADRs in the area you're touching. Apart from the proposals step 1 allows, this transformation must not discover or introduce a new implementation decision, seam, repository, validation method, or refactor; return an insufficient source to clarification or planning.

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but complete path through every layer (schema, API, UI, tests): a vertical slice, not a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is small enough for one agent to implement and verify in a single focused session
- Carry every source Implementation Decision and architecture decision relevant to the slice inside What to build. A decision that constrains only other slices stays in the Specification, which the ticket names as its Authority Source
- Carry every source Testing Decision relevant to the slice, including its settled seams, selected test approaches, and nearest prior art
- Carry source acceptance criteria under the [shared criterion contract](references/bundled/federated-workflow/PLANNING-ARTIFACTS.md#acceptance-criteria). When a criterion spans slices, state each slice's contribution and assign the remaining end-to-end acceptance to an identified delivery ticket before publication. A partial slice does not satisfy the whole criterion.
- When an accepted prototype defines behavior whose end-to-end check moves to another ticket, name the acceptance owner in the receiving ticket. In its acceptance criterion, cite the exact approved prototype state and specify the user action and observable expected result. Include the viewport or other starting conditions only when they affect acceptance.
</vertical-slice-rules>

Give each ticket its **blocking edges** — the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

For each proposed slice, derive the complete executable contract from its source:

- narrow Repository References to the minimal complete set;
- give Repository Scope a non-empty writable subset of Repository References;
- narrow Context Scope without reducing any relevant Domain Model Delta; and
- copy every created, changed, or materially relied-on cross-repository Settled Seam from Testing Decisions.

Run the loaded Source authority and Composition invariants, including the neighbouring work search when `docs/agents/issue-tracker.md` exists, as a preflight. If either fails on anything but a step 1 proposal for a ticket made directly from a source that people maintain, return to clarification or planning instead of publishing the ticket.

Classify each proposed artifact through the confirmed provider mapping and validate it under the shared source-authority and composition contracts. Do not invent planning authority or relationships to make direct settled authority publishable.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change — rename a column, retype a shared symbol — whose **blast radius** fans across the whole codebase, so no independently green vertical slice can contain it. Sequence the migration as a coordinated cutover: divide mechanical work into batches sized by blast radius (per package, per directory) on an integration branch, then block one final integrate-and-verify ticket on every batch. Individual batches may be temporarily red; the final ticket establishes the single new form and restores green CI. Carry an old and new form together only when the source specification explicitly records approved external compatibility and its removal condition.

**Holdout checks get a ticket of their own.** When the work needs new or changed end-to-end checks, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md). In work with several tickets, put these checks in one holdout ticket that runs in parallel with the others. They run on the assembled result, so the ticket leaves the run to the Specification. A ticket whose criteria they prove says only that a holdout check exists. The exception is a scenario that one ticket completes and later tickets build on. Its check runs before them: as a separate Repository Scope entry of the completing ticket when it lives in another repository, and otherwise in a holdout ticket that keeps the run, blocked by the completing ticket and blocking the later ones.

When the work is one ticket, a check in another repository is a holdout too, as a separate Repository Scope entry of that ticket. A check in the same repository stays an ordinary part of the ticket, unless the user asks for a holdout. It then becomes a second ticket; without a Specification, the first ticket blocks it and it keeps the run.

### 4. Quiz the user

One ticket has no split to confirm. Ask only about the proposals step 1 allows, if there are any, and otherwise publish it.

For several tickets, present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets or open questions (if any) must be settled first
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Executable scope**: writable Repository IDs, relevant contexts, and cross-repository seams

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct — does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish the approved tickets in dependency order, with `needs-info` instead of `ready-for-agent` on a ticket that an open question holds:

- **Local Markdown** → write one file per ticket, numbered from `01` in dependency order (blockers first). Put the files where the repository already keeps its tickets, following its naming, or else under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, and tell the user the path. Prepend `# <NN> — <Ticket title>` to the body. Its Blocked by section names the numbers/titles it depends on. Add `**Status:** ready-for-agent` once every file is written: the files you wrote are the artifact and passed the preflight, so they need no separate read-back. `deliver-ticket` acquires Delivery Context when it runs.
- **Configured Work Tracker** → publish one mapped artifact per ticket in dependency order so blocking edges can reference durable identifiers. Use the configured native relationships and documented fallbacks. Invoke fresh shared Context Assembly with the Ticket Origin Repository, `Delivery Context`, and each exact permanent artifact reference. Apply the mapped `ready-for-agent` Routing Label only when the returned file says `Complete`.

Leave the parent issue open and unmodified.

<ticket-body-template>

## Parent

<required durable Specification reference for mapped derived delivery, or `None — standalone Task or Bug`; for a ticket made directly from a source, that source when the binding requires a parent, or `None — derived directly from its Authority Source`>

## Authority Sources

<permanent references to every governing Specification, Map, planning artifact, canonical source, or ticket or document that people maintain, or `None — this standalone Task or Bug is self-contained`>

## What to build

<the end-to-end behaviour this ticket makes work, plus complete relevant source-authorized implementation and architecture decisions and any note on harmless neighbouring work, not a layer-by-layer edit list>

## Acceptance criteria

<complete applicable criteria under the shared acceptance criteria contract, with source identifiers and provenance; include any declared manual procedure needed to verify this slice>

## Repository References

<minimal complete set of Repository Reference records>

## Repository Scope

<one Repository Scope entry per writable repository>

## Context Scope

<minimal relevant Context Scope record>

## Cross-Repository Seams

<complete applicable cross-repository Settled Seam records, or `None — <reason>`>

## Blocked by

<durable references to blocking tickets, or `None — can start immediately`>

</ticket-body-template>

Avoid additional implementation file paths or code snippets. If a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim it to the decision-rich parts instead of a working demo.

Publishing the validated tickets completes this planning skill and establishes their prepared contracts. Each eligible ticket may proceed through `deliver-ticket` or a directly authorized `implement` assignment without reconstructing planning history. Execution still verifies current eligibility and the prerequisites of its next action. Revisions preserve this publication gate and reconcile affected readiness.
