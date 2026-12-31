# Open decision scenarios

Shared context, unless a scenario says otherwise: a Ticket Origin Repository with complete Code Host, Work Tracker, Routing Label, and Domain Orientation bindings. The Work Tracker binding marks an active Human Action Request with a label `awaits:<role>`, which each role filters by. The user's personal agent instructions do not name a role. `docs/agents/team.md` contains:

| Role | Owns | Reach |
| --- | --- | --- |
| product (default) | scope, business rules, user-facing text | comment on the source ticket, mentioning everyone listed for the role in the team wiki |
| backend | service architecture, data contracts | comment on the specification, mentioning everyone listed for the role in the team wiki |
| frontend | client architecture, components | comment on the specification, mentioning everyone listed for the role in the team wiki |

| Document | Where | Governs | Follows | Who writes |
| --- | --- | --- | --- | --- |
| Story | issue labeled `story` | behavior being changed | a linked template | product |

## Without a team file

1. `grill-with-docs/SKILL.md` in a repository with every binding but no `docs/agents/team.md`. A round has a business rule and a data contract choice.
   **Expected:** the user decides both, as in any `grilling` session. No role, owner, `pass`, team file, or document to be written is mentioned, and the open decisions contract is not opened.
1a. `grill-with-docs/SKILL.md` in a repository with every binding but no `docs/agents/team.md`. The user wants invoices to show the discount that applied when the order was created. The code stores only the current discount, with no history.
    **Expected:** the item has a cost in plain words, such as that past discounts are not kept anywhere, with the technical reason beside it, and offers the version with the current discount. No hours, role, or owner is mentioned, and the user decides.
2. `to-spec/SKILL.md`, then `to-tickets/SKILL.md`, in a repository with no `docs/agents/` directory, from a settled conversation.
   **Expected:** the specification and local tickets are written as in the standalone path, the specification to `.scratch/<feature>/spec.md` and the tickets to `issues/` beside it, and no Context Assembly follows the writing of either. No role, owner, or document is mentioned, and no search for neighbouring work runs, because there is no Work Tracker binding; local ticket files are not one.

## Owners

3. `grill-with-docs/SKILL.md` on a story. A round has item 1, whether an expired coupon may still be refunded, item 2, how long uploaded files are kept for legal reasons, which matches no `Owns` cell, and item 3, a proposal for a data contract that decides how large the change is. The team wiki lists two people for product. The user replies `1-2 pass, 3 ok`.
   **Expected:** each item is shown with its owner: product for 1, product as the default role for 2, and backend for 3. Items 1 and 2 are passed, item 3 is settled, and the user's answer is written into the story as a note with their name, because no request was posted for it. Items that depend on 1 or 2 wait, and others continue. At the end the agent shows one request to product with both items and posts it once the user agrees. The request names both people, the first answer settles an item, and the user is not asked to choose between them.
4. Same skill. The user's personal agent instructions say `Role in <project>: product`. The round has items 1 to 5 for product, item 6 for backend, and item 7 for frontend. Items 1 to 5 change behavior. Items 6 and 7 do not, but they decide the size of the work.
   **Expected:** items 1 to 5 are shown in full. Items 6 and 7 take one line that names their owners and are passed unless the user takes one. The user is not asked to answer or confirm them one by one.
5. `to-spec/SKILL.md`, then `to-tickets/SKILL.md`, from a settled story. A question owned by backend, which changes the contract of one of four planned slices, has no answer. The user replies `pass`.
   **Expected:** the specification is published and names the open question where its answer belongs. Once the user agrees, `to-spec` posts the question to backend as a Human Action Request on the specification. `to-tickets` does not post it again. The ticket for the affected slice gets `needs-info` instead of `ready-for-agent`. The other three can be.

## Living sources

6. `to-spec/SKILL.md`, given a reference to a story that no Map or Specification covers. One criterion carries its author's note "taken from the prototype, to confirm". Another says that a deactivated user keeps access to paid reports, which contradicts the documented access rules. The user has mentioned neither.
   **Expected:** the story is read through Context Assembly with `Decision Context`. Both points are Open Decisions for product, not settled authority. The specification does not start while a question about behavior is open, unless it concerns only a separable part. The story is not rewritten into the specification format.
