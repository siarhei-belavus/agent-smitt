# Standalone assignments

A Standalone assignment accepts one or more writable Repository Scope entries. When the user supplies only the current repository and no federated ticket contract, that repository is the single Repository Delivery and the supplied spec, ticket, or conversation is the authority. A Domain Model Delta accepted there is part of the outcome: write it to its routed document.

When authority includes Work Tracker work, reuse the supplied pack or acquire it through [Context Pack ownership](references/bundled/federated-workflow/CONTEXT-PACK.md) with the Ticket Origin Repository and the exact permanent root: `Delivery Context` for a Delivery Ticket, Task, or Bug, and `Decision Context` for a Specification. Report any result other than `Complete` at the applicable clarification, planning, or human boundary.

A Specification supplies planning authority, not writable scope. A specification-backed assignment separately authorizes explicit Repository Scope entries, through the accepted invocation, with outcomes, exact bases, Settled Seams, and Validation Obligations. Keep that assignment separate from the Specification's planning record.

When the assignment supplies no Fixed Review Base, resolve it from the unchanged current `HEAD` before editing. Work in the supplied worktree. Without one, work in the current checkout: keep its uncommitted changes, and when it is on the Base Branch, create a feature branch first so the delivery commits stay off the Base Branch.

A request in conversation is a valid assignment. When it leaves out a fact you need, such as expected behavior in an edge case, ask the user once, together with the seam confirmation below, and propose an answer for each question. A Material contradiction is reserved for conflicts between sources.

Use the complete Settled Seam set and test approaches recorded in the supplied authority. When none exists, identify every existing, changed, and new seam the outcome spans and propose the smallest faithful repository-native test approach and nearest prior art for each. Use `codebase-design` when materially different caller-facing ownership, interface, seam, or contract choices remain. Then ask the user to confirm the complete set once. A [Small](references/bundled/federated-workflow/EVIDENCE.md#size) change, or a fix inside code that an existing suite covers, uses that suite's seam without the question.

Follow [verification order](references/bundled/federated-workflow/EVIDENCE.md#verification-order): after the common implementation and cheap exact-result validation in `SKILL.md`, run one `code-review` over all fixed Repository Targets, both review axes, the authoritative sources, and the same Settled Seam and test-approach records. Fix Blocking findings only in the affected Repository Deliveries, then commit, rerun cheap checks, and run one fix review of the changed heads against the original fixed bases. Once review passes, run any expensive automated checks and repository-owned Validation Obligations; if a later check fails, fix it, refresh cheap checks, run a fix review, and rerun only invalidated checks. When a loop reaches the [correction-round limit](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds), stop and ask the user. Leave any human manual checklist for last on the final reviewed head. A finding that changes scope, acceptance behavior, or a Settled Seam is a Material contradiction.

Standalone implementation changes no Code Host publication, Review Proposal, or Work Tracker state unless the user grants that authority separately. Before using such a grant, read [provider concepts](references/bundled/federated-workflow/PROVIDER-CONCEPTS.md).

In the result, say that no agent has used the product, unless one has.

**Complete when:** any required Context Assembly gate passed, every latest committed head has passed the full ordered verification, the latest review has no Blocking finding, and any separately authorized provider effects are reported.
