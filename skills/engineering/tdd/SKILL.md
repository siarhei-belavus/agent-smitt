---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

# Test-Driven Development

Load the shared [test-surface contract](references/bundled/codebase-design/TEST-SURFACE.md), then run the red → green loop below.

When exploring the codebase, read `CONTEXT.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

Use [tests.md](tests.md) as examples. Load [mocking.md](mocking.md) only when choosing or designing a test double.

## Seams — where tests go

Use the test seams and approaches recorded in the supplied specification, ticket, resolved design decision, or composed authority. Do not ask the user to reconfirm them.

A bug fix or review finding inside code that an existing suite already covers uses that suite's seam and needs no confirmation. For other standalone TDD without a confirmed test-seam set, identify the complete set of existing, changed, and new seams the requested behavior spans. If materially different caller-facing seams remain possible, use `codebase-design` before proposing the set. For each seam, also propose its test approach using the repository's test architecture. Ask the user to confirm the complete set and proposed approaches once; that confirmation governs the TDD run.

Treat the repository's existing test suites, commands, harnesses, fixtures, and naming as its **test architecture**. For each test seam, use its recorded approach; if none is recorded, find the nearest prior art and choose the smallest repository-native approach that **faithfully** exercises the behavior through that seam. Follow the existing approach's conventions and place cases per [Suite shape](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape); a new approach earns its place only when the test architecture cannot exercise the behavior, with the gap stated explicitly.

Before writing tests, record which seams and test approaches are under test. Test only through those seams.

## Anti-patterns

Avoid the shared [test smells](references/bundled/codebase-design/TEST-SURFACE.md#test-smells) and this loop-specific one:

- **Horizontal slicing** — writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead — one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Make a check fail first, then write only enough code to pass it. Don't anticipate future tests or add speculative features.
- **Red is a failing check, not necessarily a new test.** Before adding a case, look for the case that already proves this rule at this seam. Extend that case, its assertion, or its case table until it fails. Add a new case only for a rule no case proves yet, so each rule stays proven once.
- **One slice at a time.** One seam, one failing check, one minimal implementation per cycle.
- **Production refactoring belongs to review.** Test placement does not: after the last green slice, shape the touched suites per [Suite shape](references/bundled/codebase-design/TEST-SURFACE.md#suite-shape) before returning.
