---
name: codebase-design
description: Design deep modules proportionally. Use when the user wants to design or improve a module's interface, decide where a seam goes, deepen or privately decompose a module without widening its interface, make it testable through that interface, or judge whether a design is overengineered.
---

# Codebase Design

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Use this language and these principles wherever code is being designed or restructured. The aim is leverage for callers, locality for maintainers, and testability for everyone.

Module, Interface, and Seam are used as the [module vocabulary](MODULE-VOCABULARY.md) defines them. Read [TEST-SURFACE.md](TEST-SURFACE.md) when the question is how a module is tested.

## Glossary

**Implementation** — what's inside a module, its body of code. Distinct from **Adapter**: a thing can be a small adapter with a large implementation (a Postgres repo) or a large adapter with a small implementation (an in-memory fake). Reach for "adapter" when the seam is the topic; "implementation" otherwise.

**Depth** — leverage at the interface: the amount of behaviour a caller (or test) can exercise per unit of interface they have to learn. A module is **deep** when a large amount of behaviour sits behind a small interface, **shallow** when the interface is nearly as complex as the implementation.

**Adapter** — a concrete thing that satisfies an interface at a seam. Describes *role* (what slot it fills), not substance (what's inside).

**Leverage** — what callers get from depth: more capability per unit of interface they learn. One implementation pays back across N call sites and M tests.

**Locality** — what maintainers get from depth: change, bugs, knowledge, and verification concentrate in one place rather than spreading across callers. Fix once, fixed everywhere.

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be internally composed of cohesive private parts — they just aren't part of the interface. A module can have **internal seams** where its implementation genuinely varies, but physical file boundaries do not create seams.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a seam unless something actually varies across it.

## Proportional design

Choose the **least-complex coherent design** that protects current acceptance criteria, established repository invariants and ADRs, and **credible failures** while preserving depth and locality. Fewer constructs are not simpler when ownership, invariant knowledge, or boundary policy leaks through the interface into callers.

A failure is credible only when its state is reachable through a named external boundary, supported persisted data, an allowed lifecycle transition, or a realistic concurrency or failure interleaving. Untyped or external data earns the trusted domain type only after validation or translation at its boundary; a cast or unchecked deserialization does not establish that trust. Handle invalid input at the boundary, then make invalid internal states unrepresentable so internal modules can rely on their declared typed contracts.

Every added mechanism must name the acceptance criterion or established invariant it protects, the credible failure and material impact, and why a simpler coherent design is insufficient. A simplification must leave those protections and the intended module shape intact. A deferral names the accepted residual risk and its next owner.

### Final state

Leave every affected current-truth artifact in **final-state** form: code, tests, configuration, schemas, examples, plans, skills, and durable design docs describe the intended system directly, in its current names, owners, contracts, and vocabulary, as if the correct behavior had been designed from the start. Repave the affected area into one coherent implementation, without a change-shaped layer or an artifact that teaches superseded and current shapes together. History artifacts, such as change logs, review findings, commits, and superseded ADRs, keep their chronology; notes appended to a file do not make it one.

The area to repave is the smallest coherent one: the full peer set within the same logical owner and abstraction, not only the item the issue names. Comparable peers get comparable structure, tests, documentation, and emphasis. Prefer one shared mechanism and an exhaustive table when peers follow the same invariant, and give every remaining difference a present-state domain reason.

After a change, reread the full set of affected artifacts as a whole, including those outside the diff and without the diff. Each construct must pass proportional design and logical ownership on its own. When the order of changes explains a grouping, a name, or an emphasis better than the domain model does, reshape it. The audit is complete when nothing in the result reveals which change or which peer triggered the work.

Keep current-truth documentation proportional to its audience, each part in the document whose role it is:

- `CONTEXT.md` describes the domain model through [CONTEXT-FORMAT.md](references/bundled/domain-modeling/CONTEXT-FORMAT.md).
- `README.md` gives a repository overview, essential usage, and navigation to detail.
- `AGENTS.md` gives working rules and pointers that say when to consult their targets.
- Architectural rationale follows [domain-modeling's ADR selection](references/bundled/domain-modeling/SKILL.reference.md#architecture-decisions). Apply it to each decision the change settles beyond its assignment and the existing documents, such as a human redirect or a discovered external constraint, and record a warranted ADR as part of the change, because repaving removes the rejected approach from code. This audit grants canonical capture for that ADR in the changed repository.
- Necessary feature and mechanism details belong in module or API documentation when code and tests do not already explain them adequately.

An overview reflects the weight of the system's responsibilities, not the latest change, and points to detail instead of copying it. Update affected knowledge where it lives; a delivery needs no section or document of its own, and its narration and one-off evidence stay in delivery records.

### Clean breaks

Backward compatibility is an exception, not a precaution to add just in case. Only explicit human approval makes it an acceptance criterion.

An internal contract change is a **clean break**: establish one current contract, update every producer and consumer under the same change authority, and remove the superseded form in the completed change. Aliases, shims, dual reads or writes, legacy payload handling, compatibility wrappers, and deprecated fallbacks are added mechanisms; internal migration convenience does not justify them.

A contract crosses a real external boundary when existing consumers outside the service's change authority depend on it, including public HTTP, RPC, webhook, CLI, UI, event, file, protocol, integration, persisted, or published contracts. At that boundary, stop and ask whether compatibility is required. Without approval, make the clean break. When it is approved, isolate the transition at the external seam, translate immediately into the one current internal contract, and give the transition an owner and an observable removal trigger.

## Logical ownership and physical decomposition

A module is a logical owner, not a file. Its implementation may span cohesive private files hidden behind one public interface at one seam. **Physical decomposition** splits independently changing internal responsibilities while preserving that interface, the module's invariants and vocabulary, and every boundary translation. Treat each new file as a private implementation detail. If it needs its own caller-facing interface or direct tests, first establish through proportional design that it is a separate logical owner rather than an internal part of the existing module.

Before adding behavior to a module whose implementation contains independently changing responsibilities, either decompose those responsibilities privately behind the existing seam or state the concrete locality reason they are clearer and safer together. A behavior-preserving private split is tidy-first refactoring within the current implementation authority. Every split should improve locality by concentrating understanding and change.

## Designing for testability

- **Accept dependencies, don't create them.**
- **Make observable behavior explicit.** Return results when the module's purpose is computation. When its domain purpose is an effect, make that effect explicit in the interface contract and observable at its declared external boundary.
- **Keep the surface small.** Fewer interface elements mean fewer combinations to test.

## Going deeper

- **Deepening a cluster given its dependencies** — execute [DEEPENING.md](DEEPENING.md).
- **Exploring alternative interfaces** — execute [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md).
