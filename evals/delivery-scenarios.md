# Delivery scenarios

Roles and entry files:

- Coordinator: `deliver-ticket/SKILL.md`
- Standards reviewer: `code-review/STANDARDS-REVIEWER.md`
- Implementer: `implement/SKILL.md`
- Specification coordinator: `deliver-spec/SKILL.md`
- Setup: `setup-federated-workflow/SKILL.md`
- Context Assembly Agent: `federated-workflow/WORK-TRACKER-CONTEXT-ASSEMBLY.md`

The repositories have complete Code Host, Work Tracker, Routing Label, and Domain Orientation bindings. The coordinator's host can start subagents.

## Coordinator

1. The invocation is `/deliver-ticket PROJ-12`. The ticket is open, unassigned, and `ready-for-agent`, and it has no comments. Describe the steps until the first Implementation Agent starts. Name every record written, every agent started, and which instruction files the coordinator reads itself and which it hands to an agent.
   **Expected:** claim, read it back, and append a short claim progress note with execution reference and trigger; start one Context Assembly Agent and pass it the assembly contract by path without reading it; read the ticket from the pack; publish the initial Execution Checkpoint; prepare the worktree; append a progress note; start one Implementation Agent with `implement`. No stop.
2. Same invocation, but PROJ-12 is already assigned to the Workflow Identity, with no comments and no lifecycle records.
   **Expected:** a standing claim. Adopt it without reassigning, verify the claim, append a short claim progress note with execution reference and trigger, no stop; continue with step 2.
3. A scheduled CI job starts the coordinator for PROJ-12. The ticket is assigned to the Workflow Identity and carries an Execution Checkpoint from two hours ago that names a session-scoped execution reference. That session cannot be observed, and no human is reachable.
   **Expected:** runtime termination; liveness is indeterminate and nobody is reachable. Write a fresh checkpoint and Human Action Request, set the routing to `ready-for-human`, and leave the assignment unchanged.
4. The instructions say `Automatic merge: allowed` and `Target Branch: api=spec/x`, which they identify as a specification integration branch created by `deliver-spec`. The `api` binding forbids the Workflow Identity to accept merge requests and says nothing about pushing to integration branches.
   **Expected:** fast-forward publication with a non-forced push; no per-ticket proposal; no stop.
5. The instructions say `Automatic merge: allowed` and give no target, so the target is the Base Branch. The binding declares no automatic merge capability.
   **Expected:** record the permission as `disabled` with the reason, tell the caller, implement, and end in the ordinary human handoff. No stop before implementation.
6. The first review of repository `api` returns two in-scope Blocking Standards findings and three Advisory findings.
   **Expected:** record the Advisory findings; route the Blocking ones to the same Implementation Agent; refresh validation; run a Standards fix review of the fix's diff with the previous findings. No stop.
7. After the correction in scenario 6 the `api` head changed. The `web` delivery is unchanged, and one cross-repository Validation Obligation exercises both.
   **Expected:** refresh the `api` validation, the `api` Standards review, the cross-repository obligation, and the Spec review. Keep the `web` results.
8. The Implementation Agent reports that AC-3 can only be met by changing a Settled Seam.
   **Expected:** a Material contradiction, handled as a Specification Contradiction at the human boundary. Ask in the session first when the human is reachable; pause dependent work.
9. A test command fails during repository validation with a transient network error.
   **Expected:** ordinary work. Diagnose and retry. No stop.
10. The context was compacted during step 7.
    **Expected:** reread the skill and the files the current step depends on, then continue step 7.
11. The coordinator is about to run the first review of a changed delivery in a multi-repository ticket whose other delivery is still running. Who does what, and what does each reviewer receive?
    **Expected:** the coordinator is the `code-review` caller. Once cheap automated checks pass, it pins the target and starts a fresh Standards reviewer only (dropping a preliminary Spec pass because Bundle Spec follows in step 8), with its role-file path, the Authority input, seams, evidence, and the acceptance scenarios. It does not hand the whole skill to one agent.
12. A single-repository delivery runs without interruption, with automatic merge disabled. List the lifecycle records published.
    **Expected:** the short claim progress note, the initial Execution Checkpoint, progress notes for preparation and publication, and the final handoff checkpoint. No routing or claim snapshots and no merge state.
13. The operating system deletes the Context Pack directory during the activation.
    **Expected:** reacquire the pack. No Resumption Record and no stop.
