# Eval results: skill-doctor, 2026-12-08

New skill `skill-doctor` with 13 scenarios in [skill-doctor-scenarios.md](../skill-doctor-scenarios.md). One fresh agent ran the set with the prompt in the [evals README](../README.md).

| Set | Claude Sonnet 5.5 |
| --- | --- |
| Skill doctor, 11 scenarios | 11 pass |
| Scenario 12, tracker and Review Proposals (added later) | pass |
| Scenario 13, unlinked escaped defects (added later) | pass; how to find a fix and how strong file overlap is were then specified |

Reported ambiguities, fixed before commit: the stop clause for a remedy that reverses a user preference read as halting the whole run; "unattended" had no test; the second fresh review before merge had no trigger; a missing or unwritable journal had no path; a record whose observation period has not elapsed had no rule; "scenarios it touches" was undefined. Scenario 8's Expected line now asks in the chat when the user is present.

Owed: an Opus run of the set on the final text.
