# Eval results: skill-doctor, 2026-12-08

New skill `skill-doctor` with 16 scenarios in [skill-doctor-scenarios.md](../skill-doctor-scenarios.md). Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Final gate

| Run | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| All 16 scenarios, after the review fixes | 16 pass | 16 pass |
| Recheck of scenarios 3, 5, 7, 9, 10, 12, 13, 14, 16 after the gate fixes | 9 pass | 9 pass |
| Recheck of scenarios 3 and 14 after the effective-time fix | 2 pass | 2 pass |

## Earlier runs

Sonnet passed the first 11 scenarios, then scenarios 12 and 13 as they were added. A fresh Opus review of the pull request then found that remedies merged after an unattended run never got journal records and that the gate lacked an Opus run; both are fixed, with scenarios 14 to 16 added.

## Fixed ambiguities

- Questions, including remedies that reverse a user preference, are collected and asked in the final message instead of interrupting the run.
- An unfinished checkup directory is resumed; the window cutoff and verified accounts are recorded in the report.
- Merging a pull request accepts its remedies; the merge is the decision source and acceptance time of the record created afterwards.
- A change's effective time is the earliest time its installation can be shown, otherwise the verification time.
- The journal contract owns run directories and policy settings; a journal without `README.md` has no records yet.
- Attribution of a bug to a delivery is separate from work-scope membership, and only deliveries handed off before the bug count.
- A review fix gets its own fresh review, and gate staleness follows links transitively.

## Ambiguities left open

"Widely shared files" has no threshold; a contradiction between two documents has no rule for which one owns the fix; the start of a planned observation period (merge or installation) is not stated.
