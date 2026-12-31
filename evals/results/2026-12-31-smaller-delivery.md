# A third less text for a delivery

Change: text that a session loads without need moved behind a condition, and repeats went. The rules stay the same, except in `codebase-design`, whose design tests are now stated once in shorter words. The delivery validator, which no recorded delivery ran, and two files of general test examples are gone.

## Size

Words that one session loads from the skills, without project bindings, counted as in the [review for size](2026-12-30-review-for-size-and-conflicts.md):

| Session | Before | After |
| --- | --- | --- |
| `deliver-ticket`, started directly | 10880 | 7492 |
| `deliver-spec`, fresh run to the handoff | 11431 | 7623 |
| `implement`, from a coordinator | 6084 | 3933 |
| Standards reviewer | 3929 | 3212 |

A ticket with Validation Obligations also loads the implementation contract, 800 words, and one that asks a person loads the rules for requests.

## Scenario runs

Fresh agents at medium effort, on `7876023`, before the repairs below.

| Set | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Delivery, 83 | 79 match, 4 in part | 80 match, 3 in part |
| Document Host, open decisions, standalone, grilling, 110 | 105 match, 4 in part, 1 contradicts | 107 match, 3 in part |

The contradiction is open decision 4: technical questions got a full entry each instead of one line. The cuts did not touch that rule.

## What the runs did not see

Gemini 4 Neon compared the old and the new text sentence by sentence and found four lost rules that the scenarios had not shown. Repaired:

- The implementer read the test rules only before returning, after the tests were written.
- A question asked in the session was recorded without the rules for such a record.
- A ticket coordinator no longer saw what a Validation Obligation must state.
- A checkpoint no longer listed the Document Host pages already written, which recovery needs.

Two smaller repairs: what to do with a silent coordinator, and with a review whose target moved. The seventh finding, checkpoints from before November without execution choices, was left out on purpose.

Scenario runs alone do not show that a cut is safe. Compare the texts as well.

## Reviews with the old and the short text

One Standards reviewer per version, Opus 5.6 at high effort, read the same three past changes. Each reported five blocking findings, four of them the same. The old text's fifth was advisory with the short text. The short text's fifth, a lost result in an effect that was still running, was missing with the old text. One run per version shows no loss and proves no equality.

## Open

- The repairs were not run again on their own. The change that follows this one touches the same files and repeats the affected sets.
- No real delivery has used the shorter text.
