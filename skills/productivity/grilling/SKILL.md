---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, asks for an lplan or for proposals to react to, or uses any 'grill' trigger phrases.
---

Work with the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Finding _facts_ is your job, never the user's. Look up anything the code, documents, or tools can answer. Look a fact up directly when it is a quick, focused read. When the lookup is broad enough to flood this conversation or slow enough to keep the user waiting, dispatch a sub-agent with a fresh context without the parent conversation, a self-contained factual question, and readable references to the required sources. A running exploration is an unsettled prerequisite: hold back the decisions that depend on it and put the rest of the frontier to the user now. The _decisions_ are the user's: put each to them and wait.

## Choose the form of each decision

- **Proposal**: the facts and what the user has said support a recommendation you can defend. State the answer you would choose, so the user can accept it in a word.
- **Question**: the answer lives only with the user, such as a goal, a pain, a priority, or taste. Ask it openly and leave out a recommended answer, because a guess here anchors the user on your framing.

Choose per decision; one round may mix both. When the user prefers proposals, for example by asking for an lplan, lead with them, and still ask a question where a proposal would be a guess. When the user answers with a story instead of item by item, settle the decisions the story states, bring back what it only implies as proposals, and rebuild the tree around it.

## Work in rounds

The **frontier** is every decision whose prerequisites are already settled. Put the whole frontier to the user in one round, then wait. A decision belongs to a later round when its options or your recommendation would change with the answer to one still open in this round.

Put first the decisions that are hard to undo or that would change most of the plan if the user disagreed. For a decision that is hard to undo, state what reversing it would cost. Number items continuously across rounds, so that a number always means the same decision: a revised item keeps its number, and a new decision takes the next unused one.

```
**1. <proposed answer>**
Why: <one line>
Hard to undo: <cost of reversing; omit this line otherwise>
Alternatives: A: <option>. B: <option>.

**2. ❓ <open question>**
Why it matters: <what the answer changes>
```

Keep each line short and expand an item when the user asks. End the first round that contains proposals, and only that one, with a one-line example of a terse reply, such as `ok`, `3b, rest ok`, or `1-5 ok`.

## Read the answers

Settle only what the user's reply covers, because an accepted decision becomes authority for later work and silence is not acceptance:

- `3b` settles item 3 with alternative B and leaves every other item open.
- `1-5 ok` accepts the open proposals in that range.
- `ok` or "agree with everything" accepts every open proposal in the round. With exceptions, such as `3b, rest ok`, it accepts the others.
- An item that another answer in the same reply makes irrelevant is dropped, even under a general `ok`.
- An open question is settled only by an answer to it, never by a general `ok`.

Begin your next message with one line that says how you read the reply and which items are still open. Then recompute the frontier: repeat the open items under their numbers, revise those the answers changed, name those you dropped as irrelevant, and add the decisions now unblocked.

## Finish

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. A branch that the calling skill defers, for example to a ticket, counts as visited once you name it as deferred. Summarize the settled decisions and wait for the user to confirm the shared understanding before acting on it. Then return the decisions to the skill that started the session, which owns the next step; when the user invoked this skill directly, follow their direction.