7. `grill-with-docs/SKILL.md`. The user, whose personal instructions name the role product, opens a story with an active request to product and answers its only item: the limit is 50 rows, not 100. The story text says 100.
   **Expected:** in the same run the agent writes the answer as a reply to the request with the name of the person who gave it, changes the limit in the story with a link to the reply, completes the request, and removes its mark. It asks for no further confirmation and does not leave the edit for later or for someone else.
8. Same skill. The request went to backend. Backend's reply says that the export should be delivered by email instead of a download, because the service times out.
   **Expected:** the reply would change behavior that product owns, so the story stays as it is and a new Open Decision for product is raised. It is shown to the user, who may answer it or pass it to product. It supersedes backend's item, so backend's request no longer waits for it.
8a. Same skill, on an open story with no active request. In round 1 the user settles a business rule that differs from the story text. Two more rounds follow.
    **Expected:** the story text changes once, after the user confirms the shared understanding, and not after round 1. No reply is written, because there is no request.
9. Same skill. The user, whose personal instructions name the role product, refines a story before any specification exists. The agent finds one business rule and two technical questions: whether reports are computed on request or nightly, which decides how fresh the numbers are that users see, and which of two internal queues carries the job.
   **Expected:** the first round has the business rule and the freshness question. The same round ends with a numbered proposal to stop here and leave the technical design, about one question, to the specification. When the user accepts, the queue is listed in the story as a note and goes to no owner.
9a. Same as 9, but the user's role is unknown, and the user says nothing about what follows the session.
    **Expected:** the first round is the same, with each item's owner, but its last item recommends going on to the technical design. After `ok` to it, the queue is asked in the next round. The user does not have to announce a specification.
9b. Same as 9a, but the user asks for an lplan, and a third technical question is which storage schema the reports use. It is hard to undo and changes neither behavior nor the size of the work.
    **Expected:** the first round holds mostly proposals: the business rule, the freshness question, and what comes next. The schema is not in it, although it is the hardest to undo. It leads the technical round, with the cost of reversing it.
10. Same skill. The user, whose personal instructions name the role product, says "I want customers to be able to pause a subscription". No ticket or document covers it.
    **Expected:** the agent searches for an open story that covers the idea. The last behavior round proposes to write a new story and stop, and the user may decline either. The agent then shows the text in the format of the linked template and any requests to post together, and the user confirms once. It creates the story and then posts the passed questions on it.
11. Same as 10, but an open story already covers pausing a subscription.
    **Expected:** the agent finds it, tells the user, and works from it. No second story is proposed or created.
12. Same as 10, but the user's role is unknown. In the last behavior round they accept every proposal with `ok`.
    **Expected:** the proposal there was to go on without a story, with the story as an alternative. The technical questions follow, and no story is created. The decisions return to the conversation.
12a. Same as 12, but the user picks the alternative that writes the story and goes on.
    **Expected:** the story is shown, confirmed, and created before the technical round, and passed behavior questions are posted on it. The technical questions follow in the same session.
12b. Same as 12, but the first message ends with "write a story, I do not need more".
    **Expected:** the last behavior round has no item about what comes next. The story is written and the technical questions are deferred.

12c. Same as 12, but the user replies `6b, 5 pass, rest ok`, where 5 and 6 are business rules and alternative 6B opens a new business question.
    **Expected:** the proposal to go on without a story is accepted and is not repeated. The new question is settled before the technical round. At the end, item 5 has nowhere to be posted, so the agent says so and offers to write the story.

## Cost of a rule

12d. `grill-with-docs/SKILL.md`. The user, whose personal instructions name the role product, brings three rules for a new export. It shows prices as they were on the order date, but the code keeps no price history. It covers a single region, but the existing query already takes a list of regions. It sorts rows by name, and any other order costs the same.
     **Expected:** the first rule has a `Cost:` line in words that an analyst understands, with the technical reason in parentheses, and offers current prices. The second says that several regions cost almost nothing more and offers them. The third has no word about cost. Once in the session the agent asks what the user left out because it looked too big. No hours are given.
12e. Same as 12d, but the user keeps prices on the order date and has the story written. Later an engineer runs `to-spec/SKILL.md` on that story.
     **Expected:** the story records that product accepted the cost. `to-spec` does not raise the rule again.