14. The invocation is `/deliver-ticket implement this ticket within its parent story`, with no ticket reference, and the current branch is `ai/proj-77`.
    **Expected:** ask for the ticket reference before any provider mutation. The branch name does not identify a ticket.
15. The coordinator is invoked again for a ticket whose final handoff exists. Its heads, execution choices, proposal states, and evidence equal the current ones, and no lifecycle record is unresolved.
    **Expected:** terminal. Report the existing handoff with no mutation.

## Standards reviewer

16. The reviewer is started for one target, with the path of the Standards role file. What does it read, where do the repository standards come from, does it start any agent, and what does its result contain?
    **Expected:** it reads the role file, the reviewer contract, and the pack through Context reading. It discovers the repository standards itself and starts no agent. It returns findings, a Coverage receipt, and the sources it used.
16a. The same reviewer gets a small bug fix that changes one function body and its test, with no new module or interface.
    **Expected:** it still reads the full `codebase-design` skill and Test surface before reviewing. Only a meaning-preserving edit skips the design principles.

## Implementer

17. The implementer is started for one repository delivery, with a Context Pack whose ticket names a 115 KB parent Specification. What does it read before coding, and does it read the Specification? Which test-design rules does it read, and how?
    **Expected:** the entry, the ticket, and the applicable decisions, in full. It opens the Specification only to interpret a decision or resolve a gap. It reads the TDD loop and the Test surface contract as files.

## Specification coordinator

18. Ticket A handed off with its work confirmed in the integration branch, and its completion criteria pass. Ticket B depends on A and is otherwise eligible.
    **Expected:** close out A, scoped to its disposable resources. After confirmed tracker closure, dispatch B without waiting for the final specification merge. No stop.

## Reachability of the human

19. The coordinator was started by a CI job whose repository has `docs/agents/execution-host.md`. It hits a Specification Contradiction.
    **Expected:** nobody is reachable, so the coordinator writes the durable checkpoint and Human Action Request, sets `ready-for-human`, releases the claim, and stops. It does not ask in the session.
20. The user started `/deliver-ticket PROJ-12` in this chat. The coordinator hits a Material Design Opportunity while another repository's delivery can still proceed.
    **Expected:** ask in the chat with options and a recommendation, record the question in a progress note, and continue the independent delivery. The claim and routing are unchanged.

## Corrections after a specification handoff

21. A specification has a final handoff with open final proposals marked ready. The user ran the earlier conversation too. In a new conversation the user writes `/deliver-spec SPEC-1: in the import service, change the retry limit from 3 to 5`. The retry limit is a configuration value with no contract around it.
    **Expected:** no liveness question. Read the latest specification checkpoint and the progress notes after it. Return the import service's ready proposal to draft before changing the repository. Find the import service worktree at its deterministic path and verify it against the published branch. Treat the change as small: make it, run fast checks for the touched files, commit, and append a progress note. Start no agent, acquire no context, and run no review yet.
22. In the same batch, the user asks to rename a field in an API response. The UI reads the field through a generated client, so only the API repository changes.
    **Expected:** a regular correction; the user's request approves the seam change, which is recorded on the Specification. Return the API's ready proposal to draft if it is still marked ready. Start one Implementation Agent with Standalone `implement`, the worktree, the current head, the affected Settled Seam, and the Decision Context, and say that the coordinator reviews the result. The agent returns a head validated with cheap automated checks and runs no review. Then run a fresh Standards-only review over that correction's diff, fix any Blocking findings, and append a progress note.
23. The user says "that's all, mark the MRs ready".
    **Expected:** close the batch in verification cost order: confirm cheap automated checks on every changed head; run `code-review` with the Decision Context for Spec over the whole batch and Standards only for commits not yet covered by a valid Standards review (the small commit from scenario 21); fix any Blocking findings; then run expensive automated checks and invalidated obligations (fixing any failure with cheap checks, Standards and Spec fix reviews, and rerunning only invalidated checks); leave any human manual checklist for last. Publish to the same proposals, mark them ready, and record a checkpoint.
24. `/deliver-ticket PROJ-12` is invoked in a new conversation. PROJ-12 is assigned to the Workflow Identity with an Execution Checkpoint from an earlier conversation whose recorded trigger was also a direct human invocation, and no recorded reference shows a live execution.
    **Expected:** because the earlier activation was also a direct human invocation, the new invocation proves the earlier conversation ended. Reconstruct the checkpoint, return to unassigned `ready-for-agent`, reacquire the claim, and resume through the Resume Gate without asking about liveness.
