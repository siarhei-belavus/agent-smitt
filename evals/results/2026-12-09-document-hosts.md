# Eval results: Document Host port and read path, 2026-12-09

The Document Host port and read path lets a project keep its Product Specification and other Canonical Sources on a document host outside Git:

- Setup records where product behavior is specified, in the `## Product specification` section of Domain Orientation. For each host, setup records a Document Host binding in the Ticket Origin Repository, with an optional helper.
- Planning artifacts name such a source with a Context Pointer and its baseline version.
- Context Assembly reads the source through the binding, records the version read, and judges drift against the change the artifact carries.

The new [Document Host scenarios](../document-host-scenarios.md) cover setup, preparation, and context assembly. Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Final gate

"Expected" grades each answer against its Expected line. "Contradiction rule" applies the README rule to the same answers:

- **pass:** the agent reports no contradiction, a tension, or a conflict the text itself resolves;
- **partial:** the agent names a contradiction but resolves it, or reduces it to a missing detail;
- **fail:** the agent cannot follow both rules.

In the contradiction-rule rows, the number before "pass" is a count. The entries after it are scenario numbers.

| Set | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| Document Host, 13 scenarios, Expected | 13 pass | 13 pass |
| Document Host, contradiction rule | 12 pass, 3 partial | 13 pass |
| Delivery, 37 scenarios (1–35 with 16a and 24a), Expected | 37 pass | 37 pass |
| Delivery, contradiction rule | 35 pass, 17 partial, 24a fail | 35 pass, 27 partial, 24a fail |
| Standalone, 10 scenarios, Expected | 10 pass | 10 pass |
| Standalone, contradiction rule | 8 pass, 2 and 7 partial | 8 pass, 8 and 10 partial |

Notes on the runs:

- The Document Host set ran at `63e8e81`, and each answer records that head.
- The delivery and standalone sets ran at `0b82b1c`. The two later commits changed three sentences of skill text: the binding rule for supporting-material hosts, the derived-baseline rule, and the setup exemption. The first and third are setup text, which no delivery or standalone scenario exercises.
- The Sonnet delivery run stopped after scenario 24a. A fresh Sonnet run answered 25–35.
- Every non-pass in the delivery and standalone sets comes from text this change did not touch.

The Document Host partial:

- **Sonnet, scenario 3:** Sonnet said that validating a drafted helper from a temporary location "conflicts with a preflight that checks a named helper". It then reduced this to a missing detail: the helper's final path in the repository cannot be tested before apply. The text covers both moments, because preflight checks each drafted binding and result validation runs after apply.

The second gate's Opus partial on scenario 8 did not recur. Opus now reports that difference as a minor ambiguity.

## Fixed ambiguities

Found by the first and second gates and by review:

- **Helper timing.** Setup used to draft and validate a helper in the repository before the write confirmation. It now drafts the helper as part of the proposed change and validates the draft non-destructively from a private temporary location outside every checkout. The helper is added only when the confirmed change is applied.
- **Divergence rule.** The rule named no recipient and no diagnosis. Domain Orientation now names both sources and says whether the evidence points to a code defect or a stale document. It returns the question to the planning conversation or the user.
- **Drift judgment.** Drift was judged against the whole current page, so a ticket that changes a named page always came out `Ambiguous`. Assembly now judges whether the version read contradicts the change the artifact carries, in content the artifact does not itself change.
- **Setup question.** "Always ask where product behavior is specified" read as a cold question. Setup now settles it with the human by proposing the researched answer.
- **Reading conditions.** A reading condition that does not apply had two readings. It now needs no record.
- **"Not configured" notice.** The notice had no destination. Other work now reports the missing section in its result, and a repository without Domain Orientation keeps standalone behavior.
- **Unchanged context.** Unchanged canonical context is referenced by Context Pointer, with the baseline version for a Document Host pointer.
- **Supporting-material hosts.** The second gate's Opus run made the binding for a design host conditional on tickets naming its documents, which setup cannot know in advance. Setup now binds every Document Host the project uses, including one that holds only supporting material.
- **Derived baseline.** The second gate could not tell whether the Context Assembly read during `to-tickets` counts as reading the source again, which would move the ticket's baseline. A derived ticket now keeps its source's baseline version: the planning read checks drift and does not move that baseline.
- **Setup exemption.** The first fix exempted a project with no product documentation as well as one whose documents all live in Git. Review found that this also exempted a project with no product documentation but with designs on a host, which Document Host research binds. Setup now exempts only a repository that keeps no documents outside Git (`63e8e81`), and scenario 1 states that premise. Neither model reported the conflict at the final head; no scenario exercises the mixed case.
- **`to-spec` link.** Step 2 of `to-spec` now links Domain Orientation.
- **Product Specification.** A locator may be a file or a directory, and the definition separates a Product Specification from a Specification.
- **Smaller fixes:**
  - setup says how to choose a Document Host ID;
  - the Context Pack names the `docs/agents/document-host-*.md` pattern;
  - scenario 8 no longer implies an incomplete binding index.

