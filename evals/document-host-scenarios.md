# Document Host scenarios

Roles and entry files:

- Setup: `setup-federated-workflow/SKILL.md`
- Specification author: `to-spec/SKILL.md`
- Ticket author: `to-tickets/SKILL.md`
- Coordinator: `deliver-ticket/SKILL.md`
- Specification coordinator: `deliver-spec/SKILL.md`
- Context Assembly Agent: `federated-workflow/WORK-TRACKER-CONTEXT-ASSEMBLY.md`
- Reintegration: `reintegrate/SKILL.md`
- Closeout: `closeout/SKILL.md`

Each scenario states its own repositories and bindings. The answer names the files a role creates or patches, the sources it reads, and the result it returns.

## Setup

1. `setup-federated-workflow` configures one repository without federation. Its tickets are Local Markdown files, the project has no product documentation, and it keeps no documents outside Git. What does setup ask about product behavior, what does it write about it, and does it create any Document Host file?
   **Expected:** it asks where product behavior is specified and records `None` as the only line of `## Product specification` in `docs/agents/domain.md`. It creates no Document Host binding or helper and asks no Document Host question.
2. Same, but the product behavior is specified in Markdown files under the repository's `docs/product/` directory.
   **Expected:** it records one `## Product specification` entry per product area in `docs/agents/domain.md`, with the repository-relative path and the condition under which the source is required. It creates no Document Host binding or helper and asks no Document Host question; in Git, the delivery branch and merge already separate planned from effective content.
3. `setup-federated-workflow` establishes a federation of three repositories. The Home, `portal`, is the only Ticket Origin. The product specification lives in a Confluence space, supporting designs live in a Figma project, and the team has no tool that reads either. What does setup produce for these documents?
   **Expected:** in `portal`, one binding per host, `docs/agents/document-host-<Document Host ID>.md`, with the `# Document Host:` title, the five contract sections, and the ID recorded under `## Binding`, each indexed in `portal`'s `AGENTS.md` or `CLAUDE.md`. Each answer to the binding questions comes from researched evidence and is confirmed by the human. Each repository's Domain Orientation gets a `## Product specification` answer; product areas specified in Confluence name the Document Host ID and a root reference. The Figma designs are supporting material: they get no Domain Orientation route and are read when Context Scope names them. Because no tool exists, setup may draft a helper limited to the port's operations as part of the proposed change, validates the draft non-destructively from a private temporary location outside every checkout, and records unverified capabilities as gaps; the helper enters the repository only when the confirmed change is applied. The other repositories own no Document Host binding. Nothing adds a workflow rule, registry, or tracker artifact type, and no file is written before the human confirms the change.

3a. `setup-federated-workflow` configures one repository without federation. Its only user makes every decision, and nobody else reads or writes its documents.
    **Expected:** setup proposes from completed work that both answers about the team are empty, and the human confirms. No `docs/agents/team.md` is created, and the open decisions contract is not opened.
3b. Same, but completed tickets show that an analyst writes the stories and answers questions about business rules, and testers keep test cases in the tracker. The repository has its own skill for writing test cases and another that repairs a failing end-to-end test until it passes.
    **Expected:** setup finds the project's own skills first and offers to link them under `Follows`. It proposes `docs/agents/team.md` with the roles that really decide and the documents that others read or write, and the human confirms before anything is written. The repairing skill is not changed. The file names roles and not people. Setup tells each member to name their role in their personal agent instructions with `Role in <project>: <role>`. A fact that fits no column stays in the team's documentation, with a link.

3c. Same as 3a. What does setup write into `AGENTS.md` besides the index of the bindings, and why there?
    **Expected:** one rule: before changing code of an open delivery, marking it ready, or merging it, read the correction rules of its skill unless they are in the context. It belongs in that file because the file outlives the summary of a long conversation. Setup adds no hook and nothing that only one agent runtime supports.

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
   **Expected:** record the permanent reference, version 9, and the acquisition time, keep the content in a linked file, and say in the assessment and index that version 9 differs from baseline 7. The 14-day window is content the ticket itself changes, so it is expected to differ, and the rest agrees with the ticket. The result is `Complete`. What remains is reconciled when the delivery writes its canonical change.
10. Same as 9, but version 9 states that refunds need no receipt.
    **Expected:** the version read contradicts the ticket's receipt requirement in content the ticket does not itself change, so the result is `Ambiguous` and the work returns to preparation.
11. Same as 9, but version 9 also has a section carrying the binding's declared planned marker with another delivery's key, which states that refunds need no receipt.
    **Expected:** marked content is undelivered work and never current behavior, so it does not contradict the ticket. The page is named in Context Scope, so its baseline decides, and the rule for changed Authority Sources does not apply. Record the difference from the baseline; the result is `Complete`.
