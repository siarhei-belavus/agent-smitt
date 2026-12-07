# Delivery history metrics

These scripts measure how delivery agents actually behaved in local Claude Code and Codex transcripts. Use them to compare a window before an instruction change with a window after it.

The scripts read the history stores without changing them, use only the Python 3.10+ standard library, and print aggregate numbers only.

## Run

Collect one window. Sessions count by the UTC date of their first own record, both ends inclusive:

```sh
python3 evals/history/collect.py --since 2026-11-07 --until 2026-12-07 --out ~/private/delivery-metrics/2026-11-07_2026-12-07
```

Options:

| Option | Default |
| --- | --- |
| `--claude-root DIR` (repeatable) | `~/.claude/projects` and every existing `~/.t3/userdata/providers/*/projects` |
| `--codex-root DIR` (repeatable) | `~/.codex/sessions` and `~/.codex/archived_sessions` |
| `--ticket-pattern REGEX` | `[A-Z][A-Z0-9]+-\d+` |
| `--workers N` | CPU count |

Compressed Codex rollouts (`*.jsonl.zst`) need the `zstd` binary on `PATH`. Without it they are skipped with a warning, and `codex_zst_skipped` in the output counts them.

Compare two runs:

```sh
python3 evals/history/compare.py BASELINE/metrics.json CURRENT/metrics.json [--scope all|claude|codex] [--all-rows]
```

The table shows baseline, current, change, which direction is better, and a verdict for per-session medians, p90 values, means, flag shares, and per-ticket review counts. Totals and other rows without an intended direction are hidden unless you pass `--all-rows`. Compare the same scope, and windows of similar length, with the same version of `collect.py`.

## Keep outputs out of the repository

`metrics.json` and `summary.md` contain no message text, ticket keys, or paths. They are still derived from private chats, so store them outside this repository. `collect.py` refuses an `--out` inside the repository or inside a history store.

## What it measures

Each main or subagent transcript is one session. Each session gets one role:

- `deliver-ticket-coordinator` and `deliver-spec-coordinator`
- `implementer`
- `standards-reviewer` and `spec-reviewer`
- `context-assembly`
- `validation`
- `other`

The role comes from the first applicable signal:

1. Sessions working inside a skill-pack checkout, and pack evals or retrospectives, are `other`.
2. If the session invoked the `deliver-ticket` or `deliver-spec` skill, it is that skill's coordinator.
3. Role words in Skill arguments, the subagent description, the Codex agent name, or the start of the first brief (`Standards only`, `Spec review`, `Implementation Agent`, `Context Assembly`, `Validation Agent`, `/deliver-ticket`).
4. Role files the session read (`STANDARDS-REVIEWER.md`, `SPEC-REVIEWER.md`, `deliver-ticket/SKILL.md`, `implement/SKILL.md`). A session that starts three or more agents counts only as a coordinator or `other`.

A pack file read is any of these:

- a `Read` call;
- an injected skill body: Claude Skill tool or slash command, or a Codex `$skill`;
- a shell command (`cat`, `sed`, `head`, `tail`, `nl`, `rg`, `grep`, and similar) naming the file.

The tool recognizes a pack file by its path tail, `<skill>/<FILE>`, under any install root. It maps bundled copies (`references/bundled/<skill>/...`) and `SKILL.reference.md` to the original file. Skill names come from `skills/*/*/` in this checkout, plus older names such as `coordinate-delivery`.

Per role, `metrics.json` gives count, median, p90, max, total, and mean for these session metrics:

| Metric | Meaning |
| --- | --- |
| `pack_files_distinct` | Distinct pack files read |
| `pack_read_events`, `pack_rereads` | All read events, and reads of a file already read in the session |
| `pack_bytes_read` | Bytes returned by those reads at read time. A multi-file command's output is split evenly between its files. |
| `pack_bytes_distinct_current` | Size of the distinct files in the current checkout |
| `output_tokens`, `input_tokens_uncached`, `cache_read_tokens`, `cache_write_tokens` | Summed from Claude usage records. For Codex, taken from the last cumulative `token_count`, with uncached input = input − cached. |
| `compactions` | Claude `compact_boundary` records, and Codex `compacted` records |
| `active_minutes` | Sum of gaps under 10 minutes between consecutive records |
| `human_questions` | `AskUserQuestion` and `request_user_input` calls |
| `subagents_started` | Agent/Task, `spawn_agent`, and T3 `delegate_task`, `t3_thread_launch`, or `create_threads` calls |
| `human_messages`, `status_pings` | Human messages in main sessions. A status ping is a short message matching phrases such as "как там", "что дальше", "почему так долго", "застряли", "status", or "any progress". |
| `validator_runs` | Shell commands that run `validate_delivery.py` |

Flags, reported as count, eligible, and share:

| Flag | Applies to |
| --- | --- |
| `read_tdd_skill` | Implementers that read `tdd/SKILL.md` or its bundled copy |
| `read_code_review_skill` | Reviewers that read `code-review/SKILL.md` |
| `read_codebase_design_skill` | Standards reviewers that read `codebase-design/SKILL.md` |
| `reread_own_skill_after_compaction` | Compacted coordinators that read their own `SKILL.md` again after a compaction |
| `ran_validator`, `compacted` | Any session |

`tickets` counts reviewer, implementer, and coordinator sessions per delivery ticket. The ticket is the first `--ticket-pattern` match in Skill arguments, the brief, or early user messages. If none matches, the tool tries the branch or working directory, accepting only keys seen in message text. A subagent with no match inherits its parent's ticket. `summary.md` repeats the main numbers as tables and lists the most-read pack files per role.

## Known limitations

- **Heuristic roles.** Roles are inferred, not recorded. Expect a few misclassified sessions per window, especially planning chats that read delivery skills and coordinators resumed from a handoff. Small role samples, such as a handful of coordinators, move medians a lot.
- **Encrypted Codex content.** Codex stores native `spawn_agent` briefs and reasoning as ciphertext. For Codex subagents, the role comes from the agent name and the files read, not the brief. Many Codex subagents also have no ticket key.
- **Injected skill reads.** Skill-tool and `$skill` injections count as reads of `SKILL.md`, with the injected text length as bytes. A harness may re-inject a skill after compaction without a visible record. Shell reads are parsed from command text, so the parser can miss reads through unusual quoting or scripts.
- **Sessions spanning the window.** A session belongs to the window where it started, and all its activity counts there, including activity after `--until`. Rerunning an old window later can add late-arriving subagents, and Claude files deleted by retention disappear.
- **Different token semantics.** Claude and Codex count cached input differently, so compare each provider with itself (`--scope claude` or `--scope codex`) rather than reading the `all` token rows as one population.
- **Pack layout drift.** Pack-checkout detection reads the session's working directory at collection time. File names and current sizes come from the checkout that runs the script, so a renamed file can make `pack_bytes_distinct_current` and the file shares differ between runs.
