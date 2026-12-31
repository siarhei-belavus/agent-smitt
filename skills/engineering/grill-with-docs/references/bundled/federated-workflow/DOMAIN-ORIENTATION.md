# Domain orientation

Domain Orientation is a repository-owned routing table to the canonical domain sources, ADR owners, and Product Specification an agent must use.

A Canonical Context Document is the routed `CONTEXT.md` that owns one context's domain language. A Context Map is the canonical topology of contexts and their relationships; each context entry routes to its Canonical Context Document.

An External System is an independently owned system outside the mapped product boundary. A Context Relationship is a domain handoff from one mapped context to another context or an External System.

A **Canonical Source** is a maintained document or section assigned as the owner of a class of facts. It is hosted in Git or on a Document Host and holds the same role in either place, including for domain language and architecture decisions. A **Product Specification** is the Canonical Source for the behavior of a product area, unlike a Specification, which plans a change. Supporting material such as meeting notes, research, and prototypes is not normative unless assigned. A project may have no Product Specification.

A **Document Host** is an optional configured provider of maintained documents outside Git, such as Confluence or Figma. It owns document revisions, not authority.

A Context Pointer identifies a canonical document or section in one of two forms:

- `<Repository ID>:<repo-relative path>`, a Repository-qualified Context Pointer. The Repository ID is the repository's portable identity from its Code Host binding; resolve it through that configuration, never through a local path.
- `<Document Host ID>:<permanent reference>`, with the baseline version the artifact was prepared against. The Document Host ID resolves through the Ticket Origin Repository's Document Host binding `docs/agents/document-host-<Document Host ID>.md`.

Only a Product Specification may be located on a Document Host through Domain Orientation. `CONTEXT.md` and ADRs keep their repository routing, and any document on a bound host can still be read when Context Scope names it.

Every configured repository owns `docs/agents/domain.md` with this shape:

```markdown
# Domain Orientation

## Canonical domain sources

- Context Document: `<repo-relative path>`
- Context Map: `<repo-relative path>`

## Architecture decisions

- Repository ADRs: `<repo-relative directory>`
- Context ADRs: `<routing rule or repo-relative directories>`

## Product specification

- <product area>: `<repo-relative file or directory>` or `<Document Host ID>:<root reference>` with its descendants; required when <condition>.
```

Use `Context Document` for a single-context repository. Use `Context Map` when multiple contexts need routing. Omit the unused field rather than adding an empty value.

`## Product specification` is optional and routes the Product Specification. Each entry records:

- the product area whose behavior the source owns;
- its locator: a repository-relative path to a file or directory, or a Document Host ID with a root reference such as a page and its descendants;
- when the source is required.

`None` is a valid value: a project without a Product Specification is complete. Always write it explicitly, as the section's only line. A repository whose Domain Orientation has no `## Product specification` section is not yet configured for it. Report that and point to setup instead of assuming that no specification exists. This stops only the preparation of a change to product behavior; other work continues and reports the missing section in its result. A repository without `docs/agents/domain.md` has no Domain Orientation and keeps the standalone behavior of each skill. An existing required source that cannot be read is a context gap.

Facts have one configured owner. Resolve overlaps between the Product Specification, `CONTEXT.md`, and ADRs through the mapping, never through competing formulations.

When `docs/agents/domain.md` contains `## Domain Federation`, read [domain federation configuration](DOMAIN-FEDERATION.md) before applying that section.

## Consult relevant documents

Before planning, changing, or reviewing domain behavior:

1. Follow the configured orientation and repository overviews to identify the affected concepts, responsibilities, and contracts.
2. Follow topical links and search the configured ADR directories using those concepts and their code names. Select applicable decisions and local module or API documentation instead of loading every document.
3. Read selected ADRs in full, follow supersession links to the effective decisions, and consult local documentation when its stated conditions apply.
4. Apply those decisions and constraints to the proposed work or review. Surface conflicts with code or task authority explicitly rather than silently choosing an interpretation.

Code is evidence of implemented behavior, not authority for intended behavior. A Canonical Source describes current behavior only in its unmarked content; content carrying the planned marker a Document Host binding declares is undelivered work. When a Canonical Source and the code disagree within the scope of a change, raise the disagreement in preparation instead of choosing silently: name both sources and whether the evidence points to a defect in the code or a stale document, and return the question to the planning conversation or the user. Raise a defect and a stale document alike, and treat unmarked legacy content that predates a planned marker the same way; it needs no up-front cleanup.

Orientation is complete when the applicable sources have been consulted and their constraints inform the work, or an unresolved conflict or unavailable source has been reported.

## Route documentation

Route terms and definitions to their Canonical Context Document. Route context topology, External Systems, and relationships to the owning Context Map. Route context and repository architecture decisions to their configured ADR owner. When `## Domain Federation` is present, route participants to the owning Context Map and federation-wide architecture decisions to Home.

Paths are repository-relative unless the configured federation contract requires a Repository-qualified Context Pointer. If a selected canonical owner or artifact is unavailable, report it and preserve the proposed change for routing; do not create a local substitute, duplicate canonical content, or infer another owner.
