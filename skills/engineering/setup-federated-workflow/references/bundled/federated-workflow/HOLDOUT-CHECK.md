# Holdout check

The author of a holdout check works apart from the author of the product code, so that the check tests the Specification and not one agent's reading of it. A new or changed end-to-end check is a holdout in exactly two shapes:

- **The work has several tickets under a Specification,** even when one check covers one slice. A separate holdout ticket writes the checks, in parallel with the others, and blocks none of them. They run in `deliver-spec`, on the assembled result, and again only when a correction invalidates their evidence, so the ticket completes when they pass review and hands off with the run pending.
- **The work is one ticket whose check lives in a repository of its own,** not in one of the product repositories. The check is a separate Repository Delivery and runs in step 8 of `deliver-ticket`.

When the user asks for a holdout in other work, it first needs a Specification with a ticket for the code and one for the check. Without a Specification, publish nothing and send them to `to-spec`.

When its environment exists only after the merge, the run waits in both shapes, as [verification order](EVIDENCE.md#verification-order) says.

## Plan

Mark the Validation Obligation `holdout` in the ticket that writes the check, and record the names both sides rely on, such as element identifiers, as a Settled Seam. Link a scenario document only from the check's obligation, in the Specification and in that ticket, because Context Assembly reads what Authority Sources and Context Scope name. Without such a document only the check itself is held out.

## Keep the sides apart

Each side has its own assignment and its own agent. The assignments of the check's reviewers and of the agent that runs it name this file and supply the ticket's pack and the scenario.

- **The author of the product code** receives the criteria, the seam, and the fact that a holdout check exists, with its location when known. They neither open nor run the check, exclude it from searches and, by the runner's own filter, from suite runs, and leave its linked scenario and a ticket written only for it unopened. When the runner has no filter, they run only the suites without the check and say so.
- **The author of the check** receives the criteria, the seam, the scenario, and a running build, and leaves the product code and its diff unopened.

An agent that has seen the other side's work, or did both sides, says so, and the coordinator records it as a limitation of the check's evidence.

When the scenario lives on a Work Tracker or Document Host, the coordinator acquires it as the root of its own `Decision Context`, and gives that pack only to the check's side.

The check is reviewed on its own, in **Both** mode against its scenario, and again whenever it changes. It stays out of every other Spec review, and no finding about product code is based on it.

## Write the check

The scenario states each expected result, or the rule and input from which the author works it out without the product code, which is not the test smell of a recomputed value. Input may come from the running product, an expected result never does.

The coordinator provides the build, normally from the current integration branch, or from the product delivery when the work is one ticket. While the product cannot run the scenario yet, the author works from the scenario and the seam and says what was not exercised. A check that fails only because the product is unfinished counts as delivered, which overrides the green slices of `implement`.

The author may repair how the check drives the product. When the product's result differs from the scenario, they return both results and leave the check failing, even when a project instruction says to repair a test until it passes. In a holdout ticket the difference waits for the assembled run and is noted in the handoff; in the one-ticket shape the coordinator routes it at once.

## Judge a failure

The coordinator compares a failure with the Specification and fixes neither side, because they know both:

- **The product is wrong.** The code author receives the broken criterion, the expected result, and the actual one, in `deliver-spec` always as a Regular correction.
- **The check is wrong:** it departs from the scenario, or expects more than the scenario and the Specification do. The failure goes to its author: after the ticket has closed, a fresh one with the obligation and the scenario. A defect that a reviewer finds in the check goes the same way.
- **The scenario is wrong or contradicts the Specification.** This is an Open Decision for whoever [reviews that document](OPEN-DECISIONS.md#scenarios-for-people), or for the user when nobody does, and the check follows the corrected scenario.
- **The Specification is unclear about which result is right.** A person decides.

Nothing that reaches the code author quotes the check or its linked scenario, including review findings, corrections, and lifecycle records in their Context Pack.
