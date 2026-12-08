---
name: skill-doctor
description: Check up a skill pack against its real use and current model guidance, and deliver evidence-backed fixes.
disable-model-invocation: true
---

# Skill doctor

A checkup examines a skill pack as a whole: how its instructions read to each role, how agents actually used them since the previous checkup, whether earlier accepted changes helped, and what current model guidance changes. It ends with ranked findings, a pull request for the remedies, and a baseline for the next checkup.

Inputs, with defaults:

- **Pack:** the current repository's skills, including shared contracts.
- **Window:** from the previous checkup's cutoff to now; the last 30 days when there is none.
- **Authority:** apply remedies on a branch and open a pull request. Merging stays with the user.

The coordinator owns scope, the incident index, reconciliation, journal writes, and edits. History readers and auditors run as fresh-context workers with [self-contained assignments](references/bundled/retro/ANALYSIS-WORKERS.md#give-self-contained-assignments) and write private artifacts. Keep everything needed to resume in the checkup directory, so a quota stop or compaction loses no finished work.

The run is unattended when a scheduler or another host started it, or when nobody is in the chat. It stops entirely only when no evidence branch can run. A remedy that reverses a preference or decision the user stated is not applied without the user: ask about it when the user is in the chat, otherwise list it as a decision needed; either way the rest of the run continues. Other questions go into the report as decisions needed. Merging stays with the user, so an unattended run ends with the report and the pull request.

## 1. Fix the scope

Locate the private journal through the [journal contract](references/bundled/retro/references/JOURNAL.md) and create `checkups/<YYYY-MM-DD>/` inside it for this run's artifacts. When no journal exists, create it as the contract describes; when it cannot be read or written, keep the checkup directory in another private location outside the repository and report the gap. Read the latest earlier checkup's report and source index when present. When the journal has `retro-policy.md`, apply its context and reporting settings.

Read the pack's own maintenance instructions, such as `AGENTS.md`, `CONTRIBUTING.md`, and eval or measurement guides. They own the checks, eval gate, generated files, and setup refresh; follow them instead of improvising.

Inventory every history store on the host that may record use of the pack: each agent runtime's transcripts, each orchestrator's threads and delegated children, and archived sessions. Start from the previous source index and look for stores it lacks. Identify the projects that apply the pack and the long-running work in the window, including work that continued after a handoff, with the work tracker and code host each project's bindings name.

Select the journal records due for observation: implemented changes whose observation plan falls in the window, and accepted changes whose pull request has merged without implementation evidence.

Completion criterion: the scope file names the pack revision, window, each store with its readable date range or a coverage gap, the projects and long-running work, the due records, and the policy sources.

## 2. Measure and read use

Run the pack's measurement tools over the window when it has them, using the tool version that produced the baseline you compare against, and store outputs only in the checkup directory. Then read sessions where the numbers point and where metrics are blind, following [history evidence](HISTORY.md).

Completion criterion: every store has metrics, read evidence, or a named gap, and every user correction in the read sessions is in the incident index with its source.

## 3. Evaluate earlier changes

First record implementation evidence for due changes that have merged. Then evaluate each due record by [prior-change evaluation](references/bundled/retro/PRIOR-CHANGES.md), treating the window's histories as the selected histories and comparing against the record's baseline, success criterion, and reconsideration criterion. When the record's planned observation period has not elapsed, save the partial exposure as an observation and keep the record due for the next checkup.

Completion criterion: each due record has a saved observation, a non-applicability result, or a named gap, written under the journal's safe update procedure.

## 4. Audit the instructions

Audit every document in scope by [instruction audit](AUDIT.md), including the refresh of provider guidance. When the pack has comprehension evals, run them once on the current text; ambiguities the agent reports are findings even when its answers pass.

Completion criterion: every skill and role path in scope is examined or has a named gap, and every finding cites its location and evidence.

## 5. Reconcile and choose remedies

Join measured, read, and audited evidence into issues, one per cause with all its evidence attached. An issue earns a change to the skills when it is a trend: the same cause in at least two independent incidents, a measured shift, a defect in the text itself, or a standing preference the user stated. A single incident goes to the watch list with the evidence that would confirm it.

Generalize each remedy to the principle behind the incidents and place it with the rule's owner. Prefer deleting, merging, or sharpening an existing rule over adding one. Friction from environments, quotas, or particular tools goes to the report rather than into the skills, and findings owned by a project go to a section for a `retro` on that project.

Rank issues by demonstrated consequence. The report separates effects of earlier changes, proposed remedies, the watch list, out-of-scope findings, and coverage gaps. Each remedy names its evidence, owning file, expected behavior, and how the next checkup will observe it. Say so when no change is justified.

Completion criterion: every incident belongs to an issue, the watch list, or the out-of-scope section, and every proposed remedy has evidence and an owner.

## 6. Apply and validate

Apply the remedies on a new branch in a separate worktree, following the pack's editing rules. Run its full checks before every push.

- Add or update eval scenarios for each changed behavior, and run the pack's eval gate on the final text. A later edit makes the gate stale for every scenario whose entry skill or linked files it changes; rerun those, with the full checks.
- Before opening the pull request, get a fresh review of the whole diff against the base from the strongest available model, and also from another model family when one is available, looking for lost safeguards, contradictions, and sentences a literal reader would misapply.
- Open the pull request with the evidence for each issue, the eval results, and the limitations. Keep private project names, ticket keys, and message text out of it.

Completion criterion: checks and the eval gate pass on the pushed head, review findings are fixed or answered, and the pull request describes the result.

## 7. Record the checkup

Write `report.md` and the source index to the checkup directory, with the next checkup's due date and the records it must observe. When the user accepts a remedy, create its journal record under the contract with this checkup's metrics as the baseline. List remedies still awaiting acceptance in the report, so the next checkup records them once merged. After a merge, follow the pack's local setup refresh and record implementation evidence.

Completion criterion: the report and source index are saved, and each accepted remedy has a journal record or a named recording gap.
