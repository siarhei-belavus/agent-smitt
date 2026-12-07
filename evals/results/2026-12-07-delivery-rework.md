# Eval results: delivery instruction rework, 2026-12-07

Runs during the rework of the delivery skills on branch `ai/modernize-federated-delivery`. Each run used a fresh agent and the prompt in the [evals README](../README.md). Grades are the agent's own comparison with the Expected lines, checked by hand for every non-pass.

## Gate after the review and correction-tail fixes

Run on the text of commit `fd29a27`, with Claude Sonnet 5.5 only; the Opus run was skipped to save quota and is still owed.

| Set | Claude Sonnet 5.5 |
| --- | --- |
| Delivery, 34 scenarios (1–32 with 16a and 24a) | 34 pass |
| Standalone, 10 scenarios | 10 pass |

Reported ambiguities, fixed in the next commit: scenarios 21 and 32 did not say that the earlier conversation was also started by the user; scenario 29's Expected line kept the old conditional Spec refresh; standalone scenario 3 did not say that `spec.md` exists; standalone `implement` said to review "once" and then to review again; an in-session liveness question had no rule for where it is recorded before termination is proven. Ambiguities left open: the size of the full design reading for one-line fixes, no iteration cap on Blocking-fix loops, and which skill creates the ticket a larger-than-a-correction request turns into.

## Earlier gate

The gate below predates the review and correction-tail fixes.

Run on the text of commits `1f20b6d` and `ae77029`, after all fixes below.

| Set | Claude Sonnet 5.5 | Claude Opus 5.5 |
| --- | --- | --- |
| Delivery, 25 scenarios | 25 pass | 24 pass, then 25 after the scenario 22 fix |
| Standalone, 10 scenarios | 9 pass, then 10 after the `closeout` fix | 9 pass, then 10 after the scenario 5 fix |
| Recheck of changed scenarios (delivery 3, 22, 23, 24; standalone 4, 5, 8) | 7 pass | 7 pass |

## Secondary signal

| Set | Model | Result |
| --- | --- | --- |
| Delivery, 21 scenarios | GPT-6 Luna, medium effort | 17 pass, 4 partial. All four traced to wording fixed afterwards: reachability under indeterminate liveness, provider merge on an integration branch, the files a step depends on after compaction, and records that are not written. |

GPT Sol was not available from the configured providers at the time.

## Earlier runs and what they changed

| Run | Result | Fixed in the instructions |
| --- | --- | --- |
| GPT review of the first rewrite | 3 defects | Context Assembly forbidden to its own delegate; fast-forward path readied a proposal that does not exist; terminal handoff required a proposal merge |
| Delivery scenarios 1–18, Claude and GPT | All matched intent | Undefined "branch file"; handoff match shorter than recovery's terminal test; correction IDs assumed provider IDs; human boundary released a foreign claim |
| Standalone, `main` versus branch | Branch never lower than `main`; review without subagents 1 → 3, closeout 2 → 3 | Repository ID without a binding; checkout and stop rules in standalone `implement`; specification question in every `code-review`; tracker-only closeout; a branch-only stop in `resolving-merge-conflicts` reverted |
| Delivery, Claude Opus, first final run | 21 pass | Foreign-claim completion criterion; republishing a head corrected in bundle validation; open-ended progress-note cadence |
| Correction scenarios 21–24 | 5 of 6 pass | Scenario 3 separated from a human restart; batch proposals kept in draft; requested seam changes approved by the request |

## Known gaps

- Standalone `to-tickets` rates 2 of 5: each local ticket still passes a Context Assembly subagent before `ready-for-agent`.
- The evals test how agents read the instructions, not how a full delivery behaves. Use [delivery history metrics](../history/README.md) for that.
