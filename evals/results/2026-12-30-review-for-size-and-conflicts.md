# Review for size and conflicts

Two reviewers read the whole branch at `fec3a144`: Claude Opus 5.6 looked for text that can go, Gemini 4 Neon looked for instructions that contradict each other. Neither saw the other's findings.

## Size

Words that one session loads from the skills, without project bindings:

| Session | `main` | Before the review | After |
| --- | --- | --- | --- |
| `grill-with-docs`, no team file | 2454 | 3038 | 2648 |
| `grill-with-docs`, team file | 3681 | 4284 | 4195 |
| `to-spec`, tracker and team file | 7054 | 7752 | 7464 |
| `deliver-ticket`, started directly | 10402 | 12116 | 10800 |
| `deliver-spec` | 11007 | 12586 | 11314 |
| `triage`, tracker and team file | 8145 | 8814 | 8564 |

A delivery whose ticket names a source that people edit loads 255 words more, and one with a holdout check about 850 more.

The reviewer found little padding. Most of the cost was text loaded by runs that do not need it:

- "Source drift" is its own file. Every direct delivery used to open the whole artifact model for it.
- The behavior part of the interview is its own file, read only when the team file names a document that governs behavior.
- The condition for a holdout check stands once, in the composition invariants. It stood in four files.

## Conflicts

Nine findings, all fixed:

- A scenario document was called a living source, although an agent may draft it and it governs nothing.
- An answer given in an interview changed the story at once, while `grilling` waits for the user's confirmation. Only an answer to a posted request is now recorded at once.
- `to-tickets` forbade any change of the parent, including a recorded answer.
- A contradiction between a scenario and the Specification skipped the user who is in the chat.
- `deliver-ticket` sent an answered question to `triage` even when `to-tickets` had asked it.
- The source drift rule did not say that a ticket coordinator under `deliver-spec` only reports it.
- Two copies of the steps after a failed check left out holdout checks. They now point to the verification order.
- "An answer reaches only as far as its owner's role" could be read against "the user may answer any item".
- Local Markdown tickets got `ready-for-agent` even when a question held them. The guide for people left out one case in which the user is asked.

## Runs

| Run | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| 67 questions: open decisions 1, 1a, 3, 7 to 12f, 15, 23 to 25, 27, and 31 to 34, without 9a and 12a; standalone 11, 12, and 14; Document Host 3 and 3b; delivery 36 to 55; 12 cases for the conflicts | 67 as expected | 67 as expected |
| 10 questions after three wordings changed | 10 as expected, one after the path to `grilling` was given | 10 as expected |

The wordings changed after the first run: who may accept the cost of a rule, when an answer outside an interview is recorded, and what to recommend when the story already exists. Scenarios 8a, 12f1, 25a, 39b, and 44c1 are new. The Expected line of Document Host 3b no longer asks setup to write the exception for holdout checks into the team file, because `HOLDOUT-CHECK.md` states it.

## What counts as an end-to-end check

A later question from a user showed that no text defined the term, while some repositories call a container test of one service "e2e". Four questions, with scenario 34a among them, were asked on the text before and after a definition was added to the composition invariants:

| Text | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Without the definition | 34a: a separate holdout ticket and a scenario for the testers, reported as a guess | the same |
| With the definition | 34a as expected, and the other three too | the same |

`HOLDOUT-CHECK.md` and `OPEN-DECISIONS.md` use the term without the definition. Planning skills read the composition invariants before either of them.

## Open

- When the user keeps an expensive rule and no document is written, the accepted cost lives only in the session's result, and a later run does not see it.
- Nothing says who publishes a new Agent Brief when a later comment changes the behavior during a delivery.
- Nothing says who starts a check that waits for the merge.
- The fixes were not reviewed again by another vendor. The runs test comprehension, not execution.
