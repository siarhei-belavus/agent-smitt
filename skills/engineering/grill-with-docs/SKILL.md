---
name: grill-with-docs
description: A one-session interview that sharpens a plan or design through grilling and output-only domain modeling, returning complete Domain Model Deltas.
disable-model-invocation: true
---

Run a `grilling` session with the `domain-modeling` skill in output-only mode. Return the complete accepted decisions and only their applicable Domain Model Deltas with the sharpened plan or design.

When `docs/agents/team.md` exists, read [open decisions](references/bundled/federated-workflow/OPEN-DECISIONS.md) before the first round. It governs who settles each question, `pass`, and active requests on the work. Show passed questions to the user and post them once the user confirms. Output-only limits domain documentation, not the answers, requests, and documents that contract or this skill has you write.

## Find the knee

The **knee** of a rule's cost-value curve is the point past which a little more behavior costs much more work. When the work changes behavior, check each rule against the code before you put it to the user:

- **Past the knee**, a little less behavior would save a lot of work. Offer the smaller version.
- **Before the knee**, a little more behavior would cost almost nothing. Offer the larger version.

In both cases add a `Cost:` line to the item: what the rule costs, in the reader's words, with the technical reason from the code in parentheses. Give no hours. At the knee, leave the line out. When the code does not settle the cost, say so; with a team file, the cost is a question for its technical owner, and the rule waits for the answer.

The choice stays with the owner of the rule. When they keep a rule past the knee, record next to the rule, in the document or in the session's result, that they accepted its cost, so that later planning does not reopen it.

Ask once what the user left out because it looked too big. It may sit before the knee.

## Behavior first, then technical design

This applies when the team file's `Documents` lists a document that governs behavior, such as a story, and the work changes behavior. Otherwise run one interview and return the decisions to the conversation.

1. **Look for the document.** Search for an open one that already covers the idea. When it exists, tell the user and work from it.
2. **Settle the behavior.** Ask first everything that can change behavior, scope, or the size of the work, including a technical question with such an effect. When the effect is on behavior, ask about the effect, such as how fresh the numbers must be, and match the owner to that. The remaining technical questions wait for step 5, however ready they are. `grilling` orders the items within each part, so a decision that is hard to undo comes first among its own.
3. **Agree on what comes next.** Add one numbered proposal to the round that can settle the last of the behavior: whether to write the document when none covers the idea, and whether to go on to the technical design, with the rough number of questions left. When the user's known role appears under `Who writes`, recommend stopping once the document is written. Otherwise recommend going on, without writing one. Leave out what the user has already decided or what does not arise. The answer stands when the same reply opens a new behavior question: settle that one first, then do what was agreed without asking again. A passed question holds nothing here; the document names it as open.
4. **Write the document**, when agreed, before the technical design. Show the text in the format of `Follows` and create it at `Where` once the user confirms. Propose several documents for several independent pieces.
5. **Settle the technical design**, when the user goes on. When they stop, name the remaining technical questions as deferred to the Specification and list them in the document as a note. Pass none of them to an owner.

When the user asks for the document only later, write it from the settled decisions without asking them again, and add the technical answers as a note. When a passed question has nowhere to be posted because no document was written, say so at the end and offer to write it.
