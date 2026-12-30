# Interview: behavior first, then technical design

Change: `grill-with-docs` settles the behavior first. The last behavior round has one more proposal: whether to write the document that governs behavior, and whether to go on to the technical design. This replaces a rule that chose the depth of the interview from the user's role or from what they asked for at the start. The section about a document that does not exist yet moved from `OPEN-DECISIONS.md` into the skill, its only user.

| Run | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Open decisions 1, 3, 4, 7 to 12b, and 15, grilling 5, and six extra cases | 21 pass | 21 pass |
| Open decisions 4, 9 to 12, and 12c, grilling 5, and two extra cases, after the fixes | 11 pass | 11 pass |

The extra cases: a pass or a new question in the reply that also accepts the next step, a refactoring that changes no behavior, a story requested only at the end, `to-spec` in the same chat, and `triage`, which has no such proposal. Readers did not see the Expected lines.

## Fixed after the first run

- A technical question with an effect on behavior could go to the technical owner, although it decides something product owns. It is now asked by its effect.
- `rest ok` together with an answer that opens a new question left the next step undecided. The accepted answer now stands.
- The recommendation did not fit a document that already exists.
- The text pointed to the wrong step for the remaining technical questions.
- A question passed without any document had nowhere to go. The agent now says so at the end and offers to write the document. The words "at the end" were added after the last run.

## Open

- `grilling` still has no threshold for decisions too small to raise.
- The text does not say whether each edit of an existing document needs its own confirmation.
- No live session has used the change, and there was no cross-vendor review.
