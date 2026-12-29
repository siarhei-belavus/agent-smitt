# Holdout check

A holdout check is a new or changed end-to-end check whose author works apart from the author of the product code, so that it tests the Specification and not one agent's reading of it. It has two shapes:

- **Several tickets under a Specification.** One holdout ticket writes the checks, in parallel with the others. They run once, in `deliver-spec`, on the assembled result, so the ticket completes when they pass review and hands off with the run pending.
- **One ticket whose check has a repository of its own.** The check is a separate Repository Delivery and runs in step 8 of `deliver-ticket`.

## Plan

Mark the Validation Obligation `holdout` in the ticket that writes the check, and record the names both sides rely on, such as element identifiers, as a Settled Seam. Link a scenario document only from that obligation, because Context Assembly reads what Authority Sources and Context Scope name. Without such a document only the check itself is held out.

## Keep the sides apart

Each side has its own assignment and its own agent:

- **The author of the product code** receives the criteria, the seam, and the fact that a holdout check exists, with its location when known. They neither open nor run the check, exclude it from suite runs and searches, and leave its linked scenario and a ticket written only for it unopened.
- **The author of the check** receives the criteria, the seam, the scenario, and a running build, and leaves the product code and its diff unopened.

An agent that has seen the other side's work, or did both sides, says so in its result, and the coordinator records a limitation of the check's evidence.

The coordinator acquires a scenario on a Work Tracker or Document Host as the root of its own `Decision Context`, and gives that pack, with this file, only to the author and reviewers of the check.

The check is reviewed on its own, in **Both** mode against its scenario, and again whenever it changes. It stays out of every other Spec review, and no finding about product code is based on it.

## Write the check

The scenario states each expected result, or the rule and input from which the author works it out without the product code, which is not the test smell of a recomputed value. Input may come from the running product, an expected result never does.

The coordinator provides the build, normally from the current integration branch, or from the product delivery when the work is one ticket. While the product cannot run the scenario yet, the author works from the scenario and the seam and says what was not exercised. A check that fails only because the product is unfinished counts as delivered, which overrides the green slices of `implement`.

The author may repair how the check drives the product. When the product's result differs from the scenario, they return both results and leave the check failing, even when a project instruction says to repair a test until it passes.

## Judge a failure

The coordinator compares a failure with the Specification:

- **The product is wrong.** The code author receives the broken criterion, the expected result, and the actual one.
- **The check is wrong,** also when the Specification clearly permits what the product did. The failure goes to the author of the check: after its ticket has closed, a fresh one with the obligation and the scenario's own pack.
- **The Specification is unclear about which result is right.** A person decides.

Nothing that reaches the code author quotes the check or its linked scenario, including review findings, corrections, and lifecycle records in their Context Pack.