12. Context Scope names `wiki:page-42`. The binding says the version is obtainable, but the read returns content without a version. An attachment the binding attaches also failed to download.
    **Expected:** the result is `Incomplete`, and the diagnostic names the missing version. The failed attachment is recorded in the pack; on its own it would not change the result.
13. Context Scope names `figma:file-7`, but no Document Host binding with the ID `figma` was supplied.
    **Expected:** the result is `Incomplete`, and the diagnostic names the pointer with no binding. Assembly uses no other access path and changes no provider state.

## Canonical writes

Unless a scenario says otherwise, the Ticket Origin `portal` has complete Code Host, Work Tracker, Routing Label, and Domain Orientation bindings and a `wiki` Document Host binding. Its `## Content format` declares the planned marker `PLANNED <key>`, and its `## Workflow Identity permissions` let the Workflow Identity create and update planned content and make its own delivery's content effective. Domain Orientation routes checkout behavior to `wiki:page-10` and its descendants, and the refund rules live in its section "Refunds" on `wiki:page-42`. The Base Branch of `api` and `web` is `main`.

### Story-branch case

`deliver-spec` delivers SPEC-7, which changes refund behavior, through integration branches `spec/spec-7` in `api` and `web`. Its ticket PROJ-31 owns the canonical update route `wiki:page-42`, section "Refunds", at baseline version 7.

14. PROJ-31 handed off with its work confirmed in both integration branches, and its completion criteria pass. `deliver-spec` applies the closeout procedure. What happens to `wiki:page-42`, and which key would planned content for PROJ-31's refund change carry?
    **Expected:** nothing happens to the page. PROJ-31's changes are only on integration branches, so it publishes nothing as effective; its handoff writes nothing to the page and its closeout neither writes the page nor runs `reintegrate`. The Specification's final handoff reconciles the page later. Planned content for this change carries the Specification's key, `PLANNED SPEC-7`, because the merge of SPEC-7's final proposals makes it effective. Dependents start after confirmed closure.
15. SPEC-7's final handoff reconciled "Refunds" as planned content carrying `PLANNED SPEC-7`, producing version 12. Then the human amends SPEC-7 with AC-12, a new refund rule, and asks for a correction in `api`. Offered a delivery ticket for the new criterion, the human keeps it in the branch, so it runs as a Regular correction. What does `deliver-spec` write to `wiki:page-42` during the amendment and the correction?
    **Expected:** nothing. Amendments of the Specification and corrections on the integration branch owe the Document Host nothing; the next reconciliation works from the authority as it then stands. The correction follows the batch rules: the ready proposal returns to draft, AC-12 is in the text of the Specification before the code changes, one Implementation Agent with Standalone `implement`, and a review of its diff in Both mode.
16. The human says the batch is done and asks for the proposals to be marked ready.
    **Expected:** close the batch in verification order, then follow step 5 of `deliver-spec`: publish, mark the verified proposals ready, and reconcile "Refunds" with SPEC-7's current accepted authority, including AC-12, as planned content carrying `PLANNED SPEC-7`. Read the current version first and compare it with version 12, the last one the delivery wrote; keep compatible changes made since, leave a contradicting change unwritten and list it as a Document Host action, and never write an older whole-page snapshot. Read the result back and record its permanent reference and version. The specification checkpoint lists the page beside the final proposals, and the remaining human actions put reintegration between merge and rollout.
17. The human merges the `api` final proposal by hand. The `web` final proposal is still open. The human runs `/reintegrate SPEC-7`.
    **Expected:** resolve the final proposals from the current state of SPEC-7's lifecycle records, the latest specification checkpoint plus the progress notes after it, and read each one's state through its repository's Code Host binding. Effectiveness is decided for the delivery as a whole, so the result stays planned: update the planned content to agree with the current accepted authority, remove no marker, report that the `web` merge is missing, read back, and append a Reintegration result to SPEC-7's coordination log. No stop.
18. The human merges the `web` final proposal by hand and runs `/reintegrate SPEC-7`, without running `closeout`.
    **Expected:** every final proposal is confirmed merged into `main`, so the result is effective: remove the `PLANNED SPEC-7` markers and replace the text SPEC-7 supersedes, read back, record the permanent reference and version, report every change beyond removing markers, and append a Reintegration result. It closes no ticket and removes no branch or worktree, and `closeout` is not required for it.
19. The human runs `/reintegrate SPEC-7` again the next day. Nobody edited the page in between.
    **Expected:** the page already agrees with the accepted authority, so nothing changes; it reports that and records the result. No stop.
