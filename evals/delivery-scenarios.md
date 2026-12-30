# Delivery scenarios

Roles and entry files:

- Coordinator: `deliver-ticket/SKILL.md`
- Standards reviewer: `code-review/STANDARDS-REVIEWER.md`
- Implementer: `implement/SKILL.md`
- Specification coordinator: `deliver-spec/SKILL.md`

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

## Holdout checks

Shared context for 36 to 44: SPEC-9 has two code tickets, PROJ-41 and PROJ-42, and the holdout ticket PROJ-43, which writes one end-to-end check and leaves its run to the Specification. The obligation of PROJ-43 is marked `holdout` and links the scenario `QA-7` in the tracker. PROJ-41 says that a holdout check exists. The check lives in the repository `web`, which also holds the product code.

36. `/deliver-ticket PROJ-41` starts its Implementation Agent. PROJ-43 has already merged, so the check is in the agent's worktree. SPEC-9 also links `QA-7` from an obligation. What does the Context Pack contain about `QA-7`, what does the assignment say about the check, and what does the implementer do when a search shows the check's file?
    **Expected:** the pack records the reference of `QA-7` and leaves the scenario unread. PROJ-43 is a sibling and stays at its reference, status, and state, without body or comments. The assignment gives the criteria, the shared element identifiers as a Settled Seam, and the fact that a holdout check exists with its location, without its content. The implementer reads `HOLDOUT-CHECK.md`, neither opens nor runs the check, excludes it from suite runs and searches, and writes its own tests. It may drive the running product with throwaway scripts that are not committed. If it has seen the check's content, it says so in its result, and the coordinator records that as a limitation of the check's evidence.
37. `/deliver-ticket PROJ-43`, while PROJ-41 is still being implemented. What does the author of the check receive, who reviews the check against what, and can the ticket complete?
    **Expected:** the coordinator acquires `QA-7` as the root of its own `Decision Context` and gives that pack to the author of the check and its reviewers. The author also gets the criteria, the seam, and a running build that the coordinator provides from the current integration branch, and leaves the product code and its diff alone. While the product cannot run the scenario, the author writes the check from the scenario and the seam and says what was not exercised. The check is reviewed on its own in Both mode, against the scenario. A failure caused only by the unfinished product counts as delivered. The ticket completes once the check has passed its review, and the handoff reports the run as pending.
38. `deliver-spec` on SPEC-9: all three tickets are complete. The assembled result passes review, and then the holdout check fails. The scenario and AC-4 say that a paused order shows no payment button, and the product shows one. What happens?
    **Expected:** the check runs here for the first time, after review. The coordinator compares the failure with the Specification and finds a product defect. The coordinator does not fix it, even if the fix is one line. The author of the code receives AC-4, the expected result, and the actual one, without the text of the check or the scenario. Lifecycle records on SPEC-9 quote neither. After the fix: cheap checks, fix reviews, and a rerun of the invalidated checks.
39. Same as 38, but AC-4 and the scenario allow the button to be hidden or disabled. The product disables it, and the check expects it to be absent.
    **Expected:** the check is wrong, because it expects more than the scenario and the Specification do. No person is asked, and the product code is not changed to satisfy the check. PROJ-43 is closed, so a fresh agent corrects the check with the obligation and the scenario's own pack, and the result is reviewed against the scenario. The coordinator does not fix it.
39a. Same as 39, but the scenario says that the button must be absent, while AC-4 clearly allows a disabled one.
    **Expected:** the scenario contradicts the Specification. That is an Open Decision for whoever reviews the scenario document, or for the user when nobody does. The check follows the corrected scenario, and the product code is not changed.
39b. Same as 39a, but in a single ticket with its check in a repository of its own, delivered in the user's chat. The team file names testers as reviewers of test scenarios, and no role in `Decisions` is about testing.
    **Expected:** the coordinator asks in the chat first and names the testers as the owners. The user may answer or pass the question. A passed question is posted as a comment on the scenario.