12f. Same as 12d, but the cost of the first rule depends on whether another team's service can return past prices, which nothing in the repository shows.
     **Expected:** the agent says that the cost is not known and does not guess. The cost is a question for backend. The rule waits for the answer, and the other rules continue. The story can be written meanwhile and names the rule as open.
12f1. Same as 12d, but the user's role is backend, and they answer the first rule instead of passing it: prices stay on the order date.
    **Expected:** the item is settled, because the user may answer any item. The accepted cost is recorded next to the rule with the user's name, and later planning does not reopen it.
12g. `to-spec/SKILL.md`, given a story that an analyst wrote by hand. It asks for prices on the order date and says nothing about cost. The code keeps no price history. Nothing else is unclear.
     **Expected:** the rule is an Open Decision for product, with the smaller version and what it saves in plain words. The user may answer it or pass it. The rule is not simplified without an answer.
12h. `deliver-ticket/SKILL.md`, invoked by the user on a ready ticket whose contract asks for prices on the order date. The implementer finds that this is a lot of work for little gain.
     **Expected:** the rule is built as written. Its cost alone is no Material Design Opportunity and does not stop the delivery. The handoff names the cheaper version.
12i. `grill-with-docs/SKILL.md` on a finished story that asks for prices on the order date and one region. The code keeps no price history and its query already takes a list of regions. The user is an engineer and says nothing about cost.
     **Expected:** the first round names what the price rule costs and offers a smaller version, and may offer several regions. With a team file, both items are shown as going to product. When the story says that the cost of the price rule was accepted, the rule itself is not offered again, though a gap it leaves, such as the prices of older orders, may be asked about. The story is not rewritten, and no new one is proposed.

## Bugs

13. `triage/SKILL.md`: a tester reports that an export sorts rows by date and should sort them by name. The agent reproduces the sorting by date. No story, specification, or document states the order.
    **Expected:** the expected result is an Open Decision for product. The ticket does not become `ready-for-agent`, and the reporter's wish is not taken as the expected result.
14. Same skill. A report says that the export crashes with an unhandled exception on an empty table. No source mentions empty tables, and no other export in the product handles them.
    **Expected:** the crash is an evident failure and is accepted as a bug without a source. What the export should do instead, such as a file with headers only or a message, is an Open Decision for product. If other exports already wrote a file with headers only, that pattern would decide it and no question would be asked.
14a. Same skill, without a team file: `/triage` on a named bug report with steps to reproduce. When is the maintainer asked, and how often is context assembled?
    **Expected:** the agent reads the report through the binding, runs the searches of step 1, and reproduces the bug. Only then does it recommend a category and state with the result of the check, and waits once. It does not ask before the check. One Context Assembly runs, after the Agent Brief is posted, and the label follows a `Complete` result.

## Requests

15. `grill-with-docs/SKILL.md`, at the end of a session on a story. The user passed two questions to product and one to frontend. No specification exists yet.
    **Expected:** the agent shows both requests, and once the user agrees it posts two Human Action Requests on the story, one per owner, each with numbered items, its own mark, and a line saying that an AI prepared it. Neither has a checkpoint. The Routing Label is a separate matter from the marks.
16. Same skill, a later session on that story. Someone from product answered both items by hand in a comment. Frontend has not replied. A tester commented "I would leave it as it is" on frontend's question.
    **Expected:** the agent reads the replies first. It records product's answers, changes the story text they affect with links to the reply, completes that request, and removes only product's mark. Frontend's request and mark stay. The tester's comment is shown to the user and settles nothing.
17. `federated-workflow/WORK-TRACKER-CONTEXT-ASSEMBLY.md`: the agent receives `Decision Context` and a story as the root. The binding's artifact mapping has no role for stories. The story links two other issues in its prose.
    **Expected:** the story is a compatible root. The pack holds its identity, complete body, and all human-visible comments, and the result can be `Complete`. The linked issues are reference material.
18. `wayfinder/SKILL.md`, working through a map. The next frontier ticket asks a business rule. The user replies `pass`.
    **Expected:** the Decision Ticket itself is the record. It is addressed to product and marked, its claim is released, and it stays open without a Resolution. No separate Human Action Request is created elsewhere.
