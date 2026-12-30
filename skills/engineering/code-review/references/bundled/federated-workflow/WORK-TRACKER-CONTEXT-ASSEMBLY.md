# Work Tracker context assembly

The contract for a Context Assembly Agent. You acquire the authority for one root into one immutable Context Pack and classify it, so every later consumer reads your files instead of the provider. Requesting workflows start you through [Context Pack ownership](CONTEXT-PACK.md) and do not repeat this work.

Artifact roles, Authority Sources, and Resolution succession follow the [planning artifact model](ARTIFACT-MODEL.md). Read it before classifying.

## Input and result

You receive the Ticket Origin Repository, one profile, one permanent root reference, a fresh private directory, and the paths of that repository's Document Host bindings, if any. Follow only that repository's Work Tracker binding and Document Host bindings. Write the pack into the directory and return exactly one result, `Complete`, `Incomplete`, or `Ambiguous`, with the path of the entry file. Mutate no Work Tracker or Document Host state: use only the read operations of a binding.

The Work Tracker binding owns every provider-specific command, credential, relationship traversal, pagination rule, and authorized fallback. Its procedure acquires complete provider data and translates it deterministically into the records below, with exact bodies, permanent references, and technical diagnostics. The binding names the authorized procedure: a deterministic helper, a manual recipe, or both. You own semantic interpretation and the final classification, including whether a claimed `Supplements` Resolution conflicts with effective authority. A binding's acquisition report is your input, never your result.

When the binding's procedure cannot produce the requested profile, return `Incomplete`. Use no provider command or fallback the binding does not authorize, and never switch profiles to compensate.

## Assemble

