# Cost of a rule: the knee

Change: `grill-with-docs` checks each behavior rule against the code and shows its cost when a little less behavior would save a lot of work, or a little more would cost almost nothing. `to-spec` checks the first case and raises an Open Decision, unless the owner has accepted the cost. A delivery builds an expensive rule as written.

| Run | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Open decisions 1, 1a, 6, 9, 12d to 12h, 13, and 23 | 11 answers as expected | 11 answers as expected |
| Open decisions 12d to 12h, after the fixes | 5 pass | 5 pass |

In the first run both models reported a contradiction in 12h, which by the rules of this set is a failure. The sentence that lets a delivery build an expensive rule was in a file that delivery does not read, while the Material Design Opportunity rule suggested a stop. The exception now stands beside that rule.

## Also fixed after the first run

- The place where an accepted cost is recorded was not named.
- `to-spec` had no step that looks at the cost.
- "Past" and "far past" the knee were both used.
- A passed cost question seemed to hold the story. The story can now be written and names the rule as open.

## First round on a finished story

Scenario 12i was run and not only asked about: each model got a small repository with code and a finished story, started `/grill-with-docs` on it, and returned its first message. The task did not mention cost.

| Repository | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- |
| Team file, user is backend | price rule with its cost and a smaller version, sent to product; no offer of several regions | the same, and several regions offered |
| The same, and the story says that the cost was accepted | price rule not reopened; asks what older orders show; several regions offered | price rule not reopened; asks whether old prices can be recovered; several regions offered |
| No team file | price rule and several regions, both with their cost | the same |

Nobody proposed a new story. In the first run Sonnet did not open `grilling`, because it looked for it in the wrong folder of the test copy. It is one run per case, and only the first message.

## Open

- After `pass` on a cost question in `to-spec`, the text does not say whether the source still counts as ready.
- The cost is an agent's reading of the code. Nothing here measures how often it is right.
- No live session on a real project has used the change.
