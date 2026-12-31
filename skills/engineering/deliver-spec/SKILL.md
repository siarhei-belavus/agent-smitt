---
name: deliver-spec
description: Deliver a prepared specification through its tickets, shared repository branches, and final human review. Resume its delivery or address final-review feedback.
disable-model-invocation: true
---

Coordinate one published Specification and its prepared delivery tickets, given the Specification's permanent reference in its Ticket Origin Repository. This invocation authorizes specification integration branches and final proposals, ticket execution with automatic merge into those branches, ticket closeout when a ticket's own completion criteria pass, and the checks that the Specification owes after the merge. Merging the final proposals and closing the Specification are the human's decisions.

You schedule and integrate. Each ticket is delivered by its own `deliver-ticket` coordinator, small corrections by you directly, regular corrections by `implement`, and independent review through `code-review`. These three skills must be available as invokable skills.

## Ground rules

These hold in every step.

- **User directions.** An explicit direction from the user outranks this skill's defaults, within the authority the user holds. Record it on the Specification and pass it to the ticket coordinators it affects.
- **Provider state.** Every provider operation goes through repository-owned bindings, under the read-before-deciding and read-back-after-writing rule in [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md). Host protections, unrelated work, and intermediate human decisions are preserved.
- **Records.** Specification progress lives in [specification checkpoints](CHECKPOINT.md) and the progress notes after the latest checkpoint on the Specification. Detailed ticket execution stays in the ticket's own records.
- **Stops.** A blocker pauses the work that depends on it. Independent work continues, and newly unblocked tickets start at once, unless the human asks for a full stop. Requirements changed by anyone but the human, new tickets, or additional writable repositories need explicit reconciliation with the human before the affected work continues, except [source drift](references/bundled/federated-workflow/SOURCE-DRIFT.md) that needs no question. You write no tickets and record no answers to planning questions. When a ticket is missing, or the owner of a question that holds one has replied, tell the human which skill does it: `to-tickets`, or the skill that asked.
- **Evidence.** [Evidence](references/bundled/federated-workflow/EVIDENCE.md) defines what each validation and review result depends on and what a change invalidates.
- **Long runs.** After a context compaction, in a new session, and before you change code, mark a proposal ready, or merge, read this skill and, after a handoff, [corrections](references/bundled/federated-workflow/CORRECTIONS.md), unless they are in your context. A summary that names a skill does not carry its rules. Give the human one short update at each phase change: what finished, what is running, and what waits on whom.

## 1. Establish authority and composition

Read the Ticket Origin Repository's instructions and its Work Tracker and routing bindings. Unless both a Work Tracker and a Code Host binding exist, stop before any change and name the two ways on: `setup-federated-workflow`, or `implement` for one ticket at a time. On an existing execution, use [recovery](RECOVERY.md) to determine the next action before acquiring context.

For scheduling or validation, obtain or reuse `Complete` Decision Context for the exact Specification reference through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md). Read the Specification and the accepted changes that apply, and keep the entry path for consumers. Publication owns planning validation; a discovered gap or changed authority is reconciled before affected work continues.

Discover the complete set of delivery tickets explicitly related to the Specification through the configured relationship procedure, including every page. Decision Context supplies authority, not a scheduler snapshot. Missing relationships or an unavailable provider procedure need clarification, not guessed tickets.

Read each related ticket's relationship fields, Repository References, and writable Repository Scope, with its current dependency, claim, routing, and completion state. Each ticket's own Delivery Context is acquired by its `deliver-ticket` execution, and no ticket is re-audited here. A Specification's Repository References alone grant no writes. Missing or contradictory scheduling records stop the affected scheduling and return to their owner.

Record the agreed ticket set, effective authority references, writable repository union with the branch names chosen in step 2, and supplied execution directions in a specification checkpoint.

## 2. Prepare shared branches and execution contexts

Prepare shared targets for eligible tickets as capacity becomes available. Resolve the needed repositories against their Repository IDs, declared remotes, selected final targets, Git identities, and Code Host bindings, and read the instructions that branch preparation needs. A matching known checkout serves as a Git store while its checked-out branch, index, files, and configuration stay as they were.

