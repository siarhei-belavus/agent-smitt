# Workflow guide

Use the amount of process the work needs. A settled, small change can go straight to `implement`. A feature with several deliverable slices benefits from a specification and tickets. A large effort with unresolved decisions starts in `wayfinder`.

The skill files define the workflow rules. This guide explains how to use them together.

## Configure the repositories

Install the pack and make sure your agent can access the code host, tracker, and project tools. Then explicitly select `setup-federated-workflow` in the repository you want to configure and give it your setup directions.

```text
Use setup-federated-workflow to configure this repository.
Use GitHub for code reviews and our existing issue tracker for delivery tickets.
Inspect the project and propose the provider and domain bindings.
```

Setup supports three operations:

| Operation | Use it when |
| --- | --- |
| Configure one repository | The repository needs provider bindings and domain documentation routing. |
| Establish Domain Federation | Several repositories share domain responsibilities and need one canonical context map. |
| Join Domain Federation | One repository needs to join an existing federation. |

The Code Host owns revisions and PRs or MRs. The Work Tracker owns planning artifacts, tickets, dependencies, claims, and workflow state. They can be different services. An optional Document Host, such as Confluence or Figma, holds maintained documents outside Git, such as a product specification. A Ticket Origin Repository owns the tracker and Document Host bindings for its tickets. Setup asks you to confirm that role rather than inferring it from Git remotes.

Setup researches existing code, documentation, provider capabilities, and configuration. It presents the proposed mappings for confirmation, then drafts the complete file changes for a second confirmation before applying them. It validates the result and leaves the changes uncommitted.

| File | Purpose |
| --- | --- |
| `docs/agents/code-host.md` | Repository identity, base branch, publication, review operations, and provider validation. |
| `docs/agents/issue-tracker.md` | Tracker operations, artifact mapping, context acquisition, claims, and delivery selection. Only Ticket Origins own this binding. |
| `docs/agents/triage-labels.md` | Mapping of workflow roles such as `ready-for-agent` to provider labels. Only Ticket Origins own this binding. |
| `docs/agents/document-host-<id>.md` | How to locate, read, and write documents on one Document Host, and what acquisition attaches. Only Ticket Origins whose project keeps documents outside Git own one. |
| `docs/agents/domain.md` | Routes domain sources, architecture decisions, and the product specification, or records that none exists. Contains the federation binding when applicable. |
| `docs/agents/team.md` | Optional, and useful when people other than you decide questions or maintain the documents you start from. Names who decides what and which documents people read or write. Setup asks about both and writes the file only when there is something to record. |
| `AGENTS.md` or `CLAUDE.md` | Points the agent to the bindings that this repository owns. |

For a federation, one Home repository owns the Federated Context Map and federation-wide architecture decisions. Each context has exactly one owner. Other repositories can participate in that context without copying its glossary. Members and Home record the same portable Home identity. Local checkout paths stay out of durable configuration.

```text
Use setup-federated-workflow to establish a federation for our API,
web application, and contract-test repositories. Research ownership
and propose the Home, members, Ticket Origins, and context map.
```

Review and accept setup changes into every participating repository's configured base branch before treating the configuration as authoritative. Changing an existing federation's Home is a normal planned delivery, outside setup's Establish and Join operations.

## Sharpen the idea

Use `grill-with-docs` when there is a codebase. It combines an interview with domain modeling. It returns accepted decisions and Domain Model Deltas, records that preserve confirmed language or architecture changes and their eventual documentation owner.

```text
Use grill-with-docs to work through team invitations.
We need expiring invitations and must preserve existing membership rules.
```

Both this skill and `grill-me` work in numbered rounds. The agent proposes an answer where it can defend one and asks an open question where only you know the answer. Reply tersely: `ok` accepts every proposal, `1-5 ok` accepts the proposals in that range, and `3b` picks an alternative for item 3 alone. Open questions always need your answer.