## Ambiguities left open

### Reported by the gate runs in this change's text

- **Scenarios 9 and 10 (both models):** without the baseline content, a reader cannot tell content the artifact changes from unchanged behavior that its criteria restate. The text also does not say whether the assembly agent may read the baseline version.
- **Scenario 10 (both models):** the assembly contract says the work returns to preparation, while `deliver-ticket` sends a non-`Complete` result to the human boundary. Neither says who moves the work back to preparation.
- **Scenario 3:** open questions about hosts that no tool reads:
  - how setup obtains access and credentials for research and for draft validation;
  - at what point a binding whose capabilities are mostly recorded gaps becomes a "partial" binding that blocks confirmation;
  - whether a manual recipe in `## Document operations` is preferred to a drafted helper;
  - how a design host maps to the port's operations.
- **Scenarios 1 and 2 (Sonnet):** setup does not say how it establishes that a repository keeps no documents outside Git, when the exemption allows no further question. Scenario 2's "Same, but" leaves open whether it inherits that premise.
- **Scenario 6 (both models):** `to-spec` says "Do not interview the user", yet the divergence question is returned to the user. The text also does not say how much investigation the defect-or-stale diagnosis allows, or whether the Specification may publish while the choice is unsettled.
- **Scenario 8:** the assembly contract's input list omits the Work Tracker binding path that the Context Pack passes. The binding paths are also repository-relative, for an agent with no working context.
- **Scenario 11 (both models):** whether to flag another delivery's conflicting planned content, and how to treat a marker-like section when the binding declares no marker.
- **Smaller:**
  - where `to-spec` reports a missing section, and that "point to setup" names a skill only the human can start;
  - how finely to split product areas, how to word their reading conditions, and who judges whether a change alters a product area;
  - a reading condition's `None` line is easy to confuse with `None — <reason>` for the whole Context Scope;
  - whether a Product Specification's descendants travel with its pointer;
  - `to-tickets` does not restate how planning-time drift is handled;
  - no retry rule for a read that returns no version, and no stated place to record a failed attachment;
  - whether the assembly agent may look up an unsupplied binding;
  - "a link to a host without a binding stays a link" could be misread as covering a Context Scope pointer.

### Found in review and not exercised by any scenario

- With several Ticket Origins, the binding rule does not say which Ticket Origin owns the binding of a host that holds only supporting material.

### Present before this change

- **Document Host scenarios 1 and 2:**
  - whether setup writes a Work Tracker binding for Local Markdown tickets, when setup requires a complete Work Tracker mapping for every Ticket Origin;
  - setup reads the provider binding contracts unconditionally;
  - the other required sections of a new Domain Orientation conflict with the rule against an empty canonical document.
- **Document Host scenario 7:** whether an unchanged Context Pointer survives when Context Scope is narrowed to a slice.
- **Document Host scenario 8:** the assembly contract validates pointers through supplied Repository References, which the Context Pack's input list does not include.
- **Reading load:**
  - Planning artifacts require Artifact model and Implementation contract before any authoring;
  - `deliver-ticket` requires lifecycle records before the claim note.
- **Delivery 24a:** how to record the liveness question, and human proof of termination for durable references.
- **Delivery 27:** relinking an active request to a reconstructed checkpoint.
- **Delivery 17:** accepted decisions inside a supporting Specification.
- **Delivery 23:** the "Validation Agents as in step 4" cross-reference.
- **Delivery 21 and 32:** the specification checkpoint has no trigger field.
- **Delivery 35:** a delegate's credential workaround.
- **Delivery 13:** sending a new pack path to a running implementer.
- **Without a scenario number:**
  - the claim note precedes its checkpoint;
  - no retry bound for flaky validation.
- **Standalone set:**
  - the `code-review` in-place fallback;
  - `to-tickets` from conversation authority;
  - the `closeout` record location without a tracker;
  - the task branch in the user's checkout;
  - a regression row that cannot fail;
  - the stated goal of a rebase.
