---
name: grill-with-docs
description: A one-session interview that sharpens a plan or design through grilling and output-only domain modeling, returning complete Domain Model Deltas.
disable-model-invocation: true
---

Run a `grilling` session with the `domain-modeling` skill in output-only mode. Return the complete accepted decisions and only their applicable Domain Model Deltas with the sharpened plan or design.

When `docs/agents/team.md` exists, read [open decisions](references/bundled/federated-workflow/OPEN-DECISIONS.md) before the first round. It governs who settles each question, `pass`, and active requests on the work. Output-only limits domain documentation, not the answers, requests, and documents that contract or this skill has you write.

When the team file's `Documents` lists a document that governs behavior, such as a story, and the work changes behavior, also read [behavior first](BEHAVIOR-FIRST.md) before the first round.

## Find the knee

When the work changes behavior, check each rule against the code before you put it to the user, to see where it sits against the **knee** of its cost-value curve:

- **Past the knee**, a little less behavior would save a lot of work. Offer the smaller version.
- **Before the knee**, a little more behavior would cost almost nothing. Offer the larger version.

In both cases add a `Cost:` line to the item: what the rule costs, in the reader's words, with the technical reason from the code in parentheses. Give no hours. When the code does not settle the cost, say so; with a team file, the cost is a question for its technical owner, and the rule waits for the answer.

The choice stays with whoever answers the item. When they keep a rule past the knee, record next to the rule, in the document or in the session's result, that its cost was accepted, so that later planning does not reopen it.

Ask once what the user left out because it looked too big. It may sit before the knee.
