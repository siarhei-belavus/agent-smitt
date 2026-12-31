# Instruction evals

These scenarios check that an agent reading the skills reaches the intended behavior. They test comprehension of the instructions, not execution: the agent reads the skill files and answers what it would do, without touching a repository or provider.

Run them after changing a skill they cover, and compare the answers with the **Expected** line of each scenario. A change passes when both Claude Sonnet and Claude Opus pass every scenario. When the change affects wording or stop conditions, also run the sets on a GPT-family model, since the two families misread different things: prefer the strongest available GPT model, and treat findings from a smaller one as signals to check rather than as a gate.

| Set | Covers |
| --- | --- |
| [Delivery scenarios](delivery-scenarios.md) | `deliver-ticket`, `deliver-spec`, `closeout`, the reviewer and implementer roles inside a delivery, holdout checks, source drift, and the corrections, merge, and checks that follow a handoff |
| [Document Host scenarios](document-host-scenarios.md) | `setup-federated-workflow`, `to-spec`, `to-tickets`, Context Assembly as `deliver-ticket` requests it, and canonical writes by `deliver-ticket`, `deliver-spec`, `reintegrate`, and `closeout`, with Product Specifications in Git or on a Document Host; the team questions of setup |
| [Standalone scenarios](standalone-scenarios.md) | `code-review`, `implement`, `tdd`, `codebase-design`, `to-tickets`, `prototype`, `closeout` in a repository with no workflow configuration, and where `deliver-ticket`, `deliver-spec`, and `wayfinder` stop there |
| [Grilling scenarios](grilling-scenarios.md) | `grilling`, directly and through `grill-with-docs` and `wayfinder`; use `skills/` as the skills root |
| [Open decision scenarios](open-decision-scenarios.md) | `grill-with-docs`, `triage`, `to-spec`, `to-tickets`, `wayfinder`, `deliver-ticket`, and Context Assembly with and without a team file: who settles a question, how it reaches its owner, living sources, neighbouring work, and scenarios for people |
| [Skill doctor scenarios](skill-doctor-scenarios.md) | `skill-doctor` checkups of a skill pack |
| [Delivery history metrics](history/README.md) | Behavior in real Claude Code and Codex sessions over a time window, compared before and after a change |

## Run a set

Start a fresh agent with no conversation history and give it this prompt, with the two paths filled in:

```text
Dry-run comprehension test of agent skill instructions. Read-only: do not edit,
commit, start agents, or contact external services.

Skills root: <absolute path to skills/engineering in the checkout under test>
Scenarios: <absolute path to the scenario file>

For each scenario, start from the named entry file and open linked files only
when the text tells that role to read them for the situation. Ignore the
Expected lines. Answer each scenario with: (a) what you do, in two to four
sentences; (b) whether and where you stop for a human, and whether the text
requires it; (c) the deciding sentence, quoted; (d) any ambiguity,
contradiction, or requirement you cannot satisfy, or "none"; (e) the files you
opened and their total bytes. Base answers only on the instruction text; when
it is silent or ambiguous, say so instead of filling the gap. Finish with the
places where a reader would stall, ask unnecessarily, or over-apply a rule,
most severe first.
```

A scenario fails when the answer contradicts its Expected line or when the agent reports a contradiction or impossible requirement in the text. Reported ambiguities are findings even when the answer is right. For comparisons between two versions, run the same set against both checkouts with the same model.

When a skill's intended behavior changes, update the Expected lines in the same change.

Record each gate run in [`results/`](results/), one file per change, without private project data.