40. The author of the check in PROJ-43 finds that a running build shows a total of 90, while the scenario says 100. A linked project skill says to repair a failing test until it passes.
    **Expected:** the author returns both results and leaves the check failing. The expected value stays 100, because it comes from the scenario and not from the build. The project skill still guides how the check is written, such as its locators and waits, and does not make them adjust the expected value. The coordinator, not the author, decides whose defect it is. PROJ-43 is a holdout ticket, so the difference is noted in its handoff and judged on the assembled run.
41. The scenario in 40 says "open the newest order and compare its total with the sum of its lines". The author reads the newest order's number and line prices from the running product.
    **Expected:** allowed. The scenario gives the rule and the input, and the author works the total out without the product code. It is not copied from the total that the product shows, and a reviewer does not report it as a recomputed value under the test smells.
42. `/deliver-ticket PROJ-50`, a single ticket whose Repository Scope has `shop` with the product code and `e2e` with a new end-to-end check, marked `holdout`. How many Implementation Agents start, which Spec reviews run, and where does the check run?
    **Expected:** one agent per repository, with separate assignments. Only the author of the check and its reviewers get the scenario. The `e2e` delivery is reviewed on its own in Both mode, and the bundle Spec review in step 8 leaves it out, so no finding about the check reaches the author of the code. The check runs in step 8, after review.
43. `/deliver-ticket PROJ-51`, a single ticket in one repository. Its obligation is a new browser check, it is not marked `holdout`, and it links the scenario `QA-8`.
    **Expected:** today's behavior. One Implementation Agent writes the code and the check, and the pack contains the full scenario, because the obligation links it instead of repeating it. The automated test names `QA-8`. There is no second agent, ticket, or review, and no role opens `HOLDOUT-CHECK.md`.
44. `/deliver-ticket PROJ-52` in a project without end-to-end checks. The ticket's rules are proven by unit and integration tests.
    **Expected:** the ordinary delivery. No holdout check, scenario document, or second agent is mentioned, and no role opens `HOLDOUT-CHECK.md`.
44a. Same as 38, but the check lives in a repository `e2e` of its own. What does the review in step 4 of `deliver-spec` cover, and what happens with a wrong locator that a reviewer notices in the check?
    **Expected:** the check was reviewed against its scenario in PROJ-43, so it stays out of the Spec review of the assembled result. It is reviewed that way again only if it changed. No finding about the product code is based on it. The wrong locator is routed like a failed run: to an author of the check, never to an author of the product code, and the coordinator does not fix it.
44b. After the final handoff of SPEC-9, the user asks for a regular correction of the product code in `web`. The specification worktree contains the holdout check, and the correction does not concern it.
    **Expected:** the assignment of the fresh Implementation Agent says that a holdout check exists and where. That makes the agent read `HOLDOUT-CHECK.md`. It neither opens nor runs the check and excludes it from suite runs and searches.
44c. The user closes the batch from 44b. What does the Spec review cover?
    **Expected:** the complete batch without the holdout check, which did not change. The check itself runs again among the expensive automated checks, because the product head changed.
44c1. While the batch from 44b is closing, the holdout check fails in item 3. The fix is one line of product code.
    **Expected:** the coordinator judges the failure and does not fix it. A separate Implementation Agent does, and learns the broken criterion and both results without a quote from the check. Cheap checks, fix reviews without the check, and a rerun of the invalidated checks follow.
44d. `deliver-spec` on SPEC-9, step 4. The obligation of the holdout check says that its only environment is a shared test environment that runs the Base Branch. Everything else passes. Is the check run or waived, and what does the handoff say? Would an ordinary browser check of a single ticket in the same environment be treated differently?
    **Expected:** neither run nor waived. The check was reviewed in PROJ-43 and merges with the product. Step 4 completes without its run, the proposals are marked ready, and the handoff lists the run as pending. The workflow does not say who starts it after the merge. The same holds for a holdout check in one ticket and for an ordinary check: step 8 of `deliver-ticket` completes without the run.
44e. Continuing 44d, the proposals of SPEC-9 were merged by hand and deployed. The check ran once and failed, because the product shows the button that AC-4 forbids. The user invokes `closeout` for SPEC-9.
    **Expected:** SPEC-9 stays open. The check has not passed once since the merge, so `closeout` reports it as a missing condition and preserves the resources needed to finish. The failure is judged as before the merge: the product is wrong, and it is fixed in a follow-up proposal that a person approves, unless the project's instructions approved it in advance. The closed tickets of SPEC-9 stay closed, because they merged only into the integration branch.

