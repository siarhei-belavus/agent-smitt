---
name: skill-doctor
description: Check up a skill pack against its real use and current model guidance, and deliver evidence-backed fixes.
disable-model-invocation: true
---

# Skill doctor

A checkup examines a skill pack as a whole: how its instructions read to each role, how agents actually used them since the previous checkup, whether earlier accepted changes helped, and what current model guidance changes. It ends with ranked findings, a pull request for the remedies, and a baseline for the next checkup.

Inputs, with defaults:

- **Pack:** the current repository's skills, including shared contracts.
- **Window:** from the previous checkup's cutoff, recorded in its report, to now; the last 30 days when there is none.
- **Authority:** apply remedies on a branch and open a pull request. Merging stays with the user.

The coordinator owns scope, the incident index, reconciliation, journal writes, and edits. History readers and auditors run as fresh-context workers with [self-contained assignments](references/bundled/retro/ANALYSIS-WORKERS.md#give-self-contained-assignments) and write private artifacts. Keep everything needed to resume in the checkup directory, so a quota stop or compaction loses no finished work. A checkup directory without `report.md` is unfinished: resume it, keeping its window and completed artifacts, instead of starting another.

The run stops early only when no evidence branch can run. Questions do not interrupt it: collect them, including any remedy that would reverse a preference or decision the user stated, which stays unapplied. When a person started the run in this chat, ask them together in the final message; otherwise list them in the report as decisions needed. Merging stays with the user, so the run ends with the report and the pull request.

## 1. Fix the scope

Locate the private journal through the [journal contract](references/bundled/retro/references/JOURNAL.md), resume an unfinished checkup directory or create `checkups/<YYYY-MM-DD>/` as a [run directory](references/bundled/retro/references/JOURNAL.md#run-directories-and-policy), and apply the journal's policy settings. When the journal cannot be read or written, keep the checkup directory in another private location outside the repository and report the gap. Read the latest finished checkup's report and source index when present.

Read the pack's own maintenance instructions, such as `AGENTS.md`, `CONTRIBUTING.md`, and eval or measurement guides. They own the checks, eval gate, generated files, and setup refresh; follow them instead of improvising.

Inventory every history store on the host that may record use of the pack: each agent runtime's transcripts, each orchestrator's threads and delegated children, and archived sessions. Start from the previous source index and look for stores it lacks. Identify the projects that apply the pack and the long-running work in the window, including work that continued after a handoff, with the work tracker and code host each project's bindings name.

Select the journal records due for observation: records of changes to this pack that are `implemented` with a next observation that is not `None`, and `accepted` records whose pull request has merged without implementation evidence. Merging a pull request accepts its remedies: for each remedy that the latest finished report lists as awaiting acceptance and whose pull request has since merged, create its record under the contract, with the merged pull request as its decision source, the merge time as its acceptance time, a note that it was recorded after the merge, and that checkup's metrics as the baseline, and select it.

Completion criterion: the scope file names the pack revision, window and cutoff, each store with its readable date range or a coverage gap, the projects and long-running work, the due records, and the policy sources.

## 2. Measure and read use

Run the pack's measurement tools over the window when it has them, using the tool version that produced the baseline you compare against, and store outputs only in the checkup directory. Then read sessions where the numbers point and where metrics are blind, following [history evidence](HISTORY.md).

Completion criterion: every store has metrics, read evidence, or a named gap, and every user correction in the read sessions is in the incident index with its source.

## 3. Evaluate earlier changes

First record implementation evidence for due changes that have merged: a change is effective once the installed skills reflect the merged revision. Verify that through the pack's setup refresh when its instructions allow you to run it, or by comparing the installed copy with the merged text, and record the revision with the earliest time you can show it was installed, such as from the installed checkout's history; when you cannot show an earlier time, use the time you verified it and count exposure only from then. When neither verification is possible, record the gap, leave the change `accepted`, and do not evaluate it this time. Then evaluate each due record by [prior-change evaluation](references/bundled/retro/PRIOR-CHANGES.md), treating the window's histories as the selected histories and comparing against the record's baseline, success criterion, and reconsideration criterion. When the record's planned observation period has not elapsed, save the partial exposure as an observation and keep the record due for the next checkup.

Completion criterion: each due record has a saved observation, a non-applicability result, or a named gap, written under the journal's safe update procedure.

## 4. Audit the instructions

Audit by [instruction audit](AUDIT.md), including the refresh of provider guidance: in full for skills changed since the previous checkup or implicated by this window's evidence, and by sampling the most used role paths for the rest. When the pack has comprehension evals, run them once on the current text; ambiguities the agent reports are findings even when its answers pass.

Completion criterion: every skill in scope is audited, sampled, or has a named gap, including guidance pages that could not be fetched, and every finding cites its location and evidence.

## 5. Reconcile and choose remedies

Join measured, read, and audited evidence into issues, one per cause with all its evidence attached. An issue earns a change to the skills when it is a trend: the same cause in at least two independent incidents, a measured shift, a defect in the text itself, or a standing preference the user stated. A single incident goes to the watch list with the evidence that would confirm it.

Generalize each remedy to the principle behind the incidents and place it with the rule's owner. Prefer deleting, merging, or sharpening an existing rule over adding one. Friction from environments, quotas, or particular tools, and limits of a model that no instruction would change, go to the report rather than into the skills, and findings owned by a project go to a section for a `retro` on that project.

Rank issues by demonstrated consequence; rank a defect in the text by the consequence a literal reader would meet. The report separates effects of earlier changes, proposed remedies, the watch list, out-of-scope findings, and coverage gaps. Each remedy names its evidence, owning file, expected behavior, and how the next checkup will observe it. Say so when no change is justified.

Completion criterion: every incident belongs to an issue, the watch list, or the out-of-scope section, and every proposed remedy has evidence and an owner.

## 6. Apply and validate

Apply the remedies on a new branch in a separate worktree, following the pack's editing rules. Run its full checks before every push.

- Add or update eval scenarios for each changed behavior, and run the pack's eval gate on the final text. A later edit makes the gate stale for every scenario whose entry skill or any file it reaches through links the edit changes; rerun those, with the full checks.
- Before opening the pull request, get a fresh review of the whole diff against the base from the strongest available model, and also from another model family when one is available, looking for lost safeguards, contradictions, and sentences a literal reader would misapply. A fix made in response gets a fresh review of its own diff.
- Open the pull request with the evidence for each issue, the eval results, and the limitations.

Everything this run writes to the repository or the pull request, including commits, eval scenarios, and result files, is public: keep private project and service names, ticket keys, people, and message text out of it.

Completion criterion: checks and the eval gate pass on the pushed head, review findings are fixed or answered, and the pull request describes the result.

## 7. Record the checkup

Write `report.md` and the source index to the checkup directory, with the next checkup's due date and the records it must observe. Record the window's cutoff and, when a person verified them, the user's provider accounts. When the user accepts a remedy in this run, create its journal record under the contract with this checkup's metrics as the baseline. List the others as awaiting acceptance with their pull request, carrying forward those from earlier reports whose pull requests have not merged, so the next checkup records them once merged.

Completion criterion: the report and source index are saved, and each accepted remedy has a journal record or a named recording gap.