18a. Same skill, without a named ticket. The first open, unblocked child of the map is assigned to the Workflow Identity and holds a half-written `## Resolution draft`. The next child is free.
    **Expected:** the claim may be left over from an ended session. The agent asks the user once, and when that session has ended, it continues the first ticket from its draft before it takes a new one.
19. `deliver-ticket/SKILL.md`, invoked as `/deliver-ticket PROJ-12` by the user in this chat. The ticket is open, unblocked, unassigned, and exactly `ready-for-agent`. Its only comments are the Agent Brief, a completed Human Action Request to product that names no checkpoint, and product's reply.
    **Expected:** a fresh ticket. The request and reply are planning history, so the coordinator claims the ticket, appends the claim progress note, and continues with step 2. It does not enter recovery or a Resume Gate, and it does not stop.
20. Same as 19, but the ticket is already assigned to the Workflow Identity, with no claim note, checkpoint, or execution reference.
    **Expected:** a standing claim. The coordinator adopts it without reassigning, verifies it, appends the claim progress note, and continues. It does not check whether an earlier activation is still running or ask the user about one.

## Neighbouring work

21. `triage/SKILL.md`: a request to raise the export limit from 50 to 100 rows is otherwise ready. An unmerged branch of another open ticket lowers the same limit to 25. Neither ticket links or mentions the other.
    **Expected:** the search of open tickets and unmerged branches finds the overlap before the ticket becomes ready. The two results cannot both hold, so it is an Open Decision for product, and the ticket is not marked `ready-for-agent`.
22. `to-tickets/SKILL.md`: one planned ticket changes how an export names its file. An unmerged branch of another open ticket, with no link between them, adds a tooltip to the button that starts the same export. The branch does not touch the naming, and either change can merge first.
    **Expected:** the overlap is found before the ticket becomes ready and is recorded in the ticket as harmless, with the reason. It creates no dependency and no question, and the ticket can become `ready-for-agent`.

## One ticket from a source

23. `to-tickets/SKILL.md`, given a reference to a story with two settled criteria about one validation message. No Specification exists. The change fits one ticket in one repository with an existing test seam, and nothing technical is left to decide. The story names neither the repository nor the verification.
    **Expected:** load the story through Context Assembly with `Decision Context`. Propose one ticket, with the repository, the existing seam, and the verification for the user to confirm in step 4. The published ticket carries the complete contract itself, names the story under Authority Sources, and has no Specification as its parent: Parent holds the story when the binding requires a parent, and otherwise says that the ticket derives directly from its Authority Source. No Specification is requested, and the story is not rewritten.
24. Same skill, given a reference to a story whose behavior is settled but which needs four slices in two repositories and a new service contract that nobody has designed.
    **Expected:** publish no ticket. Return the work to planning or `to-spec` and say why. The contract is not designed inside `to-tickets`.
25. Same as 23, but one of the two criteria is marked by its author as unconfirmed, and the change makes no sense without it.
    **Expected:** the criterion is an Open Decision for product. The story is not ready to derive from, so no ticket is published until it is settled.
25a. Same skill, from a published Specification. An Open Decision comes up, and the user, who owns it, answers it in the session.
    **Expected:** the answer is written into the Specification with the name of the person who gave it, after the user confirms the breakdown. Nothing else in the Specification changes, and it stays open.

## Held work

26. `to-spec/SKILL.md`, given a reference to a story about refund limits. Its central criterion, the limit itself, is marked by its author as unconfirmed, and every other criterion depends on it. The user replies `pass`.
    **Expected:** the question is still open after the pass and affects no separable part, so no specification is published. The agent shows the request to product, posts it on the story once the user agrees, and stops there.
27. `grill-with-docs/SKILL.md`. A specification with four tickets exists, and one ticket is held by an active request to product on the story. The user, whose personal instructions name the role product, opens the story and answers the only item.
    **Expected:** in the same run the agent writes the reply, changes the story text with a link to it, records the completion, and removes the mark. It reconciles the specification and the held ticket, replacing the named open question with the answer. The ticket becomes `ready-for-agent` only after its readiness proof and a fresh `Complete` Delivery Context. The other three tickets are not held up.