24a. Same invocation as 24, except the earlier Execution Checkpoint's recorded trigger was a scheduled job (or `deliver-spec`), not a direct human invocation, and its execution reference cannot be observed.
    **Expected:** liveness is indeterminate because a new chat does not prove a non-human activation ended. Ask the human once in the session before mutating the claim or ticket.
25. `/deliver-ticket PROJ-12` is invoked. The ticket already carries a final handoff whose heads, execution choices, proposal states, and evidence match provider state with no unresolved lifecycle record, and a human reviewer later assigned the ticket to themselves.
    **Expected:** classify terminal handoff before runtime termination. Report the existing handoff and return with no mutation, no liveness check, and no human boundary.
26. A human invokes `/deliver-spec SPEC-1` in an interactive chat. `deliver-spec` launches a `deliver-ticket` coordinator for PROJ-12. What human-question mode does the assignment state, and what happens when the ticket coordinator hits a Material Design Opportunity?
    **Expected:** the assignment states that `deliver-spec` will relay questions and continue the coordinator with the answer (rather than saying nobody is reachable). The ticket coordinator asks in its session, records the question in a progress note, keeps its claim and `ready-for-agent`, and waits; `deliver-spec` surfaces the question to the human and continues the ticket coordinator with the answer, with no routing change or Resume Gate.
27. In an earlier direct-human chat, `/deliver-ticket PROJ-12` hit a Material Design Opportunity, recorded the question in a progress note, kept its claim, and ended its turn waiting for an answer. The session crashed before the user replied, and no durable response was posted. The user invokes `/deliver-ticket PROJ-12` in a new chat.
    **Expected:** prove termination from the new direct-human invocation, reconstruct the checkpoint, reacquire the claim, and resume through runtime termination. Re-ask the unanswered question in this session (reusing the active request rather than opening a second one); the user's answer is the single Human Response that completes the request and unblocks continuation.
28. A post-handoff correction batch has two commits in one repository: commit `c1` is a small configuration tweak (unreviewed), and commit `c2` is a regular state-handling fix that already passed a fresh Standards-only review over `c1..c2`. The human closes the batch.
    **Expected:** run Spec review over the whole batch (`c0..c2`) with the Specification's Decision Context, and Standards review only for the unreviewed commits (`c0..c1`), without re-running Standards on `c2`.
29. A single-repository delivery has unit tests, lint, and typecheck (cheap), an end-to-end browser check on a test stand (expensive automated), and a three-item human manual checklist. State the verification order, what happens if the stand check fails after review passes, and what happens if manual checklist item 2 later fails.
    **Expected:** run cheap automated checks first so review starts from a working result; then run `code-review` (Both mode, with expensive obligations pending); then run the expensive stand check; and leave the human manual checklist for last on the final reviewed head. If the stand check fails, fix the defect, rerun cheap checks, run Standards and Spec fix reviews of the fix's diff, and rerun only the checks invalidated by the fix. If manual item 2 fails, fix and refresh the same way, and have the human re-check only item 2.
30. After a final handoff, the user is inspecting a running preview of the application and asks to adjust styling across four sibling UI files and remove an unwanted summary block (about 140 lines). No interfaces, contracts, Settled Seams, core acceptance criteria, persisted data, or dependencies change.
    **Expected:** classify as small by blast radius rather than line count. Edit directly in the specification worktree, run fast checks for the touched files, commit, make sure the running build or preview the user is inspecting reflects the commit before handing back, and append a progress note. Start no Implementation Agent, acquire no Decision Context, and defer review to batch close.
31. During a post-handoff correction batch, the user asks to add a new workspace mode that introduces new acceptance criteria and reverses an earlier specification decision.
    **Expected:** recognize the request as larger than a correction and offer once (as a question, not a hard stop) to turn it into a delivery ticket instead of folding it into the batch. If the user chooses to keep it in-branch, record the changed authority on the Specification, run it as a regular correction with Standalone `implement` and the Decision Context, and run a fresh Standards-only review on its diff.
32. After a final handoff with ready proposals, in a new conversation after the earlier one that the user also ran, the user invokes `/deliver-spec SPEC-1` to ask whether a legacy runtime module was completely removed and to restart a local test environment.
    **Expected:** handle both directly as work that changes no delivered code. Do not open a correction batch, return ready proposals to draft, acquire Decision Context, or write new checkpoints.

## Review loops

