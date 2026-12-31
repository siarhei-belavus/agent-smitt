# One mechanism for corrections, and fewer records

Change: a correction after a handoff follows the same rules for a Specification and for a single ticket, and a small change has one light path everywhere. The tracker holds only what Git and the Code Host cannot show. One reviewer covers a fix, and Advisory findings open no round. Delivery stops without a tracker and a code host. Scenarios 28a and 74 to 84 of the [delivery set](../delivery-scenarios.md), 14a and 18a of open decisions, and 4a, 7b, and 7c of the standalone set are new.

## Runs

Fresh agents at medium effort.

| Run | Version | Claude Sonnet 5.5 | Claude Opus 5.6 |
| --- | --- | --- | --- |
| Delivery, 96 | `dc454eb` | 91 match, 4 in part, 1 contradicts | 91 match, 5 in part |
| Document Host, open decisions, standalone, grilling | `dc454eb` | 106 of 114 match, 8 in part | 110 of 115 match, 5 in part |
| 104 affected scenarios | `52df74f`, with small edits while the runs were going | 95 match, 8 in part, 1 contradicts | 102 match, 2 in part |
| 32 scenarios on the last repairs | `acdc53b` | 32 match | 32 match |

Both contradictions came from the wording of scenarios 28 and 28a, which now say what explains a commit and what a review covered. In the third run Opus read the files in bulk, so that run does not test the links.

## Review by another vendor

Gemini 4 Neon read the change twice.

- First pass: seven blocking and two advisory findings. The shorter records had lost the branch, the scope of an execution, and the results of the last step, so a new agent could not go on after a crash. Two runs could hold one ticket. A closed batch was not published. The scenarios had shown none of this.
- Second pass, on the repairs: four blocking and four advisory findings, all fixed. Among them, a batch closed with "merge" stayed in draft when the agent may not merge.

The last fixes were covered by the 32 scenarios and not by a third review.

## Size

| Session | Before both changes | After the cuts | Now |
| --- | --- | --- | --- |
| `deliver-ticket` | 10880 | 7492 | 7535 |
| `deliver-spec` | 11431 | 7623 | 7659 |

## Open

- Open decision 4 still divides Sonnet: a technical question that also changes behavior is asked in full by one file and passed on in one line by another. It contradicted, matched, and matched in part over three runs. Later the same day the cause turned out to be the scenario, see [open decision 4](2026-12-31-open-decision-4.md).
- The text does not say who makes the pass through the product for a refactor branch without a Specification, or whether a batch review waits for the answer about an unexplained change.
- No real delivery has run with these rules. The scenario runs test comprehension, not execution.
