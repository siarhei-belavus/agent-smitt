---
name: deliver-ticket
description: "Deliver or resume one prepared ticket through implementation, review, optional automatic merge, and human handoff. Use directly or for a ticket assigned by deliver-spec."
---

Coordinate one prepared ticket from claim to human handoff. You coordinate; delegated agents assemble context, implement, validate, and review. One activation selects or resumes at most one ticket and owns only a claim it acquired or adopted and verified itself.

`/deliver-ticket [<ticket reference>]`: a supplied reference selects exactly that ticket; without one, claim at most one ticket from the configured Delivery frontier. Direct calls and `deliver-spec` assignments follow the same path.

Optional execution instructions may name a Target Branch per writable Repository ID and an Automatic merge permission, `allowed` or `disabled`. A new delivery defaults to the Base Branch and `disabled`; an existing one restores its recorded choices through [recovery](RECOVERY.md). The options change neither planning artifacts nor Repository Scope. Permission replaces only the final wait for human review and merge; intermediate human boundaries and host policy still apply.

## Ground rules

These hold in every step, so the steps do not repeat them.

- **Stops.** The delivery needs a human only at the [human boundary](HUMAN-BOUNDARY.md): an Environment Preparation Blocker, a Specification Contradiction, a Material Design Opportunity, a Non-converging Review, planned human verification, or durable state that contradicts itself, such as a claim, record, merge, or worktree whose ownership or provenance cannot be established. There, keep recoverable work intact and do not replace the missing fact with a guess. Everything else is ordinary work to diagnose and finish, including failed commands, flaky checks, tool errors, and in-scope review findings.
- **Human directions.** An explicit direction from the user outranks this skill's defaults and procedures, within the authority the user holds and within the Limits below. Record it with its source in the next lifecycle record, so a resumed attempt or a parent coordinator sees it.
- **Provider state.** Every provider operation goes through the owning repository's bindings, under the read-before-deciding and read-back-after-writing rule in [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).
- **Delegation.** Context Assembly, implementation, validation, and review each run in an agent you start as your direct child, in a fresh context without this conversation. A fresh reviewer is not swayed by the author's reasoning, and your own context stays small enough to coordinate a long delivery. Give each agent a self-contained assignment with readable paths to its sources and role file, and point to repository rules by path instead of restating them. The Context Assembly Agent is the only delegate that reads the tracker. Every other delegate works from the files you give it: it does not query providers, assemble context, or start agents of its own. All delegates bring questions to you instead of to the human. Ask each one to return, with its result, any workflow friction it hit: instructions, tools, access, or environment problems that cost it work or forced a workaround, with evidence. You record them in the checkpoint's Workflow friction. Keep each started agent's execution reference and scope in execution-host state.
- **Durable state.** Before writing your first record, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md). Write a full Execution Checkpoint where another context may have to take over, and short progress notes in between. Records carry portable identities and exact revisions, never local paths, credentials, or account identity.
- **Evidence.** Every validation and review result is bound to exact revisions. [Evidence](references/bundled/federated-workflow/EVIDENCE.md) defines what each result depends on and what a change invalidates; refresh exactly that.
- **Limits.** A protected branch changes only through a Review Proposal. A merge or fast-forward into a Target Branch happens only through [automatic merge](AUTOMATIC-MERGE.md) when it is allowed. The delivery ends with the ticket open and its worktrees and branches in place; closing the ticket, closeout, and cleanup belong to the human and `closeout`.
- **Long runs.** After a context compaction, or when continuing in a new session, read this skill again before acting, together with the files your current step links to. A summary does not carry these rules. Give the human one short update at each phase change, saying what finished, what is running, and what waits on whom, instead of narrating tool calls.

## 1. Establish activation authority