Choose one **specification integration branch** and one final Target Branch per writable repository; the final target is normally the configured Base Branch. For each repository the next launch needs, pin the final target's exact commit, verify that the intended branch name is unused and the target exists, create the integration branch from that commit, publish it through the binding, and verify the remote revision before dispatching its ticket. A colliding branch needs ownership proof or reconciliation, never an overwrite.

Reuse attributable branches and suitable isolated specification worktrees. Create a worktree only when validation or corrections need writable local state, following the repository's bootstrap instructions. Place it at `<root>/<ticket-origin-key>/<specification-key>/<repository-key>`, with the root and keys derived as in `deliver-ticket`'s [execution preparation](references/bundled/deliver-ticket/EXECUTION-PREPARATION.md#worktree-location), so a later conversation finds the same worktree. Record its ownership separately from ticket worktrees. Read-only repositories stay outside the writable union, and mutable validation output stays out of their stores.

Start ticket coordinators through the host's ordinary delegation unless the user or runtime instructions select another mechanism that can start, observe, continue, and recover them. A coordinator that cannot start its own agents returns a Capability Blocker before claiming its ticket; relaunch it as [delegated contexts](references/bundled/federated-workflow/EXECUTION-HOST.md#delegated-contexts) says.

Budget capacity across the whole delegation tree: the parallelism and quota limits the user or runtime instructions state, and whether to finish fast or conserve quota. When neither states them, run the eligible tickets in parallel and report any limit you hit. Independent tickets run in parallel, including two tickets that write the same repository through separate ticket worktrees; a shared repository is not a scheduling dependency.

Dispatch a ticket once its shared targets are durable and remotely readable, while you prepare other eligible work. When a ticket was completed before this run, first show that its outcome is in the specification result, as [recovery](RECOVERY.md#reconcile-observed-state) says.

## 3. Execute and close eligible tickets

Select only eligible tickets of the agreed set under the tracker's current dependency rules, and check their state again before dispatch. For a ticket that a planning question holds, read the replies to its request. The claim note of a ticket shows who runs it. Reconcile an uncertain launch through that note and the runtime's lookup before any retry. On resume, continue the execution it names instead of starting a new coordinator.

Start each new ticket coordinator in a fresh context without your conversation and have it run `deliver-ticket`. Its assignment contains:

- the explicit ticket reference and the Ticket Origin Repository;
- `Automatic merge: allowed`;
- a `Target Branch` entry for each repository in that ticket's published Repository Scope, naming the recorded specification integration branch and identifying it as one;
- relevant orchestration decisions, human directions, resource ownership, and, on a resume, the evidence that the earlier coordinator's session ended;
- the human-question mode: when a human is reachable here, state that you relay questions and continue the coordinator with the answer; when nobody is watching, state that nobody is reachable so it must use the durable boundary; and
- a request to report back to you when its activation ends, at a handoff, human boundary, or blocker.

Pass an already accepted matching ticket pack with its complete directory when you have one; do not acquire one merely to dispatch. The ticket coordinator owns everything inside the ticket.

Observe or continue running executions through their recorded references. When a ticket coordinator sends a relayed question while a human is reachable here, surface it to the human and continue that coordinator with the answer; no routing change or Resume Gate is needed. When it reports source drift, settle that once for the Specification and all its tickets, then continue it. When a ticket reaches a durable human boundary, keep the ticket's request as the response location, link it from the Specification, and surface the required action; once answered, resume the ticket through `deliver-ticket` so its Resume Gate validates the response. A specification-level question is a [Human Action Request](references/bundled/federated-workflow/REQUESTS-AND-RESUMPTION.md#human-action-request) on the Specification.

After a ticket's handoff with confirmed merges, fast-forward publications, or valid no-change results, check its criteria, its obligations due before the final merge, and any deployment or check by a person that the ticket itself asks for before then. Acceptance belongs to the Specification. When they pass, apply the [closeout procedure](references/bundled/closeout/SKILL.reference.md) with exact revision evidence, scoped to that ticket's disposable resources; the specification integration branches and worktrees are retained shared resources.

After confirmed tracker closure, start the dependents that became eligible without waiting for the final specification merge. Recover missing effects through their owner.

**Complete when:** every agreed ticket has confirmed completion, or each remaining ticket has an attributable active execution, dependency wait, or human boundary.

## 4. Validate the assembled result

Once all agreed tickets are complete, pin the complete repository head set, the current final target commits and review bounds, and every influencing Validation Source revision. Verify that the assembled result contains all adopted ticket outcomes. Make no coordinator writes while validating.

For each unmerged changed repository, synchronize the current final target into the specification branch if the target advanced, preserving concurrent work. Resolve only conflicts that accepted requirements decide; a semantic conflict that needs new authority goes to the human. Record the new review base and resulting head before validation.

Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order) against that exact combined result, starting with the cheap checks on every changed head. When the Specification has or owes a holdout check, read [holdout check](references/bundled/federated-workflow/HOLDOUT-CHECK.md) first.

- **Review.** Run `code-review` in **Both** mode, as its caller, on fixed Repository Targets for the changed repositories, without holdout checks. Supply the accepted Specification Decision Context unchanged, exact review bases and heads, Settled Seams, and cheap validation evidence. Include unchanged and confirmed merged repositories as read-only authority or Validation Sources where they influence acceptance. An empty diff needs no review target or proposal, and still needs its acceptance evidence. Record Advisory findings.
- **Expensive automated checks.** Run them, with every Validation Obligation that an agent can prove before the merge, against that reviewed result. Give each obligation one evidence owner with its declared method, prerequisites, expected result, and exact influencing revisions. Reuse ticket evidence only when its complete dependencies still match: a clean set of ticket checks does not prove the combined result.
- **Pass through the product.** When it is owed, start a fresh agent for the [pass](references/bundled/federated-workflow/EVIDENCE.md#before-a-person-accepts) over the complete Specification.

When a combined-result failure or Blocking finding needs an in-scope correction, make it as a [correction](references/bundled/federated-workflow/CORRECTIONS.md#make-each-correction), within the [correction-round limit](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds). Even a Small one gets its fix review here, because no batch close follows. A requirement or scope change goes to the human.

**Complete when:** every criterion, every obligation due before the merge, and an owed pass through the product hold for one fixed combined result, a check or pass that no environment could run is recorded with its reason, and independent review has no Blocking finding.

## 5. Publish the final human handoff

For each unmerged changed repository, publish the specification branch through its binding and create or update its one final Review Proposal to the recorded final target, reconciling existing proposals first. Read the source, target, remote head, draft state, feedback, and host checks; anything stale returns to the earliest invalidated prerequisite. A final target that only advanced invalidates nothing: name it in the handoff, unless the host reports a conflict. When the Specification names, as an Authority Source, a ticket or document that people keep editing, also check it for [source drift](references/bundled/federated-workflow/SOURCE-DRIFT.md) and settle that as the file says. Mark verified proposals ready for human review.

When the Specification or its tickets owe a canonical update on a Document Host, then reconcile it as [canonical updates](references/bundled/federated-workflow/CANONICAL-UPDATES.md) says for this handoff.

Record a handoff checkpoint with the final proposals, validation and independent-review results, everything that did not run, each check not written yet, limitations, workflow friction, and otherwise what a ticket's [handoff](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md#execution-checkpoint) lists, with review as the first human action.

The Specification stays open, and its branches and worktrees are retained for feedback and recovery. When actionable final-review feedback or a later correction request arrives, follow [corrections](references/bundled/federated-workflow/CORRECTIONS.md) for this same Specification.

The human merges the final proposals, or asks you to. In both cases, and when the human closes a batch, follow [merge on request](references/bundled/federated-workflow/CORRECTIONS.md#merge-on-request).

**Complete when:** every changed repository has a verified final proposal or a preserved confirmed merge, and the durable handoff matches current evidence and names what did not run and what the human does next.
