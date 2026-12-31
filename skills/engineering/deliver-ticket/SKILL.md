---
name: deliver-ticket
description: "Deliver or resume one prepared ticket through implementation, review, optional automatic merge, and human handoff. Use directly or for a ticket assigned by deliver-spec."
---

Coordinate one prepared ticket from claim to human handoff. `/deliver-ticket [<ticket reference>]` selects or resumes at most one ticket and owns only a claim it acquired or adopted and verified itself.

**Execution options** may name a Target Branch per writable Repository ID and an Automatic merge permission, `allowed` or `disabled`. A new delivery defaults to the target that the ticket names, or else the Base Branch, and to `disabled`; an existing one restores its recorded choices through [recovery](RECOVERY.md). They change neither planning artifacts nor Repository Scope. Permission replaces only the final wait for human review and merge, not an earlier human boundary or host policy.

## Ground rules

- **Stops.** The delivery needs a human only at the [human boundary](HUMAN-BOUNDARY.md): an Environment Preparation Blocker, a Specification Contradiction, a Material Design Opportunity, a Non-converging Review, a manual check due before the merge, or durable state that contradicts itself, such as a claim, record, merge, or worktree whose ownership or provenance cannot be established. There, keep recoverable work intact and do not guess the missing fact. Everything else is ordinary work to finish, including failed commands, flaky checks, tool errors, and in-scope review findings.
- **Human directions.** An explicit direction from the user outranks this skill, within the user's authority and the Limits below. Record it with its source in the next lifecycle record.
- **Provider state.** Every provider operation goes through the owning repository's bindings, under the read rules of [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).
- **Delegation.** Context Assembly, implementation, validation, and review each run in an agent you start as your direct child, in a fresh context without this conversation, which also keeps your own small. A ticket that is one Small change you implement yourself with its cheap checks, unless a holdout check exists. Give each agent a self-contained assignment with readable paths to its sources, its role file, and the repository rules, which you do not restate. Only the Context Assembly Agent reads the tracker; the others work from the files you give them, without provider queries, context assembly, or agents of their own. All bring questions to you, not to the human, and return any workflow friction they hit, with evidence, for the checkpoint. Keep each agent's execution reference and scope in execution-host state.
- **Records and evidence.** Before writing your first record, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md), which also say what a final delivery is. Read [evidence](references/bundled/federated-workflow/EVIDENCE.md) before step 5: it owns the verification order, the size of a change, the correction-round limit, and what a change invalidates. Refresh exactly that.
- **Limits.** A protected branch changes only through a Review Proposal. A merge or fast-forward into a Target Branch happens only through [automatic merge](AUTOMATIC-MERGE.md). The delivery ends with the ticket open and its worktrees and branches in place; closing and cleanup belong to the human and `closeout`.
- **Long runs.** After a context compaction, in a new session, and before you change code, mark a proposal ready, or merge, read this skill and the files your current step links to, unless they are in your context. A summary that names a skill does not carry its rules. At each phase change, tell the human in short what finished, what is running, and what waits on whom.

## 1. Establish activation authority

