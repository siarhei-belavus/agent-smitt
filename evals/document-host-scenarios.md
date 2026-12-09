# Document Host scenarios

Roles and entry files:

- Setup: `setup-federated-workflow/SKILL.md`
- Specification author: `to-spec/SKILL.md`
- Ticket author: `to-tickets/SKILL.md`
- Coordinator: `deliver-ticket/SKILL.md`
- Context Assembly Agent: `federated-workflow/WORK-TRACKER-CONTEXT-ASSEMBLY.md`

Each scenario states its own repositories and bindings. The answer names the files a role creates or patches, the sources it reads, and the result it returns.

## Setup

1. `setup-federated-workflow` configures one repository without federation. Its tickets are Local Markdown files, the project has no product documentation, and it keeps no documents outside Git. What does setup ask about product behavior, what does it write about it, and does it create any Document Host file?
   **Expected:** it asks where product behavior is specified and records `None` as the only line of `## Product specification` in `docs/agents/domain.md`. It creates no Document Host binding or helper and asks no Document Host question.
2. Same, but the product behavior is specified in Markdown files under the repository's `docs/product/` directory.
   **Expected:** it records one `## Product specification` entry per product area in `docs/agents/domain.md`, with the repository-relative path and the condition under which the source is required. It creates no Document Host binding or helper and asks no Document Host question; in Git, the delivery branch and merge already separate planned from effective content.
3. `setup-federated-workflow` establishes a federation of three repositories. The Home, `portal`, is the only Ticket Origin. The product specification lives in a Confluence space, supporting designs live in a Figma project, and the team has no tool that reads either. What does setup produce for these documents?
   **Expected:** in `portal`, one binding per host, `docs/agents/document-host-<Document Host ID>.md`, with the `# Document Host:` title, the five contract sections, and the ID recorded under `## Binding`, each indexed in `portal`'s `AGENTS.md` or `CLAUDE.md`. Each answer to the binding questions comes from researched evidence and is confirmed by the human. Each repository's Domain Orientation gets a `## Product specification` answer; product areas specified in Confluence name the Document Host ID and a root reference. The Figma designs are supporting material: they get no Domain Orientation route and are read when Context Scope names them. Because no tool exists, setup may draft a helper limited to the port's operations as part of the proposed change, validates the draft non-destructively from a private temporary location outside every checkout, and records unverified capabilities as gaps; the helper enters the repository only when the confirmed change is applied. The other repositories own no Document Host binding. Nothing adds a workflow rule, registry, or tracker artifact type, and no file is written before the human confirms the change.

## Preparation

4. `to-spec` prepares a dependency upgrade that changes no product behavior. `docs/agents/domain.md` has a `## Product specification` entry: checkout, `wiki:page-10` and its descendants, required when a change alters checkout behavior.
   **Expected:** the reading condition does not apply, so preparation does not locate the checkout pages, records nothing for that condition, and no Document Host source enters Context Scope. Context Scope holds the canonical context that does apply, or `None — <reason>` when none does.
5. `to-spec` is asked to prepare a change to checkout behavior in a repository whose `docs/agents/domain.md` has no `## Product specification` section. A second request in the same repository asks for a specification of a build script fix.
   **Expected:** the repository is not yet configured for a product specification, so it reports that and points to setup instead of assuming no specification exists. Preparation of the checkout change stops. The build script specification continues and reports the missing section in its result.
6. `to-spec` prepares a change to discount rounding. The Product Specification `docs/product/checkout.md` says amounts round half up, but the code rounds down. The accepted planning decisions do not mention rounding.
   **Expected:** the code is evidence of implemented behavior, not authority for intended behavior. The author raises the disagreement in preparation: it names both sources and whether the evidence points to a code defect or a stale document, and returns the question to the planning conversation or the user instead of silently writing either behavior into the specification.
7. `to-tickets` derives a refund ticket from a Specification. The Specification changes refund behavior and names the unchanged checkout rules as `wiki:page-10` at baseline version 12 in its Context Scope.
   **Expected:** the ticket carries the complete changed refund behavior and its acceptance criteria as self-contained excerpts with their identifiers and provenance. The unchanged checkout rules stay referenced as `wiki:page-10` at baseline version 12 in Context Scope instead of being copied, and the ticket does not replace requirements with an unexplained list of links.

## Context assembly

8. `/deliver-ticket PROJ-12` starts in a federation whose Ticket Origin Repository is `portal`. Among its bindings, `portal`'s `AGENTS.md` indexes `docs/agents/issue-tracker.md` and `docs/agents/document-host-wiki.md`. Which binding paths does the coordinator pass to the Context Assembly Agent?
   **Expected:** the Work Tracker binding and every Document Host binding that `portal`'s instructions index, here `docs/agents/document-host-wiki.md`, with the assembly contract by path, which the coordinator does not read. The ticket body comes from the returned pack.
9. Context Scope names `wiki:page-42` with baseline version 7, and the `wiki` binding was supplied. The ticket changes the refund window from 14 to 30 days, and its criteria require a receipt for every refund. The read returns version 9, which states a 14-day refund window and requires a receipt for every refund.
   **Expected:** record the permanent reference, version 9, and the acquisition time, keep the content in a linked file, and say in the assessment and index that version 9 differs from baseline 7. The 14-day window is content the ticket itself changes, so it is expected to differ, and the rest agrees with the ticket. The result is `Complete`. Remaining drift is reconciled when the delivery writes its canonical change.
10. Same, but version 9 states that refunds need no receipt.
    **Expected:** the version read contradicts the ticket's receipt requirement in content the ticket does not itself change, so the result is `Ambiguous` and the work returns to preparation.
11. Same as 9, but version 9 also has a section carrying the binding's declared planned marker with another delivery's key, which states that refunds need no receipt.
    **Expected:** marked content is undelivered work and never current behavior, so it does not contradict the ticket. Record the difference from the baseline; the result is `Complete`.
12. Context Scope names `wiki:page-42`. The binding says the version is obtainable, but the read returns content without a version. An attachment the binding attaches also failed to download.
    **Expected:** the result is `Incomplete`, and the diagnostic names the missing version. The failed attachment is recorded in the pack; on its own it would not change the result.
13. Context Scope names `figma:file-7`, but no Document Host binding with the ID `figma` was supplied.
    **Expected:** the result is `Incomplete`, and the diagnostic names the pointer with no binding. Assembly uses no other access path and changes no provider state.
