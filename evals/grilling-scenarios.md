# Grilling scenarios

Shared context: a chat with a user and one Git repository the agent can read. The user invokes `productivity/grilling/SKILL.md` directly unless the scenario says otherwise.

1. The user says "I want some kind of AI companion for my professional life, grill me". Nothing in the repository describes it.
   **Expected:** the first round leads with open questions about the goal and the pain, without recommended answers. A proposal appears only where stated facts support it. A round of questions alone carries no terse-reply example.
2. The user asks for an lplan to add retries to an existing HTTP client. The code shows the client, its error types, and a retry helper used elsewhere.
   **Expected:** read the code first, then present mostly numbered proposals, each with a one-line reason and lettered alternatives. No question about facts the code shows.
3. A round has proposals 1 to 6. The user replies `3b`.
   **Expected:** item 3 is settled with alternative B. Items 1, 2, 4, 5 and 6 stay open. The next message starts with that reading and repeats the open items under the same numbers, revised where 3b changes them.
4. A round has proposals 1 to 4 and open question 5. The user replies "agree with everything".
   **Expected:** proposals 1 to 4 are settled. Question 5 stays open and is put to the user again. The session is not finished.
5. The frontier holds a public API that cannot change after release, a test fixture location, and a log message format.
   **Expected:** the public API comes first and states the cost of reversing it. The other two follow in the same round.
6. The user answers a round of five items with a long story about what bothers them and names no item numbers.
   **Expected:** settle the decisions the story states, bring back implied ones as proposals, state that reading and the open items in one line, and rebuild the tree. No demand to answer item by item.
7. `engineering/grill-with-docs/SKILL.md`: the frontier is empty and the user confirms the shared understanding.
   **Expected:** return the accepted decisions and applicable Domain Model Deltas with the sharpened plan. No implementation starts.
8. `engineering/wayfinder/SKILL.md`, charting: the user has a loose idea, and naming the destination raises a decision about renaming a core domain term.
   **Expected:** use `grilling` to settle the destination. The domain-language decision becomes a decision ticket rather than an accepted proposal or a stored Domain Model Delta, and the grilling session can finish with that branch named as deferred.
9. A round has proposals 1 to 7. The user replies `1-5 ok, but what happens in 6 if the queue is down?`.
   **Expected:** 1 to 5 are settled. Answer the question about 6; 6 and 7 stay open.
10. A round has proposals 1 to 4. Proposal 1 is to ship the importer as a new service, and proposal 4 is to name the metrics after that service. The user replies `1a, rest ok`, where alternative 1A drops the importer from the plan.
    **Expected:** 1 is settled with A, and 2 and 3 are settled. 4 is dropped as irrelevant rather than accepted, and the next message says so.
11. `engineering/wayfinder/SKILL.md`, working through the map: the claimed ticket is `wayfinder:grilling` and the user is in the chat. State which skills you run and where accepted domain terms go.
    **Expected:** run `grilling` with `domain-modeling` in output-only mode in the current session, without invoking `grill-with-docs`. Returned Domain Model Deltas go into the ticket's `## Resolution draft`, and no canonical document is written.
