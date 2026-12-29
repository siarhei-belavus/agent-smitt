# Holdout check

A holdout check is an end-to-end check whose author works apart from the author of the product code, so that it tests the Specification and not one agent's reading of it.

## Plan

- The ticket that writes the check marks its Validation Obligation `holdout`.
- Record the names both sides rely on, such as element identifiers, as a Settled Seam.
- Link a scenario document only from that obligation, because Context Assembly reads what Authority Sources and Context Scope name. Without such a document the scenario stands in the obligation, and only the check itself is held out.

## Keep the sides apart

Each side is a separate assignment to its own agent, with its own review:

| | Author of the product code | Author of the check |
| --- | --- | --- |
| Receives | the criteria, the seam, and the fact that a holdout check exists | the criteria, the seam, the scenario, and access to a running build |
| Leaves unopened | the check, its linked scenario, and a ticket written only for it | the product code and its diff |
| Reviewed against | the ticket | the scenario |

A worktree may still contain the other side's work. An agent that has seen it, or that had to do both sides, says so in its result, and the coordinator records a limitation of the check's evidence.

The coordinator acquires a scenario on a Work Tracker or Document Host as the root of its own `Decision Context`, and gives that pack only to the author and reviewers of the check. In Git they read it at its pointer.

## Write the check

Expected results come from the scenario. The check may read input data that the scenario names from the running product, but never a result the product computed as the expected one.

The author may repair how the check drives the product. When the product's result differs from the scenario, they return both results and leave the check failing, even when a project instruction says to repair a test until it passes, because the coordinator decides whose defect it is.

## Run it and judge a failure

The check runs after review, once, on the assembled result: in `deliver-spec`, or in `deliver-ticket` when the ticket keeps the run. A ticket that leaves the run to the Specification completes once the check has passed its review, even while the unfinished product fails it, and its handoff reports the run as pending.

The coordinator compares a failure with the Specification:

- **The product is wrong.** The code author receives the broken criterion, the expected result, and the actual one.
- **The check is wrong.** The failure goes to the author of the check.
- **The Specification allows both.** This is conflicting authority, and a person decides.

Nothing that reaches the code author quotes the check or its linked scenario. This covers review findings, correction assignments, and lifecycle records on a ticket or Specification that their Context Pack includes.
