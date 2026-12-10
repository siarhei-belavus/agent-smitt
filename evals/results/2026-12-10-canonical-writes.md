# Eval results: canonical updates on a Document Host, 2026-12-10

Canonical updates let a delivery keep a Product Specification or other Canonical Source on a Document Host in step with its code:

- Planning artifacts record each update as a canonical route, and exactly one executable ticket owns each unapplied route.
- A route in Git needs no extra step. On a Document Host, the delivery reconciles the page at its human handoff, and `reintegrate` makes the content effective after the merge into the Base Branch.
- `deliver-ticket`, `deliver-spec`, and `closeout` carry the matching completion criteria, and `reintegrate` is a new skill.

The [Document Host scenarios](../document-host-scenarios.md) grew from 13 to 29 scenarios to cover these paths. Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Final gate

"Expected" grades each answer against its Expected line. "Contradiction rule" applies the README rule to the same answers:

- **pass:** the agent reports no contradiction, a tension, or a conflict the text itself resolves;
- **partial:** the agent names a contradiction but resolves it, or reduces it to a missing detail;
- **fail:** the agent cannot follow both rules.

In the contradiction-rule rows, the number before "pass" is a count. The entries after it are scenario numbers.

| Set | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| Document Host, 29 scenarios, Expected | 29 pass | 29 pass |
| Document Host, contradiction rule | 29 pass | 29 pass |
| Delivery, 37 scenarios (1–35 with 16a and 24a), Expected | 37 pass | 37 pass |
| Delivery, contradiction rule | 35 pass, 27 partial, 24a fail | 30 pass, 1, 2, 13, 21, 22, 26, 27 partial |
| Standalone, 10 scenarios, Expected | 10 pass | 10 pass |
| Standalone, contradiction rule | 9 pass, 7 partial | 7 pass, 7, 9 and 10 partial |

Notes on the runs:

- The Document Host set ran at `831ed7c`, and each answer records that head.
- The delivery and standalone sets ran at `3c9b446`, the head before the last two correction rounds.
- No GPT-family run was made, because the human direction restricted every run to Claude models. The README asks for one when a change affects wording or stop conditions, so that gap remains.
- Every non-pass in the delivery and standalone sets comes from text this change did not touch:
  - **Delivery, Sonnet 24a (fail):** how to record the liveness question.
  - **Delivery, Sonnet 27:** the human boundary says an in-session answer needs no Resumption Record and no routing change, while a session resumed after runtime termination needs both.
  - **Delivery, Opus 1 and 2:** the claim note precedes the checkpoint it extends. The change added words to the same line, but not the deciding ones.
  - **Delivery, Opus 13, 21, 22, 26, 27:** a new pack path for a running implementer, the missing trigger field in the specification checkpoint, a seam change that could read as larger than a correction, a delegated coordinator that ends its turn with a question, and relinking an active request.
  - **Standalone, Sonnet 7 and Opus 7:** `to-tickets` from conversation authority.
  - **Standalone, Opus 9 and 10:** the stated goal of a rebase, and a regression row that cannot fail.

Why the delivery and standalone sets were not rerun at `831ed7c`:

- The commits after `3c9b446` change five files outside the bundled copies: the Document Host clauses of the `deliver-ticket` handoff criterion, the route wording in `deliver-spec` (`SKILL.md`, `CORRECTIONS.md`) and `reintegrate`, and the premises of Document Host scenarios 15 and 23.
- No delivery or standalone scenario mentions a Document Host, a canonical update, or reintegration (checked with a search of both scenario files).
- One caveat: the changed `deliver-ticket` and `deliver-spec` lines are completion criteria that delivery scenarios reach. With no update owed, the clauses apply to nothing, so I expect the same grades, but the run did not confirm it.

## Fixed ambiguities

Found by the first gate at `3c9b446` and by review. The first gate passed every Expected line for both models, with 28 of 29 passing the contradiction rule and scenario 15 partial for both:

- **Scenario 15 premise.** The scenario had the coordinator size a new acceptance criterion as Regular directly, while `deliver-spec/CORRECTIONS.md` treats it as larger than a correction and requires offering a delivery ticket once. The scenario now has the human decline the offer and keep the criterion in the branch.
- **Scenario 23 premise.** The contradicting edit now happens after the Delivery Context was acquired, so the case is not the acquisition-time `Ambiguous` result of scenario 10.
- **Handoff criterion outcomes.** The `deliver-ticket` criterion demanded a write even when no planned marker is declared, and read as forbidding an in-work planned write. It now lists outcomes: written and recorded, nothing written at this handoff, reintegrated after the confirmed automatic merge, or a Document Host action. The `reintegrate` criterion requires a reported result for every route, including Git and a binding without a marker. The `deliver-spec` criteria carry the same Document Host clause.
- **Routes named by tickets.** A route can appear only on a ticket, while `deliver-spec` and `reintegrate` collected only the routes the Specification names. Both now include the routes its tickets name.

## Open ambiguities

None fails a scenario, and none is required. Candidate fixes for a later change:

- **Scenario 23, both models:** a conflict found by reconciliation is a Document Host action in the handoff, not a Specification Contradiction. Both models resolved it correctly, but only from text in other files. A clause in the `deliver-ticket` handoff step would surface it.
- **Scenario 17, Opus:** for a Specification, `reintegrate` could point to the specification checkpoint in `deliver-spec/RECOVERY.md`.
- **Scenario 15, Opus:** `deliver-spec/CORRECTIONS.md` never says that a correction owes the page nothing; only `LIFECYCLE-ARTIFACTS.md` does. Optional: one clause in `CORRECTIONS.md` saying so.
- **Scenario 15 Expected:** add that the changed authority is recorded on the Specification, which both models already say.
- **Reading cost (scenarios 19 and 29, both models):** re-running `reintegrate` appends a Reintegration result each time, and a Git-only route still goes through full acquisition before the skill finds that nothing remains.

### Minor ambiguities in this change's text

Reported on passing answers, none changes a grade, and each is decided by the text or costs only reading:

- **Document Host 14, Sonnet:** a ticket that owns the route closes with the route unapplied.
- **16, both:** the page is written after the proposals are marked ready, so a merge could come first; Opus also notes that the handoff list ends with closeout while `deliver-spec` does not close out the Specification.
- **18, Sonnet:** "Base Branch" against the recorded final target.
- **20, both:** how the Specification is identified, and how `reintegrate` learns that a ticket targeted integration branches.
- **22, both:** whether the agent still reconciles to compose the content to publish; reintegration meets the same analyst-publishes rule.
- **24, both:** an effective write on a binding with a marker but no earlier write is inferred; "a current state that names no final proposals" could stop a reader.
- **25, Sonnet:** the page is represented only by the reintegration action in the handoff.
- **26, Sonnet:** closeout's authorization covers comments and transitions, not Document Host writes.
- **27, both:** whether the key changes from the Specification to the ticket is implied; the 30-day text could look like a conflict.
- **28, both:** unmarked text depends on assignment by the accepted authority; replacing it before the merge against "replaces superseded text" at the effective result.
- **Delivery 12, Sonnet:** a ticket Document Host write would add a note; none stated, and the scenario owes none.
- **Delivery 23, Sonnet:** whether a Document Host reconciliation applies is unstated, because the scenarios' preamble lists no Document Host. Opus: whether "a specification checkpoint" and "a handoff checkpoint" are the same record; both phrases predate this change.

Present before this change and still open: the claim note precedes its checkpoint, the specification checkpoint has no trigger field, the liveness question has no record form, and the standalone findings listed in the [previous results](2026-12-09-document-hosts.md).
