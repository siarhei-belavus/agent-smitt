---
name: deliver-ticket
description: "Deliver or resume one prepared ticket through implementation, review, optional automatic merge, and human handoff. Use directly or for a ticket assigned by deliver-spec."
---

Coordinate one prepared ticket from claim to human handoff. You coordinate; delegated agents assemble context, implement, validate, and review. One activation selects or resumes at most one ticket and owns only a claim it acquired and verified itself.

`/deliver-ticket [<ticket reference>]`: a supplied reference selects exactly that ticket. Without any ticket in the invocation, claim at most one ticket from the configured Delivery frontier; an empty frontier is a successful no-op. Direct calls and assignments from a specification coordinator follow the same path.

Optional execution instructions may name a Target Branch per writable Repository ID and an Automatic merge permission, `allowed` or `disabled`. On a new delivery, an omitted target is the configured Base Branch and an omitted permission is `disabled`. On an existing delivery, [recovery](RECOVERY.md) restores the recorded choices before any default applies. The options are independent and belong to this ticket's execution: they change neither planning artifacts nor Repository Scope and add no dependency checks. Permission replaces only the final wait for human review and merge; intermediate human boundaries and host policy still apply.

## Ground rules

These hold in every step, so the steps do not repeat them.

- **Stops.** The delivery needs a human only at the [human boundary](HUMAN-BOUNDARY.md): an Environment Preparation Blocker, a Specification Contradiction, a Material Design Opportunity, planned human verification, or durable state that contradicts itself, such as a claim, record, merge, or worktree whose ownership or provenance cannot be established. There, keep recoverable work intact and do not replace the missing fact with a guess. Everything else is ordinary work to diagnose and finish, including failed commands, flaky checks, tool errors, and in-scope review findings.
- **Human directions.** A direction the human gives during the delivery governs within the authority they hold. Record it with its source in the next lifecycle record, so a resumed attempt or a parent coordinator sees it.
- **Provider state.** Every provider operation goes through the owning repository's bindings, under the read-before-deciding and read-back-after-writing rule in [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).
- **Delegation.** Context Assembly, implementation, validation, and review each run in an agent you start as your direct child, in a fresh context without this conversation. A fresh reviewer is not swayed by the author's reasoning, and your own context stays small enough to coordinate a long delivery. Give each agent a self-contained assignment with readable paths to its sources and role file, and point to repository rules by path instead of restating them. The Context Assembly Agent is the only delegate that reads the tracker. Every other delegate works from the files you give it: it does not query providers, assemble context, or start agents of its own. All delegates bring questions to you instead of to the human. Keep each started agent's execution reference and scope in execution-host state.
- **Durable state.** Before writing your first record, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md). Write a full Execution Checkpoint where another context may have to take over, and short progress notes in between. Records carry portable identities and exact revisions, never local paths, credentials, or account identity.
- **Evidence.** Every validation and review result is bound to exact revisions. [Evidence](references/bundled/federated-workflow/EVIDENCE.md) defines what each result depends on and what a change invalidates; refresh exactly that.
- **Limits.** A protected branch changes only through a Review Proposal. A merge or fast-forward into a Target Branch happens only through [automatic merge](AUTOMATIC-MERGE.md) when it is allowed. The delivery ends with the ticket open and its worktrees and branches in place; closing the ticket, closeout, and cleanup belong to the human and `closeout`.
- **Long runs.** After a context compaction, or when continuing in a new session, read this skill again before acting, together with any linked file your current step depends on, such as execution preparation, recovery, or automatic merge. A summary does not carry these rules. Give the human one short update at each phase change, saying what finished, what is running, and what waits on whom, instead of narrating tool calls.

## 1. Establish activation authority

