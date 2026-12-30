# Holdout check

**Nobody confirms their own work,** because an author who checks it repeats their own reading of the Specification. An agent that wrote none of the work makes the [pass through the product](EVIDENCE.md#before-a-person-accepts), and an end-to-end check replaces that pass only when its author did not write the product code. Such a check is a **holdout**. A check that the implementer writes with the code is an ordinary test.

**A check is written when it can first give a signal.** One that can run before the merge is written beside the code, because it catches a misread requirement before the user looks. One whose only environment exists after the merge is written [after the user accepts](#after-the-user-accepts), because earlier its first run is expected to fail and every change of behavior rewrites it.

## Plan

Mark the Validation Obligation of a holdout check `holdout`; when that depends on a number of tickets still unknown, the Specification leaves it unmarked and `to-tickets` marks it. Record the names both sides rely on, such as element identifiers, as a Settled Seam. Link a scenario document only from that obligation, because Context Assembly reads what Authority Sources and Context Scope name. Without such a document only the check itself is held out. A ticket whose criteria the check proves, and which does not write it, says only that it exists.

A new or changed end-to-end check is a holdout in these cases:

- **It can run before the merge, and the work has several tickets under a Specification.** It gets a ticket of its own, even when the check covers one slice. That ticket runs in parallel with the others and blocks none. The check runs in `deliver-spec`, on the assembled result, so the ticket completes when the check passes review and hands off with the run pending.
- **It can run before the merge and lives in a repository without product changes.** It is a Repository Delivery of its own in the ticket whose criteria it proves, and runs in step 8 of `deliver-ticket`.
- **It can run only after the merge.** It gets no ticket and no Repository Scope entry. The obligation stays in the Specification, or in the ticket without one, and authorizes the writes in the check's repository.

When the user asks for a holdout in other work, it first needs a Specification with a ticket for the code and one for the check. Without a Specification, publish nothing and send them to `to-spec`.

## Keep the sides apart

Each side has its own assignment and its own agent. The check's reviewers, the agent that runs it, and the agent that makes the pass belong to the check's side: their assignments name this file and supply the scenario and the accepted pack.

- **The author of the product code** receives the criteria, the seam, and the fact that a holdout check exists, with its location when known. They neither open nor run the check, exclude it from searches and, by the runner's own filter, from suite runs, and leave its linked scenario and a ticket written only for it unopened. When the runner has no filter, they run only the suites without the check and say so.
- **The author of the check** receives the criteria, the seam, the scenario, and a running build, and leaves the product code and its diff unopened.

Without a coordinator, the author of the product code starts the check's author. An agent that has seen the other side's work, or did both sides, says so, and that is recorded as a limitation of the check's evidence.

When the scenario lives on a Work Tracker or Document Host, the coordinator acquires it as the root of its own `Decision Context`, and gives that pack only to the check's side.

The check is reviewed on its own, in **Both** mode against its scenario, or against the criteria without one, and again on its own whenever it changes. No other review covers it, including the review of the assembled result, and no finding about product code is based on it.

## Write the check

The scenario states each expected result, or the rule and input from which the author works it out without the product code, which is not the test smell of a recomputed value. Input may come from the running product, an expected result never does.

The coordinator provides the build, normally from the current integration branch, or from the product delivery when the work is one ticket. While the product cannot run the scenario yet, the author works from the scenario and the seam and says what was not exercised. A check that fails only because the product is unfinished counts as delivered, which overrides the green slices of `implement`.

The author may repair how the check drives the product. When the product's result differs from the scenario, they return both results and leave the check failing, even when a project instruction says to repair a test until it passes. In a ticket of its own the difference waits for the assembled run and is noted in the handoff; otherwise the coordinator routes it at once.

When a correction changes the behavior, the scenario [changes first](ARTIFACT-MODEL.md#the-source-changes-first), and the check's author updates the check once, when the batch closes.

## After the user accepts

Checks that can run only after the merge hold neither the handoff nor the merge of the product.

1. The handoff names each one that is not written yet.
2. The user accepts by closing a batch of corrections, asking to merge, which an Automatic merge permission for the Base Branch also does, or merging. The coordinator then starts the check's author, from the final scenarios, and records the execution reference in a progress note so that a later run continues that author instead of starting a second one. When the author is gone, a fresh one gets the same assignment and the branch that exists. When a person merged without telling the agent, the next run on that work starts here, once the proposals that the check needs are merged.
3. The check gets a branch from its repository's Base Branch, its own review, and its own Review Proposal, recorded in a progress note. That proposal is not one of the delivery's final proposals, so [canonical updates](LIFECYCLE-ARTIFACTS.md#canonical-updates) do not wait for it.
4. Once the merged product runs in the check's environment, an agent other than the code author runs the check. When it passes, its proposal is marked ready and merged like any other.

**Complete when:** every such check has passed once on the merged product, and its proposal is merged into its Base Branch. Until then the obligation stays open, and `closeout` reports it.

## Judge a failure

The coordinator compares a failure of the check or of the pass with the Specification and fixes neither side, because they know both:

- **The product is wrong.** The code author receives the broken criterion, the expected result, and the actual one, in `deliver-spec` always as a Regular correction.
- **The check is wrong:** it departs from the scenario, or expects more than the scenario and the Specification do. The failure goes to its author: after the ticket has closed, a fresh one with the obligation and the scenario. A defect that a reviewer finds in the check goes the same way.
- **The scenario is wrong or contradicts the Specification.** This is an Open Decision for whoever [reviews that document](OPEN-DECISIONS.md#scenarios-for-people), or for the user when nobody does, and the check follows the corrected scenario.
- **The Specification is unclear about which result is right.** A person decides.

Nothing that reaches the code author quotes the check or its linked scenario, including review findings, corrections, and lifecycle records in their Context Pack.
