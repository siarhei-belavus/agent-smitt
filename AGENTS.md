# Repository instructions

This repository is the source of truth for the skills under `skills/`.

## Philosophy: one core, many setups

One process never fits every team. The pack is a conceptual core with project
adapters, and it has to serve a multi-repo enterprise team, a solo pet project,
and one skill used alone. This philosophy governs every design choice here.

Check each addition to a skill or shared contract:

- **Cost.** A setup that does not need the addition gets no extra question,
  loaded file, or output from it.
- **Place.** A fact or habit of one team lives in that project's bindings or
  documentation. Setup reaches it through a general question that other teams
  would answer in their own way.
- **Reuse.** An existing concept that covers the need is used before a new one
  is named.

When an addition fails a check, redesign it. If the failure looks justified,
bring the tradeoff to the user before writing it.

## Working rules

When creating or editing agent instructions, apply
[writing-for-agents](skills/productivity/writing-for-agents/SKILL.md), including
its rules for conditional context pointers.

- Keep each skill and all of its relative references in one complete directory
  tree.
- Give every skill a unique `name` in its `SKILL.md` front matter.
- When a skill starts new subagents or delegated chats, require fresh contexts without the parent conversation and self-contained assignments with readable source references. Keep runtime-specific launch parameters in the runtime's instructions.
- State a shared delivery rule once, in its owning contract under `skills/engineering/federated-workflow/`, and link to it from the skills that apply it. Give each role only the files it needs: a caller passes another role's contract by path instead of reading it.
- Keep `implement` and `tdd` focused on implementation. Do not copy reviewer rule sets into them, such as the smell baseline or Blocking criteria in `code-review`; a long rule list distracts the Implementation Agent. Reduce review rounds through review and planning inputs instead.
- Put stable engineering skills under `skills/engineering` and stable personal
  workflow skills under `skills/productivity`. Keep experiments and private
  maintenance tools outside the public catalog.
- Run the installer tests after changing skill layout or installation behavior.
- After changing a skill covered by `evals/`, run its scenario set as described in [instruction evals](evals/README.md).
- After changing skills or updating a checkout with skill changes, follow
  [local setup refresh](CONTRIBUTING.md#refresh-local-setup) before reporting completion.
- Do not add generated Codex symlinks to this repository.
- Keep linked reference sources in their owning directories. Regenerate
  `references/bundled/` with `python3 bin/sync-skill-references`; do not edit
  generated copies directly. Run its `--check` mode before delivery.
- When editing overview documentation, follow the
  [documentation guidance](CONTRIBUTING.md#documentation-and-attribution).

## Agent skills

### Code host

Repository publication and review use the GitHub binding in `docs/agents/code-host.md`.