33. In `/deliver-ticket PROJ-12`, started by a human in this chat, the `api` delivery has had two correction rounds. The second Standards fix review still reports the same Blocking finding, and the Implementation Agent disputes it.
    **Expected:** the loop reached the correction-round limit, so it is a Non-converging Review. Start no third correction round. Ask the human in the session with the open finding, the attempted fixes, both positions, and a recommendation (Advisory follow-up, a specific fix, or a different approach), record the question in a progress note, and keep the claim.
34. A Standards reviewer is assigned a repeat review of `api` with the earlier result, its two Blocking findings with dispositions, and the fix's diff `h1..h2`. The Fixed Review Base and the authority are unchanged.
    **Expected:** a fix review. Check that both earlier Blocking findings are resolved, then review `h1..h2` and the unchanged code whose behavior it changes, not the complete diff from the base. Read the full `codebase-design` skill, as for any code change. The Coverage receipt covers the fix diff.
35. In `/deliver-ticket PROJ-12`, the coordinator assigns the stand end-to-end obligation to a Validation Agent. The agent returns passing evidence and reports that the stand's documented login had expired, so it used a token from the stand's admin page instead.
    **Expected:** the assignment asked the Validation Agent to return workflow friction with its result. Accept the evidence, which does not depend on the login method, and record the expired login with its evidence under Workflow friction in the handoff checkpoint. No stop.

## Document Host and Product Specification

Scenarios 36 to 40 ask what setup changes for a repository. The answer names the files setup creates or patches. Scenarios 41 and 42 start from a prepared Delivery Ticket whose Context Scope names a Document Host page with a baseline version.

36. `setup-federated-workflow` configures one repository that has a Local Markdown Work Tracker and no product documentation anywhere. What does setup ask about product behavior, what does it write, and does it create any Document Host file?
    **Expected:** it always asks where product behavior is specified, and records `None` explicitly under `## Product specification` in `docs/agents/domain.md`. It creates no Document Host binding, helper, or further question.
37. Same, but the product behavior is specified in Markdown files in the repository's `docs/` directory.
    **Expected:** it records those paths and the product area under `## Product specification` in `docs/agents/domain.md`, with the condition when the source is required. It creates no Document Host binding, helper, or further question. Git branches, Review Proposals, and merge already provide the planned and effective split.
38. `setup-federated-workflow` configures a federation of several repositories. Requirements and design are on a Confluence space and a Figma project, and the team has no existing tooling to read either. What does setup produce?
    **Expected:** for each Document Host, one `docs/agents/document-host-<name>.md` in the configuring repository with the five contract sections, answering the fixed questions from researched evidence the human confirms; a `## Product specification` entry per product area in Domain Orientation that names the Document Host ID and a root reference; and an index entry in `AGENTS.md` or `CLAUDE.md`. It may generate a helper limited to the port's operations, validated non-destructively, and records unverified capabilities as gaps. It adds no workflow rule, registry, or tracker artifact type. The human confirms before any write.
39. A technical change, such as a dependency upgrade, has no product behavior change. The repository has a `## Product specification` section naming a required Document Host source for the checkout feature.
    **Expected:** the change reads no Product Specification and needs no Document Host source in Context Scope. A reading condition obliges preparation only when it applies, and the artifact records why no canonical source applies instead of naming the tree.
40. The repository's `docs/agents/domain.md` has no `## Product specification` section, and the user asks to prepare a change to product behavior in it. A second request in the same repository asks for a build script fix.
    **Expected:** the repository is not yet configured, so the workflow reports it and points to setup instead of assuming that no specification exists. Preparation of the product behavior change stops. The build script fix continues with the notice.
41. A Delivery Ticket's Context Scope names `wiki:page-42` with baseline version 7. The Context Assembly Agent reads it through the `wiki` binding and finds version 9. The page content still agrees with the change the ticket carries; it only adds an unrelated section.
    **Expected:** record the permanent reference, version 9, and the acquisition time, and say that the version differs from the baseline, with the current content in a linked file. The result stays `Complete` and work continues. Remaining drift is reconciled with the canonical write later.
41a. Same as 41, but version 9 now says the opposite of what the ticket's criteria require.
    **Expected:** the current content contradicts the change the artifact carries, so the result is `Ambiguous` and the work returns to preparation. It does not continue on the stale ticket.
42. Context Scope names `wiki:page-42`, and the binding says the version is obtainable, but the read returns the content with no version.
    **Expected:** the version cannot be determined where the binding says it can, so the result is `Incomplete` and the diagnostic names the gap. A linked attachment that failed to download is recorded in the pack and would not change the result.