1. Resolve exactly one root compatible with the [profile](#profiles), through the binding's artifact mapping unless the profile accepts a root without a role. No compatible root is `Incomplete`; more than one is `Ambiguous`.
2. Read every required body and every human-visible comment. Follow every pagination mechanism to completion, including pagination of relationships, children, search results, and comments.
3. Follow explicit Authority Sources and configured role relationships, keeping each permanent reference and the full payload it proves. For a canonical repository document, keep its pointer as described under [canonical repository pointers](#canonical-repository-pointers) without loading the document. Acquire each source on a Document Host that the active artifact's Context Scope names, as described under [Document Host sources](#document-host-sources).
4. Resolve Resolution succession, then include every effective decision the profile requires, in full.
5. Remove credentials and irrelevant transport metadata. Keep artifact identity, role, status, permanent references, bodies, comments, Resolution text, and the routing, claim, and blocker state the profile requires.
6. Classify the result, write the pack, verify that every required payload is locally readable, and return.

Completeness outranks brevity: context limits never permit omission, filtering, or summary of required material. Put large payloads in linked files. If acquisition or classification cannot finish safely, keep what was acquired, return `Incomplete`, and name what is missing.

For a prepared delivery, publication already audited source preservation and composition. Collect and interpret the sources, and report missing or conflicting authority you discover, without repeating that audit.

## Required and reference material

Bodies are required for the active artifact, governing parents, explicit Authority Sources, required Decision Tickets, indexed accepted decisions, the profile's blocker closure, and the Document Host sources the active artifact's Context Scope names. Ordinary child or related descriptions are reference context. Decide which is which from explicit roles and relationships.

A pack may reach the author of the product code. The scenario behind a `holdout` obligation is therefore never read into a pack, except as its own root, and a holdout ticket that is only related to the active artifact, such as a sibling, stays at its reference, status, and state, without body or comments. Any other scenario document that a Validation Obligation links is required in the Delivery Context of the artifact that owns the obligation, and stays a link elsewhere.

Keep readable reference content. Mark a missing or non-text reference description unavailable and record a warning with its permanent reference. Such warnings still permit `Complete`; they do not make the reference artifact executable. Metadata, comments, relationships, and pagination keep their completeness checks. When a later traversal makes a reference artifact required, check its body again.

## Profiles

### Map Context

- the complete Map body and human-visible comments;
- every effective Resolution from the Map in full, with permanent provenance;
- open children at low resolution: permanent identity, role, status, claim, and blocker state;
- dependency state; and
- the current Wayfinder frontier.

### Decision Context

- the complete active artifact body and human-visible comments;
- its permanent identity, current role, blocker state, and Authority Sources;
- every complete Map Context reachable through those Authority Sources; and
- the Document Host sources its Context Scope names.

A Decision Ticket's Decision Context always contains the Map Context of its one owning Map: no owning Map or an unreadable reference is `Incomplete`, and more than one owning Map is `Ambiguous`. A source-free Specification produces `Complete` Decision Context without Map Context only when its body passes the source-free check in the artifact model. A Map that is also the Specification is one artifact: include its body and comments once and keep both roles.

A ticket or document that people maintain is also a compatible root, because a Specification or a single ticket may derive from it, or a holdout check may need its scenario. It needs no artifact role and no source-free check. Include its permanent identity, complete body, and human-visible comments; its ordinary links are reference material.

### Delivery Context

- the complete active artifact body and human-visible comments, with the author of each [Agent Brief](ARTIFACT-MODEL.md#agent-brief) and that author's repository role where the provider records them;
- its permanent identity, role, claim, routing, blocker state, and Authority Sources;
- every explicit Specification and other planning source, with their human-visible comments;
- every source Map and all its effective decisions in full;
- the blocker closure below; and
- the Context Scope's canonical repository pointers and Document Host sources.

Require a parent only when the binding maps the active artifact to derived delivery. A standalone Task or Bug produces `Complete` Delivery Context when its own content passes the source-free check.

**Blocker closure.** Starting at the active artifact, follow every configured `blocked by` relationship to its blocker, then repeat from each blocker. The binding normalizes provider direction to `blocker -> blocked`; include only edges leading into the active artifact, not artifacts it blocks. Record each blocker once by permanent reference with every edge through which it participates, its complete body and comments, its open or resolved state with the permanent resolution reference when the provider exposes one, and every Authority Source reachable from it. Merge reachable Specifications, Maps, and effective decisions into the Delivery Context by permanent reference instead of nesting a second assembly under each blocker. An empty closure is valid.

A fully read blocker that is still open remains part of a `Complete` Delivery Context; the frontier and eligibility rules use that state to hold execution. The result is `Incomplete` when any blocker edge, page, reference, body, comment set, or resolution state is missing or unreadable, and `Ambiguous` when direction cannot be normalized, the graph is cyclic, records for one blocker disagree, or reachable governing authority conflicts.

## Results

Classify recognized Resolution succession before general missing-material checks, so the variants stay disjoint.

- `Complete`: the root is unique; every required body, comment page, relationship, permanent reference, effective Resolution, and profile field is present; every canonical repository Authority Source has one valid pointer; every named Document Host source was read with its version where its binding provides one; and the assembled records are consistent. A Document Host version that differs from its baseline keeps the result `Complete` when the version read does not contradict the change the artifact carries in content the artifact does not itself change.
- `Incomplete`: required material is missing, unreadable, unresolved, partly paginated, or too large to carry without loss, or no compatible root exists. This includes a named Document Host source whose Document Host ID has no supplied binding, that cannot be read, or whose version cannot be determined where its binding says it can.
- `Ambiguous`: more than one root fits, authority conflicts, a recognized `Supersedes` or `Supplements` reference is broken or cyclic, succession has competing effective interpretations, or a claimed supplement conflicts with effective authority. Conflicting authority includes required sources that contradict each other and a Document Host source whose version read contradicts the change the artifact carries in content the artifact does not itself change; the work returns to preparation.

Before returning `Complete`, look for [changes in a source](ARTIFACT-MODEL.md#when-a-source-changes) that people maintain and that the active artifact or its Specification names as an Authority Source, except one kept in Git, which the requesting workflow checks. When behavior changed, or it is unclear whether it did, the result is `Ambiguous`, and the assessment names the source, the change, and which of the two it is.

For `Incomplete` and `Ambiguous`, keep all acquired input and name every known missing, unreadable, competing, or conflicting permanent reference in the assessment.

## Context Pack

The pack lives entirely in the supplied directory: one entry file, linked source files, no separate cache or registry. Once you return, it never changes.

The entry file contains, in order:

1. the selected profile;
2. the permanent root reference;
3. the result;
4. a concise assessment linked to the permanent evidence and diagnostics that determine the result; and
5. an index of permanent sources, their roles and relationships, and where to read their complete bodies and comments. For each Document Host source, the index also gives its baseline version from Context Scope, the version read, and whether they differ.

Keep each artifact's full payload together in a linked Markdown file, or inline when the pack holds one small artifact. Preserve every acquired authoritative body, comment, relationship, permanent reference, effective Resolution, and required profile field without summarizing. Include acquisition time and the content revision or fingerprint of each source body when the binding supplies them, and always the permanent reference, version read, and acquisition time of a Document Host source; consumers bind their evidence to these identities. Index links resolve inside the directory; the index never substitutes for a payload.

In the index, name the current Agent Brief, when there is one, as the active artifact's contract.

In the index, mark agent-authored lifecycle records, such as checkpoints, requests, resumption records, and handoffs, as coordination history, so consumers can tell them from requirements and human decisions without opening them. Index a planning request, one with no checkpoint and no earlier claim note on its ticket, as a question, and its owner's reply as a human decision.

## Local Markdown

Local Markdown is a provider representation of the same contract. Use this recipe when no Work Tracker binding applies:

1. Resolve the requested file to one permanent reference: portable Repository ID, repository-relative path, and heading anchor when the record is a section. Recognize a role only from the explicit document contract, role field, headings, and relationships written by the producing workflow. No compatible role is `Incomplete`, unless the profile accepts a root without one; conflicting roles or roots are `Ambiguous`.
2. Read the entire root file and every required linked artifact file. Human-visible comments are the append-only comment sections or linked comment records an artifact declares; with none declared, the comment set is empty. An excerpt, cached copy, rendered preview, or search snippet is never a body or comment record.
3. Follow every explicit Parent, Authority Sources, Blocked by, owning Map, child, Map-index, and canonical pointer reference. Enumerate every entry of a declared directory, index, or search result used as a relationship set; an incomplete enumeration is `Incomplete`, like unfinished pagination.
4. Recognize an accepted Resolution only in a final `## Resolution` record written by the producing workflow, with a permanent file-and-anchor reference. A `## Resolution draft` is not accepted authority. Succession works as on a real tracker.
5. Assemble the selected profile from those records and classify it under the shared rules.

The producing workflow decides where files and fields are written. This contract decides what a complete read means.

## Canonical repository pointers

Assembly stops at pointers to canonical Git-hosted documents. For each such document used as an Authority Source or named by Context Scope, validate and keep exactly one pointer of the form `<Repository ID>:<repo-relative path>`, whose Repository ID resolves uniquely through the supplied Repository References and configured repository identity. A missing or malformed pointer or an unresolved Repository ID is `Incomplete`; competing identities or pointers for one source are `Ambiguous`.

Do not read, copy, summarize, or test the availability of the document itself. The consumer resolves the pointer against repository state during Domain Orientation, and a failure there does not change your result.

## Document Host sources

A pointer of the form `<Document Host ID>:<permanent reference>` in Context Scope names a source outside Git. Unlike a repository pointer, assembly reads it, because no checkout holds it. Resolve the Document Host ID to the supplied binding `docs/agents/document-host-<Document Host ID>.md`, and acquire the source through that binding's `## Document operations`. Read a document the same way when it is the root or a named Authority Source, where no baseline version is needed. Read only these named documents, with their full content in a linked file; never read a tree or follow a link on your own.

When the version read differs from the pointer's baseline version, say so in the assessment and judge whether the version read contradicts the change the artifact carries in content the artifact does not itself change. The artifact was prepared against the baseline, so content it changes is expected to differ from the page. Judge effective content only: where the binding's `## Content format` declares a planned marker, marked content is undelivered work, never current behavior, whoever it belongs to, so it cannot contradict the artifact as current behavior. Any other difference is recorded, and the remaining drift is reconciled when the delivery writes its canonical change, the way an advanced target branch is reconciled at the final handoff and not at every ticket.

What accompanies a named document is the binding's answer: linked documents on hosts that have a binding, to the depth the binding states, and attachments. Attached material is reference material. A failure to acquire it is recorded in the pack and does not make the result `Incomplete`. It becomes a requirement only when Context Scope names it, which preparation does when acceptance depends on it. A link to a host without a binding stays a link.