Without a tool that starts delegated contexts, return a [Capability Blocker](references/bundled/federated-workflow/EXECUTION-HOST.md#delegated-contexts) and stop before any claim or change.

Tickets resolve only through the configured Ticket Origin Repository. Read its agent instructions and its Work Tracker and Routing Label bindings before selecting a ticket. Unless both a Work Tracker and a Code Host binding exist, stop before any change and name the two ways on: `setup-federated-workflow`, or `implement` for the ticket as it is.

- **Named ticket.** Resolve exactly that ticket and never substitute another. For a ticket named without a resolvable reference, such as "this ticket", take the reference from the invocation context; if exactly one is not evident, ask before any provider mutation. A branch name or the frontier is no substitute.
- **No ticket in the invocation.** Select the first eligible ticket by the binding's `## Delivery frontier`, reading each candidate's current state. With none, finish successfully without changing provider state.

Read the ticket's dependencies, routing, assignee, coordination records, Review Feedback, and the Code Host state needed to classify it. Page through all comments only when the binding has no coordination-log operation.

A question asked during planning may still hold the ticket. Its Human Action Request names no checkpoint and is on the ticket, or on the source or Specification when the ticket names the question as open. On a ticket with no earlier claim note, neither it nor its response is a trace of a delivery. While it is active, the ticket is not eligible: skip it on the frontier, or report a named ticket with a link to it, and write nothing. The skill that asked, such as `to-tickets`, records the answer.

Classify what you found before any mutation, taking the first case that applies:

1. **Matching handoff on a ticket that is not `ready-for-agent`.** The handoff matches provider state ([recovery](RECOVERY.md#terminal-handoff)), even if a human later assigned the ticket to themselves, or differs from it only by an open [batch of corrections](references/bundled/federated-workflow/CORRECTIONS.md). Report it, with an open batch, and return without mutation, unless something from [after the handoff](#after-the-handoff) is asked for or owed.
2. **Assigned to the Workflow Identity, with lifecycle records or a recorded execution reference.** An earlier activation claimed the ticket. Read [runtime termination](RUNTIME-TERMINATION.md).
3. **Assigned to the Workflow Identity, with neither, and named in the invocation.** A standing claim, for example by a human on the same account. Adopt it without reassigning: verify it, append a claim note, and continue with step 2.
4. **Unassigned, with an earlier checkpoint, request, response, Resumption Record, Review Proposal, or handoff.** Read [recovery](RECOVERY.md).
5. **Unassigned and eligible, with none of these.** Claim the ticket: resolve the Workflow Identity, recheck Routing Labels, assignees, and dependencies immediately before claiming, assign only the Workflow Identity, read back, and append a claim note.
6. **Anything else,** such as an assignment to another identity or an ineligible ticket with no earlier record. A named ticket takes the human boundary.

A **claim note** is a progress note with this activation's execution reference and its scope, trigger, and execution options, and the instruction that authorizes them. Read the coordination log back after it: when another activation's claim note for the same claim came first, that activation holds the ticket. Then append a note that withdraws yours by its ID, leave the assignment, and stop, or recompute the frontier. A claim is verified when the ticket is open, unblocked, exactly `ready-for-agent`, and the Workflow Identity is its sole assignee. When it does not verify, or the state changed before it, a frontier activation recomputes the frontier and tries again until one claim verifies; a named ticket goes to the human boundary.

## 2. Accept the prepared ticket

Acquire or reuse `Complete` Delivery Context for the claimed ticket through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Its entry path is the **Authority input** of this execution; pass it unchanged to every consumer. Read the active ticket and the accepted decisions that apply to it, as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes, and confirm that they identify the assignments you will make.

When the ticket carries Validation Obligations, read [what each one must state](references/bundled/federated-workflow/IMPLEMENTATION-CONTRACT.md#validation-obligation).

Resolve the execution options against the complete Repository Scope. Each override names one writable Repository ID and one branch on its declared remote; ambiguous or out-of-scope instructions go to the human boundary.

Run steps 3 through 5 for each Repository Delivery as soon as its prerequisites are available. A shared seam or a source that affects its implementation is one; a repository used only for later validation is not.

## 3. Resolve repository references

Read [execution preparation](EXECUTION-PREPARATION.md) before preparing the first delivery, and follow it through steps 3 and 4. Leave validation-only references to step 8.

When automatic merge is allowed, first establish [how each changed repository would merge](AUTOMATIC-MERGE.md#how-a-delivery-merges).

## 4. Prepare repository deliveries

Prepare or reuse one clean Execution Worktree per delivery, on a branch that carries the ticket's key, from the selected Target Branch's exact tip, which is the launch commit and initial Fixed Review Base. A delivery later classified as no-change stays at its pins.

## 5. Execute one flat attempt

Unless the ticket is one Small change without a holdout check, start exactly one Implementation Agent for each delivery that requires changes, and have it run `implement`. Continue that agent while it remains available, and only for corrections, answers to its questions, or changed authority.

Its assignment narrows the ticket to one Repository Scope entry: the Repository ID and Reference, Execution Worktree, branch, Fixed Review Base, the Authority input, the repository-specific outcome, the Settled Seams with their test approaches, the Validation Obligations, and pointers to domain routing, Context Scope, repository instructions, and validation sources. A correction adds the findings or Review Feedback to address, each under a stable identifier, which for Review Feedback is its permanent provider ID, and requires an attributable disposition for every item.

When the ticket marks an obligation `holdout` or says that a holdout check exists, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md) before assigning or correcting either side.

Each agent returns one Repository Delivery result. Verify it against the assigned worktree and base; an expected change with no diff is an unchanged delivery. Record deliveries without changes yourself.

**Complete when:** every scope entry has exactly one attributable result, and every changed worktree is clean at its exact local head with cheap repository validation bound to that head.

## 6. Review exact heads

You are the caller of `code-review`: pin each target and start its reviewers with their role files; never hand the whole skill to one agent. Follow verification order. For each changed delivery, check its diff from the Fixed Review Base and that the cheap checks pass at the exact head, or record what could not run. Run **Standards only** for each delivery as it finishes, because step 8 runs Bundle Spec soon after; for a single-repository delivery with no cross-repository obligation that runs before the merge, run **Both** mode here. Review a holdout check on its own.

Record Advisory findings and route each in-scope Blocking finding to the delivery's Implementation Agent, within the correction-round limit; a loop that reaches it is a Non-converging Review.

**Complete when:** every changed exact head has passing cheap checks, except those that the ticket says stay red, and a fresh result without a Blocking finding on each axis that ran here, or an authority boundary applies.

## 7. Publish Review Proposals

Publish each changed delivery branch through its Code Host binding and verify its remote exact head. Create or update its single Draft Review Proposal to the selected Target Branch, except for a delivery that will merge by fast-forward publication, which needs none. Update only open proposals. Put the review and check results, with the head they cover, into the proposal's description.

## 8. Validate the bundle

Continue verification order once every delivery passes Standards. Unless step 6 already ran Spec, run `code-review` in **Spec only** mode over the complete changed target set, without holdout checks. Then run the expensive checks, and have a fresh agent make an owed pass through the product.

Prepare any deferred [validation-only sources](EXECUTION-PREPARATION.md#validation-sources) and pin their exact commits before dispatch. Assign every expensive automated and cross-repository Validation Obligation to a Validation Agent against the stable Published Delivery Heads and pinned Validation Source commits; obligations share an agent only when they share one Validation Source commit, setup, and evidence owner. Each agent produces evidence, changes no product code, and makes no whole-ticket Spec judgment.

After a correction, republish as in step 7. Before step 9, bring each proposal's description up to date with the results of steps 6 to 8, the heads, review bases, Validation Source commits, and authority they cover, and the Advisory findings, so that another activation can go on from them. A delivery without a proposal gets them in a progress note.

**Complete when:** every obligation this ticket runs before the merge, the Spec result, and an owed pass hold for one current set of delivery heads, Validation Source commits, and accepted authority, and a check or pass that no environment could run is recorded with its reason.

## 9. Hand off idempotently

Read the ticket, claim, heads, proposals, feedback, and evidence once more. A change returns the work to its earliest invalidated step.

For a final delivery, also:

- When the ticket or its Specification names a ticket or document that people keep editing as an Authority Source, check it for [source drift](references/bundled/federated-workflow/SOURCE-DRIFT.md) and settle it as that file says.
- When a check or pass that was due before the merge could not run and the user has not skipped it, the merge waits for the user: record the permission as `disabled` with that reason.

With the permission `allowed`, complete [automatic merge](AUTOMATIC-MERGE.md). Otherwise mark every verified open proposal ready. When a final delivery owes a canonical update on a Document Host, then handle it as [canonical updates](references/bundled/federated-workflow/CANONICAL-UPDATES.md) says; after a confirmed automatic merge, that is [reintegrate](references/bundled/reintegrate/SKILL.reference.md).

Reuse a handoff that already [matches](RECOVERY.md#terminal-handoff). Otherwise append one final Execution Checkpoint as the handoff, with everything that did not run, each check not written yet, the Advisory findings, the human decisions taken, and the remaining human actions in their required order. Then apply only the missing effects, in order: replace `ready-for-agent` with exactly `ready-for-human`, release the Workflow Identity claim, and read both back.

**Complete when:** exactly one matching handoff exists and names what did not run, and the ticket is open, unassigned, and exactly `ready-for-human`.

Report the ticket, proposals, checks and reviews, what did not run, Document Host documents written, and worktrees, for a reader who has not followed the run.

## After the handoff

For a final delivery, in the same session or a new one:

- **The user asks for a change, or a check after the merge found a product defect.** Follow [corrections](references/bundled/federated-workflow/CORRECTIONS.md).
- **The user asks you to merge.** Follow [merge on request](references/bundled/federated-workflow/CORRECTIONS.md#merge-on-request).
- **The user accepted, or merged.** Start or continue the [checks that wait for it](references/bundled/federated-workflow/HOLDOUT-CHECK.md#after-the-user-accepts).
