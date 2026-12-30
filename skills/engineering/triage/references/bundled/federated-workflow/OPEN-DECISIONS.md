# Open decisions

An **Open Decision** is a question whose answer changes what is built or verified, and which the agent has no authority to settle. A fact the agent can look up is not one. These are, even when a source states them:

- a rule that looks wrong;
- a criterion its author marked as proposed or unconfirmed;
- two sources that contradict each other.

A **Decision Owner** is the one role whose answer settles an Open Decision. A question that needs two owners is two questions.

## The team file

`docs/agents/team.md` lives in the Ticket Origin Repository. It names who decides what and which documents people read or write. The rows below are examples; each team names its own.

```markdown
# Team

## Decisions

| Role | Owns | Reach |
| --- | --- | --- |
| product (default) | scope, business rules, user-facing text | comment on the source ticket, mentioning its author |
| technical | architecture, data contracts | comment on the specification, mentioning the lead |

## Documents

| Document | Where | Governs | Follows | Who writes |
| --- | --- | --- | --- | --- |
| Story | issue labeled `enhancement` | behavior being changed | <template link> | product |
| Test scenario | test case in the tracker | nothing | <link to the testers' own skill> | the agent drafts, testers review |
```

Either section may be absent. Without `Decisions`, the user settles every question.

- **Owns.** Match a question to this cell, not to the role's name. When no role fits, or two fit equally, the default role owns it.
- **Reach.** A channel where the question has a permanent reference and the agent can read the answer and see who gave it. It links to the place where the team lists who holds the role.
- **Governs.** A document that governs something is an [Authority Source](ARTIFACT-MODEL.md#authority-sources) for it. One that governs nothing is derived and never overrides the Specification.
- **Follows.** A template, a good example, or the project's own skill or instruction. It guides writing only: read a source in whatever form it has. Where such an instruction and the Specification disagree, the Specification wins. A project skill that repairs a failing test until it passes belongs in this cell of the test scenario row, with the exception that it does not apply to a holdout check, an end-to-end check written apart from the product code.
- **Who writes.** Who changes the document on their own initiative. It does not restrict [recording an owner's answer](#record).

The user may hold any role. Their personal agent instructions may name it in a line such as `Role in <project>: product`.

## Life of an Open Decision

### Raise

Record the question with its evidence, and with a recommendation where one can be defended.

Ask everything the work needs, technical design included. The exception is a session that writes a source that governs behavior: the user asked for that document, or the user's known role appears under its `Who writes`. There, ask only what can change behavior, scope, or the size of the work, including a technical question with such an effect. Leave the rest of the technical design to the Specification; the source may list it as a note. Starting from an existing source does not by itself make the session one that writes it, and the user does not have to announce what comes next. When the Specification later uncovers something that changes behavior, it is a new Open Decision for the owner of that behavior.

### Settle or pass on

- **The user's role is unknown.** Show every item with its owner. `3 pass` sends item 3 to its owner.
- **The user's role is known.** Show the user's own items in full. Give all others one line, such as "6 and 7 go to backend", and pass them unless the user takes one.

The user may answer any item, whoever owns it. A passed item is a deferred branch: items that depend on it wait, and the rest of the work continues.

Inside a Map, an Open Decision is a Decision Ticket. Elsewhere, once passed, it becomes a [Human Action Request](LIFECYCLE-ARTIFACTS.md#human-action-request).

### Ask

When the skill the user invoked finishes, it shows the shared understanding, any new document, and the passed questions that are not posted yet together, and posts once the user confirms them all: one request per owner through `Reach`, with numbered items and a line saying that an AI prepared it. When `Reach` names an artifact that does not exist yet, post on the source instead. With neither, return the questions to the user.

Address everyone who holds the role; the first answer settles the item. Ask the user for a name only when the team's list yields nobody.

Mark the request for its owner as the Work Tracker binding says. When the binding defines no mark, tell the user that only the mention leads the owner to the request.

### Answer

A run on work with active requests starts by reading their replies. An owner may also open the work with their own agent: explain the question from the sources and the code, and settle it with them there.

In the channel, only the owner's decision settles an item. Follow up an unclear reply in the same place. Show the user a reply from anyone else and keep the item open. An answer given in a chat or a call counts once it is written in the channel with the name of the person who gave it.

### Record

A settled answer is accepted authority at once, and the Human Response to its request when one was posted. The run that receives it finishes the job at once, without waiting for the session's final confirmation:

1. Write down an answer given in the session with the name of the person who gave it: as a reply to its request when one was posted, otherwise in the artifact being written or in the source, as a note there when it changes no behavior. When neither exists, put it in the session's result.
2. Change the source text the answer affects and link the reply there. A posted reply that changes no text there, as most technical ones, stays a reply until the Specification takes it over.
3. When every item of the request is settled or superseded, record the outcome as [Human Response](LIFECYCLE-ARTIFACTS.md#human-response) says. Requests to other owners keep their marks.
4. [Reconcile](ARTIFACT-MODEL.md#reconcile-affected-work) a Specification or tickets that already exist. A ticket that only this answer held then becomes ready after its [readiness proof](PLANNING-ARTIFACTS.md#readiness-is-proven-at-publication) and a fresh `Complete` Delivery Context through [Context Pack ownership](CONTEXT-PACK.md).

An answer reaches only as far as its owner's role. When a technical answer would change behavior that another role owns, leave the text as it is and raise a new Open Decision for that role. It supersedes the item.

## Scenarios for people

When `Documents` lists a document for test scenarios, planning writes or updates the scenario of an end-to-end or manual Validation Obligation there, in the format of `Follows`, after the user confirms the testing decisions and before the Specification or ticket that links it from the [obligation](IMPLEMENTATION-CONTRACT.md#validation-obligation) is published. Acceptance criteria still state the observable expected result; the scenario's steps, data, and exact checks stay out of the Specification, the tickets, and their comments.

When `Who writes` names someone else to write or review it, ask them through a Human Action Request: through that role's `Reach` when `Decisions` has the role, otherwise as a comment on the scenario. It holds only the ticket that automates that scenario, or nothing when the row says that work does not wait.

## A document that does not exist yet

This applies when a session starts from an idea and the user's known role appears under `Who writes` for a document that governs behavior, or when the user asks for such a document. Otherwise the decisions return to the conversation.

1. Search for an open document that already covers the idea. When one does, tell the user and work from it.
2. When none does, say in one line at the start what the session will produce, such as "No story covers this. I will write a new one at the end." The user may decline.
3. At the end, show the text in the format of `Follows`, and create the document at `Where` once the user confirms. Propose several documents when the result is several independent pieces.
4. Post passed questions after that, on the new document.
