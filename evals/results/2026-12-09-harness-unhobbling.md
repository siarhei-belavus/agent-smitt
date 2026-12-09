# Eval results: harness unhobbling, 2026-12-09

Changes from a pass over the workflow against Anthropic's guidance on harness anti-patterns ("Unhobbling agent harnesses", 2026-12-08): fix reviews and a correction-round limit, conditional fact-finding delegation in `grilling`, fewer read-back assemblies in `wayfinder` and `to-tickets`, a narrower provider read-back rule, stated capacity in `deliver-spec`, an effort note in `writing-for-agents`, and a Workflow friction field in checkpoints. Each run used a fresh agent and the prompt in the [evals README](../README.md).

## Final gate

| Set | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| Delivery, 36 scenarios (1–34 with 16a and 24a) | 36 pass | 36 pass |
| Standalone, 10 scenarios | 10 pass | 10 pass |
| Recheck of scenarios 6, 33, 34 after the wording fixes | 3 pass | 3 pass |

Scenarios 33 and 34 are new. Standalone scenario 7 no longer carries the known Context Assembly gap.

## Fixed ambiguities

- Both models read "Standards fix review of the new exact head" as a possible full review; step 6 now names the diff from the previously reviewed head.
- Scenario 33 counted a third fix review after two rounds; it now says the second fix review.
- A reviewer had to infer fix-review mode; the reviewer contract now says that a supplied earlier result with the fix's diff is a fix review.

## Ambiguities left open

Reported by the gate and present before this change: the claim progress note precedes the checkpoint it should extend; `deliver-ticket` step 3 checks merge capability for "changed" repositories before changes exist; `implement` assignment classification does not name a `deliver-spec` Standalone correction; no retry bound for flaky validation; `closeout` without a tracker has no record location; `to-tickets` from conversation authority has no Local Markdown mapping fallback.

## Baseline

Delivery history metrics for 2026-11-09 to 2026-12-09, kept privately, give the before values for the next checkup. Review (Standards and Spec) took 26% of output tokens across providers and 35% for Claude; review sessions per delivery ticket had a median of 10 and p90 of 21.6, against a median of one implementer session.
