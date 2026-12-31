# Test surface

Module, Interface, and Seam are used as the [module vocabulary](MODULE-VOCABULARY.md) defines them.

Exercise a module only through its interface at its seam. Assert behavior observable to a caller, not private state, internal ports, collaborator calls, call sequences, or implementation structure. A good test reads like a specification and survives changes to private decomposition.

Acceptance criteria, domain invariants, and credible failures determine the required cases. A past bug may motivate a regression test, but the test names and asserts the behavior that must hold rather than the historical implementation mistake.

## Tiers and stand-ins

Prove each rule once, at the cheapest seam that faithfully exercises it; keep database, process, and end-to-end tests for wiring plus a representative journey. For an effectful module, invoke its interface and observe the resulting state or message through a stand-in for the declared external system. A stand-in for a real adapter passes the same contract tests as that adapter; tests do not assert the stand-in itself.

### Time

Tests control time instead of spending it. Drive time the module owns (polls, retries, debounce, expiry, animation) through a clock or scheduler seam in its interface, and wait for the observable event that ends each step. When the module offers no such seam, add one. Poll with a bound only a real external system that gives no completion signal.

Real time is an exception: a race that only real scheduling exposes, or that external system. Mark it next to the wait with `Real time: <race or system>; <why a controlled clock or event cannot prove it>`. Timeouts per test and per wait stay at the runner defaults; a raised timeout is the same exception and carries the same note.

## Suite shape

Every new case, including a regression case, goes into the suite that owns the behavior under current ownership and extends that suite's fixtures, setup, or case table. No file, `describe`, or test name records which fix introduced a case. When a case is added for one member of a peer family (tools sharing a helper, routes of one service, lifecycle states), check the whole family against the same invariant and prefer one table-driven case set. Before returning, reread each touched suite as a whole; it is done when its structure would not reveal the change order. This is the `codebase-design` Final state rule applied to tests.

## Test smells

- **Cannot fail for its claim**: an echo or round-trip of the input (`parse(x)` equals `x`), an expected value recomputed the way the code computes it, assertions on the test double or on a hand-maintained copy of production data, reading source text, type or existence checks, absence of retired code, or assertions that also pass on an error response. Take expected values from an independent source of truth: a known-good literal, a worked example, the spec.
- **Pins incidental detail**: exact copy, styling, animation, layout indices, or wording that no acceptance criterion or contract fixes.
- **Spends real time**: a sleep, a wait whose bound derives from a production interval, a stand-in polled at production cadence, or a raised timeout, without a `Real time:` note naming an admissible reason from [Time](#time).
- **Oracle shares the prompt's source**: an expected value, fixture, or golden answer taken from the same text that a production prompt, example, or instruction was written from, such as a ticket's sample titles used both in a prompt example and in the golden oracle. The test passes because the model copies the example, not because the behavior holds. Write the oracle from independent data and keep prompt examples generic.
- **Asserts on a superseded output**: an assertion on a first attempt, draft, or intermediate reply while the contract governs the final one, such as checking a criterion on the first model answer when a retry replaces it. Assert on the output the caller finally receives.
- **Duplicate proof**: the same invariant asserted at several tiers without a tier-specific risk.
- **Change-shaped or uneven suite**: a suite that breaks [Suite shape](#suite-shape).
