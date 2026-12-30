# Living source and source drift

Change: two terms replace phrases that were spelled out in every file. A **living source** was "a ticket or document that people maintain". **Source drift** was the section "When a source changes". The behavior is meant to stay the same.

| Run | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Delivery 45 to 55, open decisions 6, 17, and 23 to 26, and two extra cases about the terms | 19 pass | 19 pass |
| Four questions about the last step of `deliver-ticket` and the definition, after the fix | 4 pass | 4 pass |

## Fixed after the first run

- `deliver-ticket` step 9 already used "drift" for a moved head or proposal, which returns the work to an earlier step. Next to it, source drift could be read the same way, so that finished code would be reworked without the question. Moved heads and proposals are now called stale, the word the pack already used for evidence that no longer holds, and "drift" as a term means source drift only. After that change both models answered the four questions again, and two more about `deliver-spec` and automatic merge, without failures.
- The definition could cover a Specification that a person edits. It now says that people, not this workflow, keep editing a living source.

## Open

- No text says by name that an ADR is not a living source; both models inferred it.
- The other delivery scenarios were not rerun.