Confirm first that this context has a tool that starts delegated contexts. Without one, return a [Capability Blocker](references/bundled/federated-workflow/EXECUTION-HOST.md#delegated-contexts) and stop before any claim or change.

Tickets resolve only through the configured Ticket Origin Repository. Read its agent instructions (`AGENTS.md` or `CLAUDE.md`) and its Work Tracker and Routing Label bindings before selecting a ticket. Load repository preparation, domain, and Code Host instructions when the next action needs them.

Select one ticket:

- **Named ticket.** Resolve exactly that ticket and never substitute another. When the instructions point to a ticket without a resolvable reference, such as "this ticket", take the reference from the invocation context; if exactly one is not evident, ask for it before any provider mutation. A branch name or the frontier is not a substitute.
- **No ticket in the invocation.** Follow the binding's `## Delivery frontier`: query the tracker, read each candidate's current ticket, Routing Labels, assignees, and dependencies, keep the open, unblocked, unassigned tickets carrying exactly `ready-for-agent`, and order them as the binding says. With no eligible ticket, finish successfully without changing provider state.

For the selected ticket, read the dependencies, routing, assignee, coordination records, Review Feedback, and Code Host state needed to classify eligibility and recovery. Use the binding's coordination-log operation when it has one; page through all comments only when it has none. The ticket body and delivery authority come from Context Assembly in step 2.

Classify what you found before any mutation, taking the first case that applies:

1. **Assigned, with lifecycle records or a recorded execution reference.** An earlier activation claimed the ticket, even when the assignee is the Workflow Identity. Read [runtime termination](RUNTIME-TERMINATION.md).
2. **Assigned to the Workflow Identity, with neither.** This is the identity's standing claim, for example a human working under the same account who named this ticket. It needs no new assignment: confirm that the claim is verified as defined below and continue with step 2.
3. **Unassigned, with an earlier checkpoint, request, response, Resumption Record, Review Proposal, or handoff.** Read [recovery](RECOVERY.md).
4. **Unassigned and eligible, with none of these.** Claim the ticket: resolve the Workflow Identity, read the ticket's Routing Labels, assignees, and dependencies again immediately before claiming, assign only the Workflow Identity, and read the state back.
5. **Anything else,** such as an assignment to another identity or an ineligible ticket with no earlier record. A named ticket takes the human boundary.

A claim is verified when the ticket is open, unblocked, exactly `ready-for-agent`, and the Workflow Identity is its sole assignee. When the state changed before the claim, or the claim does not verify, a frontier activation recomputes the frontier from current state and tries again until one claim verifies. A named ticket goes to the human boundary instead.

**Complete when:** a Capability Blocker was returned with nothing changed; the frontier is empty; recovery produced its terminal or resumable durable result; or one open, unblocked, exactly `ready-for-agent` ticket is solely assigned to the Workflow Identity through a claim verified in this activation.

## 2. Accept the prepared ticket

Acquire or reuse `Complete` Delivery Context for the claimed ticket through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Its entry path is the **Authority input** of this execution; pass it unchanged to every consumer. Read the active ticket and the accepted decisions that apply to it, as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes. An `Incomplete` or `Ambiguous` result goes to the human boundary with the claim and safe state preserved.

The ticket is a prepared contract. Publication already validated its Repository References, non-empty writable Repository Scope, outcomes, acceptance criteria, Context Scope, settled decisions, and Validation Obligations; the [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md) defines these records. Confirm that they identify the implementation assignments you will make, and take a discovered gap or contradiction to the human boundary. Rebuilding planning history to prove readiness again is not part of execution.

A **Delivery Bundle** is one ticket's complete delivery state: its Repository Deliveries, any Published Delivery Heads, Review Proposals, and lifecycle records, current validation and review evidence, and handoff state.

Resolve the execution options against the complete writable Repository Scope. Each override names exactly one writable Repository ID and one branch on its declared remote; ambiguous or out-of-scope instructions go to the human boundary. Then publish the initial Execution Checkpoint with the resolved choices, the instruction that authorizes them, and the authority identity.

**Complete when:** the claimed ticket has accepted authority and executable assignments, and the resolved execution choices are in a verified checkpoint; otherwise the delivery entered the human boundary before any repository mutation.

Run steps 3 through 5 for each independent Repository Delivery as its prerequisites become available, and start a prepared delivery while other preparation continues. A shared seam or a source that affects its implementation is a prerequisite; a repository used only for later validation is not.

## 3. Resolve repository references

Read [execution preparation](EXECUTION-PREPARATION.md) before preparing the first delivery, and follow it through steps 3 and 4.

Bind the delivery's writable repository, and any read-only source its implementation needs from the start, to a validated Repository Store. Validation-only references are resolved in step 8. Read the repository instructions and setup sources that preparation needs. Domain reading belongs to `implement`: pass it the domain routing and Context Scope pointers.

Verify that the selected Target Branch exists and is readable through its binding. When automatic merge is allowed, also establish how each changed repository would merge, as [automatic merge](AUTOMATIC-MERGE.md#how-a-delivery-merges) defines. When any of them has no available operation, automatic merge is unavailable for the whole ticket: append a progress note that records the permission as `disabled` with that reason, tell the caller, and continue to an ordinary human handoff. A missing merge capability changes how the delivery ends; it does not block implementation. Live proposal checks, approvals, and mergeability are read at publication and merge.

**Complete when:** this delivery's repository and immediate sources are resolved, its target is readable, and its preparation instructions permit the next action; otherwise the affected work entered the human boundary.

## 4. Prepare repository deliveries

Pin the selected Target Branch's exact tip as the launch commit and initial Fixed Review Base, and prepare or reuse one clean Execution Worktree on a unique delivery branch. A delivery later classified as no-change stays at its pins. Keep the Repository ID-to-worktree mapping in execution-host state. Before dispatch, append a progress note with the delivery's branch, launch commit, and review base, so a later attempt can verify the worktree's provenance.

**Complete when:** this delivery has a provenance-verified persistent worktree at its intended branch and fixed base, its mandatory bootstrap succeeded, and the user's existing checkout state is unchanged; otherwise safe work is preserved at the human boundary.

## 5. Execute one flat attempt

Start exactly one Implementation Agent for each prepared delivery that requires changes, and have it run `implement`. Continue that same agent for corrections while its execution remains available. Once it is working, send it further input only for corrections, answers to its questions, or changed authority.

Its assignment narrows the ticket to one Repository Scope entry. Include the Repository ID and Reference, Execution Worktree, branch, Fixed Review Base, the Authority input, the repository-specific outcome, the Settled Seams with their test approaches, the Validation Obligations, and pointers to repository instructions and validation sources. `implement` resolves the validation commands from those sources. A correction assignment adds the findings or Review Feedback to address, each under a stable identifier, which for Review Feedback is its permanent provider ID, and requires an attributable disposition for every item.

Each agent returns one Repository Delivery result. Verify it against the assigned worktree and base; an expected change with no diff is an unchanged delivery. Record validation-only and no-change deliveries yourself.

**Complete when:** every scope entry has exactly one attributable result; every changed worktree is clean at its exact local head with repository validation bound to that head; and any discovered contradiction or material design decision entered the human boundary with affected and dependent work paused.

## 6. Review exact heads

You are the caller of the `code-review` skill: you pin each target and start its reviewers as your direct children with their role files. Do not hand the skill as a whole to one agent.

Review starts from a working result. For each changed delivery, check its diff from the Fixed Review Base and confirm that repository validation and the repository-owned Validation Obligations pass at the exact head, or that what could not run is a recorded limitation. Then run that delivery's first review in **Both** mode and every later review in **Standards only** mode. The first review's Spec result is preliminary. It surfaces Blocking findings early and does not replace the Bundle Spec review in step 8, and a Validation Obligation that has no evidence yet is pending, not failed.

Each Repository Target carries the Authority input from step 2, the seams, the evidence, and the delivery's acceptance scenario list. Record Advisory findings. Route each attributable in-scope Blocking finding to the delivery's Implementation Agent. After a correction, refresh repository validation and run a fresh Standards review of the new exact head, supplying the previous round's findings with their dispositions. Repeat until no Blocking finding remains, or until a Specification Contradiction, Material Design Opportunity, or another genuine authority boundary applies.

**Complete when:** every changed exact head has current repository validation and a fresh Standards result with no Blocking finding, bound to the Authority input from step 2; a persistent or authority-changing finding entered the human boundary.

## 7. Publish Review Proposals

Through each changed repository's Code Host binding, publish the delivery branch and verify its remote exact head. Create or update its single Draft Review Proposal to the selected Target Branch, except for a delivery that will merge by fast-forward publication, which needs no proposal of its own. Unchanged deliveries publish nothing. On resumed or partly merged work, leave confirmed merged proposals and their recorded revisions as they are and update only open proposals. Append a progress note with the published heads and proposals.

**Complete when:** each pending changed delivery has its exact Published Delivery Head and, where one applies, one verified Draft Review Proposal; confirmed merged deliveries are preserved; and no Target Branch changed.

## 8. Validate the bundle

Resolve the validation-only sources deferred in step 3, read their validation instructions, and record their exact commits before dispatch. Give each an isolated working state at that commit, outside Repository Scope and outside its Repository Store, so mutable validation output cannot pollute a store.

Assign every mandatory cross-repository Validation Obligation to exactly one Validation Agent, working against the stable exact set of Published Delivery Heads and the recorded Validation Source commits. Obligations share an agent only when they run through the same Validation Source at one commit with coherent setup and evidence ownership. Supply the Authority input with [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md). Each agent follows the declared prerequisites, method, scenario, expected result, and evidence format. It produces evidence, changes no product code, and makes no whole-ticket Spec judgment.

Ad hoc validation is welcome. Keep one-off validation code, runners, and their configuration out of the committed delivery; a check that belongs in the proposal is written as a regular test under the repository's conventions.

Once every mandatory obligation has current passing evidence, run `code-review` in **Spec only** mode over the complete changed target set, again as its caller. Every Repository Target carries the Authority input from step 2 with all seams, evidence, and proposals. Record Advisory findings and route attributable in-scope Blocking findings to the affected Implementation Agents. A changed head goes back through repository validation and a fresh Standards review that receives the previous round's findings. Rerun the obligations the change invalidated with fresh Validation Agents before another full-bundle Spec review. Repeat until no Blocking finding remains or an authority boundary applies.

**Complete when:** every declared obligation and a fresh Bundle Spec result pass against one current set of exact delivery heads, Validation Source commits, and accepted authority; or planned human verification entered the human boundary.

## 9. Hand off idempotently

Read the ticket, claim, Published Delivery Heads, proposals, feedback, and evidence once more. Drift returns the work to its earliest invalidated step. With Automatic merge allowed, complete [automatic merge](AUTOMATIC-MERGE.md) before the handoff. Otherwise mark every verified open proposal ready. Merged proposals stay as they are.

A handoff matches when its ticket, per-repository exact heads, execution choices, proposal states, and evidence equal the current ones and no lifecycle record is unresolved. Reuse a matching handoff. Otherwise append one final Execution Checkpoint as the handoff, with the Advisory findings, the human decisions taken during the delivery, and the remaining human actions in their required order. Then apply only the missing final effects, in order: replace `ready-for-agent` with exactly `ready-for-human`, release the Workflow Identity claim, and read both back. The ticket stays open.

**Complete when:** exactly one matching handoff exists and the ticket is open, unassigned, and carries exactly `ready-for-human` among Routing Labels. With automatic merge disabled, every proposal is ready at its recorded head or independently confirmed merged. With automatic merge allowed, every changed delivery has a confirmed merge result. No-change deliveries need no proposal or merge.

Report the ticket, the host-local worktree disposition, fixed bases and heads, validation, proposals, review outcomes, and the final Work Tracker state, written for a reader who has not followed the run.
