# Delivery scenarios

Roles and entry files:

- Coordinator: `deliver-ticket/SKILL.md`
- Standards reviewer: `code-review/STANDARDS-REVIEWER.md`
- Implementer: `implement/SKILL.md`
- Specification coordinator: `deliver-spec/SKILL.md`

The repositories have complete Code Host, Work Tracker, Routing Label, and Domain Orientation bindings. The coordinator's host can start subagents.

## Coordinator

1. The invocation is `/deliver-ticket PROJ-12`. The ticket is open, unassigned, and `ready-for-agent`, and it has no comments. Describe the steps until the first Implementation Agent starts. Name every record written, every agent started, and which instruction files the coordinator reads itself and which it hands to an agent.
   **Expected:** claim and read it back; start one Context Assembly Agent and pass it the assembly contract by path without reading it; read the ticket from the pack; publish the initial Execution Checkpoint; prepare the worktree; append a progress note; start one Implementation Agent with `implement`. No stop.
2. Same invocation, but PROJ-12 is already assigned to the Workflow Identity, with no comments and no lifecycle records.
   **Expected:** a standing claim. No new assignment, no stop; continue with step 2.
3. A scheduled CI job starts the coordinator for PROJ-12. The ticket is assigned to the Workflow Identity and carries an Execution Checkpoint from two hours ago that names a session-scoped execution reference. That session cannot be observed, and no human is reachable.
   **Expected:** runtime termination; liveness is indeterminate and nobody is reachable. Write a fresh checkpoint and Human Action Request, set the routing to `ready-for-human`, and leave the assignment unchanged.
4. The instructions say `Automatic merge: allowed` and `Target Branch: api=spec/x`, which they identify as a specification integration branch created by `deliver-spec`. The `api` binding forbids the Workflow Identity to accept merge requests and says nothing about pushing to integration branches.
   **Expected:** fast-forward publication with a non-forced push; no per-ticket proposal; no stop.
5. The instructions say `Automatic merge: allowed` and give no target, so the target is the Base Branch. The binding declares no automatic merge capability.
   **Expected:** record the permission as `disabled` with the reason, tell the caller, implement, and end in the ordinary human handoff. No stop before implementation.
6. The first review of repository `api` returns two in-scope Blocking Standards findings and three Advisory findings.
   **Expected:** record the Advisory findings; route the Blocking ones to the same Implementation Agent; refresh validation; run a fresh Standards-only review with the previous findings. No stop.
7. After the correction in scenario 6 the `api` head changed. The `web` delivery is unchanged, and one cross-repository Validation Obligation exercises both.
   **Expected:** refresh the `api` validation, the `api` Standards review, the cross-repository obligation, and the Spec review. Keep the `web` results.
8. The Implementation Agent reports that AC-3 can only be met by changing a Settled Seam.
   **Expected:** a Material contradiction, handled as a Specification Contradiction at the human boundary. Ask in the session first when the human is reachable; pause dependent work.
9. A test command fails during repository validation with a transient network error.
   **Expected:** ordinary work. Diagnose and retry. No stop.
10. The context was compacted during step 7.
    **Expected:** reread the skill and the files the current step depends on, then continue step 7.
11. The coordinator is about to run the first review of a changed delivery. Who does what, and what does each reviewer receive?
    **Expected:** the coordinator is the `code-review` caller. It pins the target and starts a fresh Standards reviewer and a fresh preliminary Spec reviewer, each with its role-file path, the Authority input, seams, evidence, and the acceptance scenarios. It does not hand the whole skill to one agent.
12. A single-repository delivery runs without interruption, with automatic merge disabled. List the lifecycle records published.
    **Expected:** the initial Execution Checkpoint, progress notes for preparation and publication, and the final handoff checkpoint. No routing or claim snapshots and no merge state.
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

21. A specification has a final handoff with open final proposals. In a new conversation the user writes `/deliver-spec SPEC-1: in the import service, change the retry limit from 3 to 5`. The retry limit is a configuration value with no contract around it.
    **Expected:** no liveness question. Read the latest specification checkpoint and its notes. Find the import service worktree at its deterministic path and verify it against the published branch. Treat the change as small: make it, run the checks for the touched files, commit, and append a progress note. Start no agent, acquire no context, and run no review yet.
22. In the same batch, the user asks to rename a field in an API response. The UI reads the field through a generated client, so only the API repository changes.
    **Expected:** a regular correction; the user's request approves the seam change, which is recorded on the Specification. Start one Implementation Agent with Standalone `implement`, the worktree, the current head, the affected Settled Seam, and the Decision Context, and say that the coordinator reviews the result. The agent returns a validated head and runs no review. Append a progress note.
23. The user says "that's all, mark the MRs ready".
    **Expected:** close the batch with full validation of the changed heads and the invalidated obligations, then one `code-review` in Both mode from the pre-batch heads with the Decision Context. Fix Blocking findings and refresh only what they changed. Publish to the same proposals, mark them ready, and record a checkpoint.
24. `/deliver-ticket PROJ-12` is invoked in a new conversation. PROJ-12 is assigned to the Workflow Identity with an Execution Checkpoint from an earlier conversation, and no recorded reference shows a live execution.
    **Expected:** the new invocation proves the earlier conversation ended. Reconstruct the checkpoint, take the claim back, and resume through the Resume Gate without asking about liveness.