When the Ticket Origin Repository has a [team file](../skills/engineering/federated-workflow/OPEN-DECISIONS.md#the-team-file), each question also has an owner. You can answer any question yourself, or reply `3 pass` to send item 3 to its owner. If your personal agent instructions name your role, questions for other roles take one line and are passed by default. The agent shows you the messages before posting them, continues with work that does not depend on the answers, and picks the answers up on the next run. The same applies in `triage`, `to-spec`, `to-tickets`, and `wayfinder`.

When the team file also lists a document that governs behavior, such as a story, `grill-with-docs` settles the behavior first. Its last behavior round has one more item: whether to write the story, and whether to go on to the technical design or stop there. You do not have to say at the start what the session is for.

The agent also checks each rule against the code. When a slightly simpler rule would save a lot of work, or a broader one would cost almost nothing, the item says so and offers that version. You still choose.

Use `grill-me` for a plan without a codebase. If a question needs runnable evidence, use `prototype`. When the prototype needs a separate conversation or repository, use `handoff` to carry the question out and the findings back.

Keep refinement, specification, and ticket breakdown in one conversation so each stage can use the accepted reasoning. Automatic context compaction continues that conversation. It does not require a handoff.

Planning keeps future domain changes in its outputs. It does not rewrite canonical documentation to describe a system that has not been built. A delivery later applies each accepted documentation change to its recorded owner.

## Prepare the specification

When the decisions are settled, invoke `to-spec` in the same conversation:

```text
Use to-spec to turn the accepted invitation design into a specification.
Include every affected repository and the verification decisions we agreed on.
```

You can also start from a ticket or document that people maintain, such as a business story, once no question about its behavior, scope, or size remains open. A question about a separable part does not hold back the rest. The specification restates the source's acceptance criteria and names it as an authority source; the source itself keeps its format. If people change the source later, the delivery notices it. You are asked only when it is unclear whether behavior changed, when code for the changed behavior already exists, or when the change adds a repository or a ticket.

```text
Use to-spec to prepare a specification from <story reference>.
```

The specification captures the problem, solution, user stories, acceptance criteria, repository references, context scope, implementation decisions, testing decisions, and exclusions. Acceptance criteria use stable identifiers such as `AC-1`.

Agree on how the behavior will be tested before publishing. Testing Decisions own the Settled Seams, the agreed interfaces and observable behavior through which the feature will be verified. They include the test approach, ownership, prerequisites, and required evidence. Cross-repository verification belongs here too. When users can notice the change, they also name the environment in which an agent can use the product before you do.

A specification names relevant repositories without granting permission to edit them. The later delivery tickets establish writable Repository Scope. Unresolved design decisions return to planning rather than being invented during ticket generation.

Without a Work Tracker binding, `to-spec` writes the specification where the repository already keeps its specifications, or else to `.scratch/<feature>/spec.md`. With configured providers, it publishes through the Work Tracker mapping and reads the result back through Context Assembly. That operation acquires the required sources into a Context Pack and classifies it as `Complete`, `Incomplete`, or `Ambiguous`. Its entry points to complete local source files, so consumers can read the active artifact first and open supporting material when needed. Publication validates planning completeness and source preservation; execution consumes the prepared contract and reports discovered gaps rather than repeating that audit.

## Split the specification into tickets

```text
Use to-tickets to split this specification into tracer-bullet deliveries.
Show the proposed slices and blocking relationships before publishing.
```

Each ticket delivers a narrow, complete behavior. Prefer a slice that crosses the necessary layers and can be demonstrated independently. One ticket may change several repositories.

The ticket carries its relevant source decisions and acceptance criteria, repository references, writable scope, context scope, cross-repository seams, and blockers. It narrows settled authority without inventing another architecture or test strategy. You review the granularity and dependencies before publication. With a Work Tracker binding, preparation also looks for open tickets and unmerged branches that change the same behavior or code, and an unanswered question holds back only the tickets its answer could change. A single ticket has no split to approve, so it is published without that question.

Nobody confirms their own work. When the work has several tickets under a specification, a new or changed end-to-end check gets a separate ticket. When the check of a single ticket lives in a repository without product changes, it is a separate delivery in that ticket. A check whose only environment exists after the merge gets no ticket: it is written once you accept the result. All three are [holdout checks](../skills/engineering/federated-workflow/HOLDOUT-CHECK.md): their author works from the scenario without the product code, and the author of the product code is told that the check exists but not to open it. In other work the implementer writes the check with the code, and the independent confirmation is the pass through the product by another agent. If you want a holdout there, prepare a specification first.

A small change can skip the specification. Give `to-tickets` a reference to a story or issue whose behavior is settled, and it prepares one complete ticket from it. Work that needs several tickets or an open technical decision goes back to planning or `to-spec`.

Configured trackers store the tickets using their established artifact mapping. Standalone Local Markdown tickets go where the repository already keeps its tickets, or else under `.scratch/<feature>/issues/`. Deliver them with `implement`, one at a time, or run `setup-federated-workflow` first: `deliver-ticket` and `deliver-spec` need a Work Tracker and a Code Host binding, and stop without them. On a configured tracker, readiness requires a complete Delivery Context read back from the published ticket; local tickets are ready once written. Tickets produced by `to-tickets` do not need to go through `triage` again.

`triage` is the other entry point for incoming bugs and requests. It checks a report first, then recommends what to do with it and waits for your direction, and prepares an executable Agent Brief before marking it ready.

## Deliver a specification

For a published specification with prepared tickets, invoke:

```text
Use deliver-spec for <specification reference>.
```

The coordinator reads the complete related-ticket set, published writable scopes, and current scheduling state. It records one integration branch per writable repository and prepares the branches needed for the next eligible tickets. It runs them through `deliver-ticket` with automatic merge allowed, supplying targets only for repositories in that ticket's writable scope. A ticket's reviewed work reaches its integration branch through the Code Host's guarded merge, or by fast-forward publication when the host offers the workflow no merge operation. Each ticket acquires its own context when launched and keeps its worktrees, source branches, review proposals, and human checkpoints. Independent tickets can run in parallel even when they change the same repository. Future ticket context and repository preparation do not delay a ready launch.

The runtime must support ticket coordinators that can delegate their own implementation and review. Follow the user's context preference, such as separate chats or sessions in the same project, and reuse existing execution references on resume. A coordinator that cannot delegate further reports that before claiming its ticket and is relaunched as its own top-level session; the [execution host contract](../skills/engineering/federated-workflow/EXECUTION-HOST.md) defines the required capabilities. A missing runtime capability is an explicit blocker, not a reason to silently flatten the workflow.

After each ticket meets its own completion criteria, the coordinator follows the bundled closeout procedure for that ticket. Confirmed closure releases its dependents before final specification merge. Required acceptance or deployment evidence still applies. Shared specification branches and worktrees survive ticket cleanup.

When the agreed tickets are complete, `deliver-spec` verifies the assembled result in cost order (cheap automated checks, independent review in Both mode, expensive automated checks including the holdout checks, a pass through the product, then human manual checks last) and publishes one final proposal per changed repository to its recorded final target. When the Specification updates a product specification on a Document Host, the final handoff also writes that update as planned content, for review beside the proposals. You review and merge those proposals, or ask the coordinator to merge them where the host allows it. The Specification stays open for explicit closeout.

**The pass through the product.** Before you are asked to accept a change that users can notice, an agent that did not write it has used the product the way its users do, along the scenarios or the acceptance criteria. The handoff names everything that did not run, such as a pass without an environment, and the agent names it again before it merges. Only you can skip it.

Resume with the same specification reference for interruptions or final-review feedback. Overall checkpoints live on the Specification; ticket recovery stays in ticket checkpoints.

### Ask for corrections after the handoff

The same [rules for corrections](../skills/engineering/federated-workflow/CORRECTIONS.md) apply after the handoff of a specification and of a ticket that merges into the base branch itself. Corrections run in a batch, sized by blast radius. The coordinator makes a small localized change itself. A regular correction runs through `implement`, with one fresh reviewer for both behavior and standards. Only a new capability outside the goal of the work, a broad refactor or dependency migration, or an additional repository is offered as a ticket of its own. A change of behavior within that goal is a regular correction, also when it changes or adds a criterion. After each change the coordinator makes sure that whatever you are inspecting reflects it. Corrections write nothing to a Document Host, and work that changes no delivered code opens no batch.

- **A changed behavior is written down first,** in the text of the specification or ticket and in its scenario, and then built.
- **The third fix of one behavior stops.** The coordinator lists the states of that behavior and what should happen in each, and agrees them with you before it changes code again.
- **You close the batch** by saying that it is done, or by asking for the proposals to be marked ready or merged. The coordinator takes every commit since the last handoff from Git, reviews what no review has covered, or everything together after several regular corrections, runs the checks that they invalidated, and passes through the affected scenarios once. It asks you about a change of behavior that no request explains. Then it updates the open proposals and refreshes the planned content.
- **A check that can run only after the merge is written now,** because your acceptance settles its scenario. It holds neither the handoff nor the merge, and has a proposal of its own to merge. If you merged without telling the coordinator, invoke the same skill again and it writes the missing checks.

For a new batch after a long conversation, start a new chat with the same skill and reference. It loads the rules fresh and takes the state from Git, the proposals, and the last handoff.

Changes to requirements, writable repositories, or active execution choices require reconciliation. If an affected final proposal already merged, agree on a follow-up proposal while preserving its historical result.

## Deliver a ticket

Invoke the coordinator from the Ticket Origin Repository with an exact ticket reference:

```text
Use deliver-ticket for <ticket reference>.
```

Or omit the reference to select one eligible ticket from the configured Delivery frontier:

```text
Use deliver-ticket to take the next eligible ticket.
```

One invocation owns at most one ticket. An empty frontier finishes successfully. A supplied reference selects that ticket only.

For a new delivery, the configured Base Branch and human merge are the defaults. Invocation instructions can select an existing target per writable repository, such as `Target Branch: api=spec/catalog`, and independently allow `Automatic merge: allowed`. When a repository offers no merge operation for the requested target, the delivery still runs and ends in the ordinary human handoff, reporting the gap. See [deliver-ticket](../skills/engineering/deliver-ticket/SKILL.md) for execution options and their contract.

The coordinator:

1. Rechecks eligibility and dependencies, acquires and verifies its claim, and acquires or reuses the selected ticket's complete authority.
2. Consumes the published executable contract and records the chosen targets and merge permission.
3. Resolves the repositories needed for the next implementation, pins selected-target commits, and prepares their isolated worktrees. Read-only sources needed only for later validation are resolved at that stage.
4. Starts `implement` for each ready repository delivery while independent preparation continues. Each receives the accepted Context Pack entry and linked sources, its own scope, and instruction pointers. The implementer reads applicable domain context and ADRs before decisions that depend on them.
5. Reviews each changed head once cheap automated checks pass: Standards review per delivery (dropping a duplicate preliminary Spec pass when Bundle Spec follows soon after) and Bundle Spec review across the complete changed set, correcting in-scope blocking findings. One reviewer reviews a fix, and only its diff. Advisory findings need no extra round: they go into the handoff. Two correction rounds are the limit before a loop that does not converge goes to the human.
6. Publishes each changed delivery branch with one draft PR or MR and verifies the remote revisions. A delivery that will be fast-forwarded into a specification integration branch needs no proposal of its own.
7. Runs expensive automated checks and declared cross-repository validation against the reviewed heads, then has a fresh agent use the product as its users do, leaving planned human manual checks for last. A failure triggers a fix, one review of its diff, and rerunning only the invalidated checks. A check that can run only after the merge holds nothing here.
8. Hands verified proposals to the human or completes authorized merges, records the result and remaining actions, changes the ticket to `ready-for-human`, and releases its claim. A product specification update the ticket owes on a Document Host follows the timing in [canonical updates](../skills/engineering/federated-workflow/CANONICAL-UPDATES.md).

When the ticket is one small change, the coordinator implements and validates it itself, and one fresh agent reviews it.

The coordinator stops for a human only at named boundaries: an environment it cannot prepare, contradictory or missing authority, a design alternative that would reopen a settled decision, a review loop that does not converge within two correction rounds, a manual check due before the merge, or durable state that contradicts itself. It records a full checkpoint when it stops and at the handoff. In between it notes only what Git and the code host cannot show, such as its claim, or a question with its answer.

After the handoff you can ask for a change or for the merge, in the same chat or in a new one. A change is a [correction](#ask-for-corrections-after-the-handoff): the ticket keeps its state, and nothing is claimed or resumed.

The ticket stays open for acceptance and explicit `closeout`. All required checks and intermediate human checkpoints apply to both merge modes. Repositories used only for context or validation stay outside product write scope.

The same startup applies to direct calls and specification assignments. Keep context snapshots outside worktrees and immutable while consumers use them. Reuse explicitly passed matching packs; independent runs need no shared cache. Acquisition can preserve the full related source set without placing every body in every agent's context. Read current tracker and Code Host state before claims, publication, and merge; a local snapshot does not replace those checks.

### Role-specific instructions

The coordinator owns pack acquisition and retention, provider operations, lifecycle state, and freshness decisions. Implementers read the implementation contract and consumer reading rules. Standards and Spec reviewers are started with their own role file and captured inputs and perform the review themselves; the Standards reviewer discovers the repository's standards and reads the `codebase-design` principles for every code change. The review caller pins the targets, checks freshness, and aggregates. Validation agents receive their assigned obligations and the consumer reading rules. Every consumer still reads the active artifact and applicable accepted decisions in full, together with required repository instructions, domain sources, and ADRs.

One [evidence contract](../skills/engineering/federated-workflow/EVIDENCE.md) defines what each validation and review result depends on and what a change invalidates; every skill refers to it.

### Example across repositories

Suppose an invitation feature changes an API and a web application, and uses a third repository for contract tests.

| Repository | Role in this ticket |
| --- | --- |
| API | Writable delivery for issuing and accepting invitations. |
| Web application | Writable delivery for creating and accepting invitations in the UI. |
| Contract tests | Validation Source at an exact commit. Read-only product scope unless the ticket also authorizes test changes there. |

The ticket's Repository References include all required repositories. Repository Scope authorizes the API and web application changes. Testing Decisions define how those versions will be checked together. The coordinator produces separate review proposals and one combined acceptance result.

Federation describes durable domain ownership. A Delivery Bundle describes the repositories participating in one ticket. They answer different questions. Merely placing checkouts next to each other establishes neither identity nor write permission.

## Handle review and interruptions

Use `review-feedback` to draft actionable feedback and publish it when authorized. Returning a ticket for correction is an explicit review-feedback operation.

For Standards review, the reviewer discovers the applicable `CODING_STANDARDS.md`, `CONTRIBUTING.md`, and linked or directory-specific rules, and reports the source versions it used. Proposed changes to standards govern the review only when the supplied authority accepts them.

Resume an interrupted delivery by invoking `deliver-ticket` with the same ticket reference. It inspects existing claims, checkpoints, proposals, feedback, and revision-bound evidence before deciding which work remains valid. An assignment carrying earlier lifecycle records or an execution reference is an interrupted activation, not a fresh claim; an assignment to the Workflow Identity with neither is a standing claim that the activation adopts and records with a short claim note.

Resume first identifies the next action from durable execution state, restores recorded choices, and reconciles progress, including partial merges. It reacquires context only when that action needs unavailable authority. Review evidence records governing source content identity, so a new context-file path does not force another review. Changed or unverifiable dependencies require affected checks again. Matching terminal handoffs and missing final effects do not restart implementation. Conflicting instructions need explicit reconciliation, and a change to merged code needs a follow-up proposal that you agree to or that the project approved in advance.

Missing authority, a material design contradiction, or a persistent environment failure produces a recorded human action request. Safe work remains available. Planned manual verification also has an explicit request and evidence path. Resolve the stated boundary before resuming dependent work.

## Accept and close out

After review, merge any proposals still awaiting human merge. When the delivery updates a product specification on a Document Host, then invoke [`reintegrate`](../skills/engineering/reintegrate/SKILL.md) with the ticket or specification reference, before rollout and manual testing:

```text
Use reintegrate for <ticket or specification reference>.
```

It makes the delivery's planned content effective once its final proposals are merged. After an automatic merge into the Base Branch, `deliver-ticket` runs it for you, and `closeout` checks that it ran. A project may also trigger it from its merge event. Documentation in Git needs no such step.

Verify any required deployment. Automatic merge does not supply acceptance or deployment evidence. Once the result meets its completion criteria and you have accepted it, explicitly select `closeout` and identify the delivery.

```text
Use closeout for this delivery.
```

That invocation authorizes the scoped completion record, tracker transition, and cleanup of disposable worktrees and local and remote branches. `closeout` verifies ownership and final revisions, preserves unexplained edits and unrelated resources, and reports anything it retained. It does not supply missing acceptance or deployment evidence, and it keeps the delivery open while a check that waited for the merge is unwritten, has not passed, or is not merged itself.

## Learn from selected work

Invoke [retro](../skills/engineering/retro/SKILL.md) manually to learn from selected work and check how earlier improvements performed. You can select the current chat, several chats, Review Proposals such as PRs or MRs, or a delivery and its coordinator chat. It can run during ongoing work.

```text
Use retro for this specification, starting from its coordinator chat and related sessions.
```

Retro examines related work within your selected scope and returns new improvement proposals separately from observations about earlier changes. Proposals can cover project documentation, local skills, checks, and tools. Accepted changes and later observations go into a private journal outside the repository.

You choose which proposals to apply or authorize a scope when invoking the skill.

## Check up the skill pack

Retro starts from work you select. To examine the skills themselves, invoke [skill-doctor](../skills/engineering/skill-doctor/SKILL.md) periodically, for example monthly, in the checkout of the pack.

```text
Use skill-doctor for the last month.
```

A checkup audits every skill as each role reads it, measures how agents used the pack across the local agent histories since the previous checkup, evaluates earlier changes recorded in the private journal, and refreshes current provider prompting guidance. It changes skills only for trends, not single incidents, and opens a pull request with the evidence, eval results, and limitations. Merging stays with you. Its report and baseline go to the private journal for the next checkup.

## Use a shorter route when appropriate

For a small, settled task, invoke `implement` directly with clear authority, writable scope, expected behavior, and verification decisions. It implements and validates the authorized deliveries. A small change needs no agreement about test seams and gets one reviewer for both axes. The result says when no agent has used the product. Standalone publication and tracker changes require separate authority.

Use `diagnosing-bugs` for investigation and `codebase-design` for module boundaries and test interfaces. For a large uncertain effort, `wayfinder` creates a map of decision tickets. Once decisions settle, return to `to-spec` and `to-tickets` before delivery.