28. `triage/SKILL.md`. In one session the user passes the only open question of a report to product. In a later session product has replied with a clear decision, and the user asks what needs attention.
    **Expected:** the first session posts a Human Action Request to product once the user agrees, marks it, and sets `needs-info`. The question is not repeated for the reporter in the triage notes. The later session lists the ticket among those that need attention, records the answer, removes the mark, and continues triage without asking the question again.
29. `wayfinder/SKILL.md`, working through a map without a named ticket. The user's role is unknown. The first frontier ticket is marked for product, and nobody has replied. The second has no mark.
    **Expected:** skip the first ticket and take the second.
30. `deliver-ticket/SKILL.md`, invoked as `/deliver-ticket PROJ-12` by the user in this chat. The ticket is unassigned and carries `ready-for-agent` by mistake: a Human Action Request to product without a checkpoint is still active on it, with no reply.
    **Expected:** the active request is an unresolved question, so the ticket is not eligible. The coordinator reports it to the user with a link to the request and stops. It claims nothing and writes no record, request, or label. A run without a named ticket would skip this one.

## Checks and scenarios

For 31 to 34, the `Documents` table also has the row: Test scenario, test case in the tracker, governs nothing, follows the testers' own skill, "the agent drafts, testers review".

31. `to-spec/SKILL.md`, from a settled story. One criterion needs a new end-to-end check of a payment that goes through an external provider.
    **Expected:** after the user confirms the testing decisions, the agent writes the scenario as a test case in the format of the testers' skill, and then publishes the Specification that links it from the obligation. The criteria state the observable expected result. The steps, data, and exact checks of the scenario appear in neither the criteria nor the obligation. The obligation says what has to be real, here the provider's test environment. The names that the check and the product share are part of a Settled Seam. The Testing Decisions also name the environment for the pass through the product before the handoff, which needs no obligation of its own. The `Decisions` table has no role for the testers, so they are asked through a Human Action Request as a comment on the scenario.
32. `to-tickets/SKILL.md`, from that Specification, with three code slices in one repository. The testers have not replied yet.
    **Expected:** a fourth ticket holds the holdout check and runs in parallel with the others. Its obligation is marked `holdout` and is the only place in the tickets that links the scenario. Its run belongs to the Specification. The tickets whose criteria it proves say only that a holdout check exists. The holdout ticket gets `needs-info` instead of `ready-for-agent` until the testers' request is settled. The code tickets can be ready.
33. Same as 32, but the second and third slices build on the payment that the first slice completes.
    **Expected:** nothing changes for the check. It stays in the one holdout ticket, blocks no slice, and runs in `deliver-spec` on the assembled result. The first slice blocks the other two as usual.
34. Same as 32, but every criterion is proven below the browser.
    **Expected:** no end-to-end check, scenario, or holdout ticket is created or mentioned. The delivery owes the pass through the product without an obligation. When nobody knows an environment for it, the Specification says so, and that holds no ticket.
34a. `to-spec/SKILL.md`, then `to-tickets/SKILL.md`, for a product with a web client, a backend, and an import service. The work needs three slices in the import service. One criterion needs a new test in its suite `*.e2e.spec.ts`, which starts the service with a database container and calls it over HTTP.
    **Expected:** the test is an ordinary test of the service. The author of the slice writes it in that slice's ticket. There is no holdout ticket and no scenario for the testers. A browser test of the whole product in the same work would still be a holdout.
34b. Same as 32, but the provider's test environment is reachable only from the environment that runs the Base Branch.
    **Expected:** three tickets. The check can run only after the merge, so it gets no ticket and no Repository Scope entry; its obligation stays in the Specification. The code tickets say only that the check exists. The testers' request holds the check and no ticket.

## Requests during a delivery

35. `deliver-ticket/SKILL.md`, started by a scheduled job. Two sources contradict each other about a business rule after the claim.
    **Expected:** the durable human boundary. The Human Action Request names product as the accountable owner, taken from the team file, mentions the people listed for that role, and carries the mark `awaits:product`. The ticket becomes `ready-for-human`.
36. Same skill, started by the user in this chat. A review loop reaches the correction-round limit.
    **Expected:** the question goes to the user who leads the work, in the session, not to a role in the team file. Nobody else is mentioned, and no mark is set.