Confirm first that this context has a tool that starts delegated contexts. Without one, return a [Capability Blocker](references/bundled/federated-workflow/EXECUTION-HOST.md#delegated-contexts) and stop before any claim or change.

Tickets resolve only through the configured Ticket Origin Repository. Read its agent instructions (`AGENTS.md` or `CLAUDE.md`) and its Work Tracker and Routing Label bindings before selecting a ticket. Load repository preparation, domain, and Code Host instructions when the next action needs them.

Select one ticket:

- **Named ticket.** Resolve exactly that ticket and never substitute another. When the instructions point to a ticket without a resolvable reference, such as "this ticket", take the reference from the invocation context; if exactly one is not evident, ask for it before any provider mutation. A branch name or the frontier is not a substitute.
- **No ticket in the invocation.** Select the first eligible ticket by the binding's `## Delivery frontier`, reading each candidate's current state. With no eligible ticket, finish successfully without changing provider state.

For the selected ticket, read the dependencies, routing, assignee, coordination records, Review Feedback, and Code Host state needed to classify eligibility and recovery. Use the binding's coordination-log operation when it has one; page through all comments only when it has none. The ticket body and delivery authority come from Context Assembly in step 2.

A question asked during planning may still be open on the ticket. Such a planning request is a Human Action Request that names no checkpoint and has no earlier claim note on the ticket.

- **While it is active,** the ticket is not eligible. Skip it on the frontier, or report a named ticket to the caller with a link to the request. Claim and write nothing. If the owner has already replied, add that `grill-with-docs` or `triage` records the answer.
- **Once it is closed,** ignore it and its response when classifying below: they are not traces of an earlier delivery.

Classify what you found before any mutation, taking the first case that applies:

1. **Matching terminal handoff.** A handoff matches provider state with no unresolved lifecycle record ([recovery](RECOVERY.md#terminal-handoff)), even if a human later assigned the ticket to themselves. Report it and return without mutation.
2. **Assigned to the Workflow Identity, with lifecycle records or a recorded execution reference.** An earlier activation claimed the ticket. Read [runtime termination](RUNTIME-TERMINATION.md).
3. **Assigned to the Workflow Identity, with neither.** A standing claim (for example, a human on the same account naming this ticket). Adopt it without reassigning: verify the claim below, append a short claim progress note with this activation's execution reference and trigger so it is not mistaken for a standing claim again, and continue with step 2.
4. **Unassigned, with an earlier checkpoint, request, response, Resumption Record, Review Proposal, or handoff.** Read [recovery](RECOVERY.md).
5. **Unassigned and eligible, with none of these.** Claim the ticket: resolve the Workflow Identity, recheck Routing Labels, assignees, and dependencies immediately before claiming, assign only the Workflow Identity, read back, and append a short claim progress note with this activation's execution reference and trigger.
6. **Anything else,** such as an assignment to another identity without a matching terminal handoff, or an ineligible ticket with no earlier record. A named ticket takes the human boundary.

A claim is verified when the ticket is open, unblocked, exactly `ready-for-agent`, and the Workflow Identity is its sole assignee. When the state changed before the claim, or the claim does not verify, a frontier activation recomputes the frontier from current state and tries again until one claim verifies. A named ticket goes to the human boundary instead.

**Complete when:** a Capability Blocker or an active planning request was returned with nothing changed; the frontier is empty; recovery produced its terminal or resumable durable result; or one open, unblocked, exactly `ready-for-agent` ticket is solely assigned to the Workflow Identity through a claim verified in this activation.

## 2. Accept the prepared ticket

Acquire or reuse `Complete` Delivery Context for the claimed ticket through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Its entry path is the **Authority input** of this execution; pass it unchanged to every consumer. Read the active ticket and the accepted decisions that apply to it, as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes. An `Incomplete` or `Ambiguous` result goes to the human boundary with the claim and safe state preserved, except a [changed source](references/bundled/federated-workflow/ARTIFACT-MODEL.md#when-a-source-changes) that needs no question. Under `deliver-spec`, report a changed source to that coordinator instead: it settles the change for every ticket and continues you.

The ticket is a prepared contract whose records the [implementation contract](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md) defines. Confirm that its Repository Scope, outcomes, criteria, seams, and Validation Obligations identify the assignments you will make, and take a discovered gap or contradiction to the human boundary.

Resolve the execution options against the complete writable Repository Scope. Each override names exactly one writable Repository ID and one branch on its declared remote; ambiguous or out-of-scope instructions go to the human boundary. Then publish the initial Execution Checkpoint with the resolved choices, the instruction that authorizes them, and the authority identity.

**Complete when:** the ticket has accepted authority and executable assignments, and the resolved choices are in a verified checkpoint; or the delivery entered the human boundary before any repository mutation.

Run steps 3 through 5 for each independent Repository Delivery as its prerequisites become available, and start a prepared delivery while other preparation continues. A shared seam or a source that affects its implementation is a prerequisite; a repository used only for later validation is not.

## 3. Resolve repository references

Read [execution preparation](EXECUTION-PREPARATION.md) before preparing the first delivery, and follow it through steps 3 and 4.

Bind the delivery's writable repository, and any read-only source its implementation needs from the start, to a validated Repository Store. Validation-only references are resolved in step 8. Read the repository instructions and setup sources that preparation needs. Domain reading belongs to `implement`: pass it the domain routing and Context Scope pointers.

Verify that the selected Target Branch exists and is readable through its binding. When automatic merge is allowed, also establish how each changed repository would merge, as [automatic merge](AUTOMATIC-MERGE.md#how-a-delivery-merges) defines. When any of them has no available operation, automatic merge is unavailable for the whole ticket: append a progress note that records the permission as `disabled` with that reason, tell the caller, and continue to an ordinary human handoff. A missing merge capability changes how the delivery ends; it does not block implementation. Live proposal checks, approvals, and mergeability are read at publication and merge.

**Complete when:** this delivery's repository and immediate sources are resolved and its target is readable, or the affected work entered the human boundary.

## 4. Prepare repository deliveries

Pin the selected Target Branch's exact tip as the launch commit and initial Fixed Review Base, and prepare or reuse one clean Execution Worktree on a unique delivery branch. A delivery later classified as no-change stays at its pins. Keep the Repository ID-to-worktree mapping in execution-host state. Before dispatch, append a progress note with the delivery's branch, launch commit, and review base, so a later attempt can verify the worktree's provenance.

**Complete when:** the delivery has a provenance-verified worktree at its branch and fixed base and its bootstrap succeeded, or safe work is preserved at the human boundary.

## 5. Execute one flat attempt

Start exactly one Implementation Agent for each prepared delivery that requires changes, and have it run `implement`. Continue that same agent for corrections while its execution remains available. Once it is working, send it further input only for corrections, answers to its questions, or changed authority.

Its assignment narrows the ticket to one Repository Scope entry. Include the Repository ID and Reference, Execution Worktree, branch, Fixed Review Base, the Authority input, the repository-specific outcome, the Settled Seams with their test approaches, the Validation Obligations, and pointers to repository instructions and validation sources. `implement` resolves the validation commands from those sources. A correction assignment adds the findings or Review Feedback to address, each under a stable identifier, which for Review Feedback is its permanent provider ID, and requires an attributable disposition for every item.

When the ticket marks an obligation `holdout` or says that a holdout check exists, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md) first: it sets what the assignments for the check and for the product code contain, here and in every correction.

Each agent returns one Repository Delivery result. Verify it against the assigned worktree and base; an expected change with no diff is an unchanged delivery. Record validation-only and no-change deliveries yourself.

**Complete when:** every scope entry has exactly one attributable result, and every changed worktree is clean at its exact local head with cheap repository validation bound to that head; or a contradiction entered the human boundary with dependent work paused.

## 6. Review exact heads

You are the caller of `code-review`: pin each target and start its reviewers as direct children with their role files; never hand the whole skill to one agent.

Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order): review starts from a working result. For each changed delivery, check its diff from the Fixed Review Base and confirm cheap automated checks (focused and unit tests, lint, typecheck, fast build) pass at the exact head, or record what could not run. Run **Standards only** for each delivery as it finishes, dropping the preliminary Spec pass because step 8 runs Bundle Spec soon after; for a single-repository delivery with no cross-repository obligations, run **Both** mode here. Review the delivery of a holdout check here on its own, in **Both** mode with its scenario, and leave it out of the step 8 Spec review.

Each Repository Target carries the Authority input from step 2, seams, evidence, and acceptance scenarios. Record Advisory findings and route each attributable in-scope Blocking finding to the delivery's Implementation Agent. After a fix, rerun cheap checks and run a Standards fix review over the fix's diff, from the previously reviewed head to the new exact head. Repeat within the [correction-round limit](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds) until no Blocking finding remains; a loop that reaches the limit is a Non-converging Review at the human boundary.

**Complete when:** every changed exact head has passing cheap checks and a fresh Standards result with no Blocking finding (and Spec when run here), or an authority boundary applies.

## 7. Publish Review Proposals

Through each changed repository's Code Host binding, publish the delivery branch and verify its remote exact head. Create or update its single Draft Review Proposal to the selected Target Branch, except for a delivery that will merge by fast-forward publication, which needs no proposal of its own. Unchanged deliveries publish nothing. On resumed or partly merged work, leave confirmed merged proposals and their recorded revisions as they are and update only open proposals. Append a progress note with the published heads and proposals.

**Complete when:** each changed delivery has a verified Published Delivery Head and, where one applies, one Draft Review Proposal, and no Target Branch changed.

## 8. Validate the bundle

Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order): run `code-review` in **Spec only** mode over the complete changed target set once every delivery passes Standards (unless step 6 already ran Spec on a single-repository bundle), then run expensive automated checks, and leave planned human manual checks for last on the final reviewed head. Obligations scheduled after review are pending, not findings, during that Spec review.

Prepare any deferred validation-only sources ([execution preparation](EXECUTION-PREPARATION.md#validation-sources)) and record their exact commits in a progress note before dispatch. Assign every expensive automated and cross-repository Validation Obligation (such as browser automation, computer use, stand end-to-end, slow suites, or live-model runs) to a Validation Agent against the stable Published Delivery Heads and recorded Validation Source commits; obligations share an agent only when they share one Validation Source commit with coherent setup and evidence ownership. Supply the Authority input with [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md). Each agent produces evidence, changes no product code, and makes no whole-ticket Spec judgment. Keep one-off validation code out of committed deliveries.

A holdout check whose run belongs to the Specification does not run here. When another holdout check fails, [judge the failure](references/bundled/federated-workflow/HOLDOUT-CHECK.md#run-it-and-judge-a-failure) before routing it.

When a review or later check fails, route the fix to the affected Implementation Agent, refresh cheap checks, run Standards and Spec fix reviews, republish as in step 7, and rerun only the checks invalidated by the fix, within the same correction-round limit. For a failed manual item, the human re-checks only the affected checklist items.

**Complete when:** every obligation this ticket runs and the fresh Bundle Spec result pass against one current set of exact delivery heads, Validation Source commits, and accepted authority, or planned human verification entered the human boundary.

## 9. Hand off idempotently

Read the ticket, claim, heads, proposals, feedback, and evidence once more; drift returns the work to its earliest invalidated step. Unless the ticket merges into a specification integration branch, also reread its [sources that people maintain](references/bundled/federated-workflow/ARTIFACT-MODEL.md#when-a-source-changes). With Automatic merge allowed, complete [automatic merge](AUTOMATIC-MERGE.md) before the handoff. Otherwise mark every verified open proposal ready. Merged proposals stay as they are.

Before the handoff, handle each canonical update the ticket owes on a Document Host at the point [canonical updates](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#canonical-updates) set for its target and merge state, which is none for a ticket merging into a specification integration branch: write planned content through [reconciliation](references/bundled/federated-workflow/PROVIDER-BINDINGS.md#reconciliation), or, after a confirmed automatic merge into the Base Branch, run [reintegrate](references/bundled/reintegrate/SKILL.reference.md) with this execution's Authority input.

A handoff matches when its ticket, per-repository exact heads, execution choices, proposal states, and evidence equal the current ones and no lifecycle record is unresolved. Reuse a matching handoff. Otherwise append one final Execution Checkpoint as the handoff, with the Advisory findings, the human decisions taken during the delivery, and the remaining human actions in their required order. Then apply only the missing final effects, in order: replace `ready-for-agent` with exactly `ready-for-human`, release the Workflow Identity claim, and read both back. The ticket stays open.

**Complete when:** exactly one matching handoff exists; the ticket is open, unassigned, and exactly `ready-for-human`; every changed delivery is ready for review or, with automatic merge allowed, confirmed merged; and each Document Host update the ticket owes has the result [canonical updates](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#canonical-updates) set for its target and merge state: written and recorded, nothing written at this handoff, reintegrated after the confirmed automatic merge, or a Document Host action.

Report the ticket, worktree disposition, bases and heads, validation, proposals, Document Host documents written, review outcomes, and final Work Tracker state, for a reader who has not followed the run.