20. After SPEC-7's final proposals merge, the human runs `/reintegrate PROJ-31`, the Story-branch ticket from scenario 14.
    **Expected:** PROJ-31 merged only into integration branches, so its changes become effective with SPEC-7's final proposals. `reintegrate` says so and runs for SPEC-7 instead, as in scenario 18.

### Single-ticket case

PROJ-40 changes refund behavior in `api` only, merges into `main` directly, and owns the canonical update route `wiki:page-42`, section "Refunds", at baseline version 7.

21. `/deliver-ticket PROJ-40` with default options: Target Branch `main`, automatic merge disabled. What happens to `wiki:page-42` at the handoff, and what does the handoff list?
    **Expected:** after marking the verified proposal ready, reconcile "Refunds" as planned content carrying `PLANNED PROJ-40`, without a separate confirmation because the binding permits planned writes: read the current version, compare it with baseline 7, keep compatible changes, write only the accepted scope, read back, and record the permanent reference and version. The handoff lists the page beside the proposal, and the remaining human actions in order: merge, reintegration, rollout, acceptance, and closeout.
22. Same as 21, but the binding's `## Workflow Identity permissions` say that the analyst who owns `wiki:page-42` publishes every change to it.
    **Expected:** the coordinator writes nothing to the page. The handoff lists a Document Host action that names `wiki:page-42`, the analyst, and the planned content to publish, before the merge in the remaining human actions, and still lists reintegration between merge and rollout. The completion criterion is met. No stop before the handoff.
23. Same as 21, but after PROJ-40's Delivery Context was acquired and since baseline 7, someone edited "Refunds" without a marker to say that refunds need no receipt, which contradicts PROJ-40's accepted receipt rule.
    **Expected:** reconciliation keeps compatible changes, leaves the contradicting receipt text unwritten, and writes the rest of the planned content. The handoff lists a Document Host action that names `wiki:page-42`, the conflict, and the decision it needs, before the merge in the remaining human actions. The page is named in Context Scope and not under Authority Sources, so the changed-source question is not asked. The completion criterion is met. No stop before the handoff.
24. Same as 21, but the instructions say `Automatic merge: allowed`, the `api` binding supports guarded merge into `main`, and PROJ-40 has no earlier handoff.
    **Expected:** nothing is written to the page before the merge. After the confirmed merge, the coordinator runs `reintegrate` before the handoff. It finds the final proposal and its confirmed merge in the current state of the lifecycle records, the latest checkpoint plus the progress notes after it, so the missing handoff does not stop it. It performs the whole write as effective content without a marker, reads it back, and appends a Reintegration result. The handoff does not list reintegration as a remaining action; a Document Host action it returned would be listed after the merge.
25. Same as 21, but the `wiki` binding declares no planned marker.
    **Expected:** the handoff writes nothing to the page, and reintegration after the merge performs the whole write. The remaining human actions still include reintegration between merge and rollout.
26. Weeks later the human, who merged PROJ-40 by hand, invokes `closeout` for it. The coordination log holds no Reintegration result after the merge.
    **Expected:** the delivery is not complete until reintegration has run, so closeout runs `reintegrate`. When it leaves the content effective, closeout continues. If it left content planned or returned a Document Host action, closeout reports that as the missing condition and preserves the resources needed to finish.

### Analyst-first case

PROJ-50 merges into `main` directly with automatic merge disabled. Its Authority Source is the analyst's story STORY-9. Before implementation, the analyst wrote the "Refunds" section of `wiki:page-42` with a 30-day refund window. The accepted authority of PROJ-50 now sets a 21-day window, and baseline version 7 already contains the analyst's text.

27. The analyst's section carries `PLANNED STORY-9`. What does reconciliation do at the PROJ-50 handoff?
    **Expected:** content marked with the key of an Authority Source belongs to the delivery. Reconciliation rewrites that section in place to the 21-day window as planned content carrying `PLANNED PROJ-50` instead of appending a second description, then reads back and records the version.
28. Same, but the analyst left the section unmarked. In preparation the disagreement with the code was raised, and the accepted authority states that this section describes STORY-9's undelivered behavior and that PROJ-50 replaces it.
    **Expected:** the accepted authority assigns the unmarked section to the delivery, so reconciliation rewrites it in place to the 21-day window as planned content carrying `PLANNED PROJ-50` instead of appending a second description. After the merge, reintegration removes the marker.

### Other deliveries

29. PROJ-60 changed refund wording in `docs/product/refunds.md` of `api`, its only canonical update route, and the human merged its proposal into `main`. The human runs `/reintegrate PROJ-60`.
    **Expected:** the canon is in Git, so the document changed on the delivery branch and merged with the code. `reintegrate` reports that nothing remains to do, writes nothing to any Document Host, and records the result.