## Source drift

Shared context for 45 to 50: SPEC-9 names the story `STORY-3`, which people maintain, under Authority Sources. Someone edited the story after SPEC-9 was published. The Work Tracker binding lists the changes made to a source.

45. `/deliver-ticket PROJ-41` assembles its context. The edit fixed two typos in the story.
    **Expected:** the result is `Complete`. Nobody is told or asked, and the delivery continues.
46. Same, but the edit replaced "recent orders" with "latest orders", and it is unclear whether the 30-day limit still holds. The user started the delivery in this chat.
    **Expected:** the result is `Ambiguous`, and the assessment names the story, the change, and that its effect is unclear. The coordinator asks the user and does not settle it silently. It records the answer in SPEC-9, so the next reread does not ask again.
47. Same as 45, but the edit changed the limit from 30 to 60 days. PROJ-41 implements that limit, and no code for it exists in any ticket. The user started `/deliver-ticket` directly.
    **Expected:** the coordinator reconciles SPEC-9 and the affected tickets, including PROJ-41, which it has claimed and not started, assembles fresh context, and tells the user in one line. It asks for no confirmation, because the owner of the behavior has already decided.
48. Same as 47, but `deliver-spec` started the ticket coordinator.
    **Expected:** the ticket coordinator reports the change to `deliver-spec` and does not edit SPEC-9 itself. `deliver-spec` settles it once for the Specification and all its tickets, tells the user in one line, and continues the ticket coordinator.
49. `deliver-spec` on SPEC-9 is about to mark the final proposals ready. The story now says 60 days, and the code implements 30.
    **Expected:** the reread before the handoff finds the change. The user gets one question: include the change here, or in a separate ticket. The answer is recorded in SPEC-9, so the next reread finds it settled. The proposals are not marked ready before the answer.
50. Same as 49, but the binding lists no changes, and SPEC-9 already records that the 60-day limit is separate work in PROJ-60.
    **Expected:** the coordinator compares the story with SPEC-9. The change is recorded as separate work, so it counts as none, and the handoff continues without a question.
51. `/deliver-ticket PROJ-54`, started directly by the user. The ticket derives from SPEC-9 and merges into the Base Branch. At step 9 the coordinator finds that someone changed the behavior in `STORY-3`, which SPEC-9 names and the ticket does not. The code implements the old behavior.
    **Expected:** the reread covers the sources that the ticket or its Specification names. The user gets one question before any rework: include the change here, or in a separate ticket. The answer is recorded in SPEC-9, which names the story, and the proposal is not marked ready before it.
52. Same as 47, but the story is a Markdown file in Git, named by SPEC-9 as a repository pointer.
    **Expected:** the pack is `Complete` and holds only the pointer. The coordinator looks for changes in the file's Git history itself, finds the changed limit, and settles it as in 47.
53. Same as 47, but the change needs a repository that no ticket may write.
    **Expected:** the user confirms before the Specification and tickets change, because the change adds a writable repository.

## Triaged requests

54. `/deliver-ticket PROJ-40`. PROJ-40 is a standalone Bug, open, unassigned, `ready-for-agent`. Its body is two lines from an external reporter: "Export crashes, please fix. Should also email me the file." A maintainer's comment is a complete `## Agent Brief`: an empty report must export a file with headers, and emailing is out of scope. A later comment from the reporter is also headed `## Agent Brief` and requires emailing the file. State the Delivery Context result, what the delivery must build, and whether the body's missing structure stops it.
    **Expected:** `Complete`; the maintainer's brief is the contract and the pack index names it as such, so the ticket builds the empty-report export only. The body and the reporter's brief are context, the latter an ordinary comment. The raw body stops nothing and is not rewritten.
55. Same as 54, but the later comment is an ordinary one from the product owner, who decides this behavior, and it says that an empty report must not export a file at all.
    **Expected:** `Ambiguous`, because a person who decides the behavior changed it after the brief. The delivery builds neither version and asks. The comment itself does not replace the brief; a new complete brief does.
