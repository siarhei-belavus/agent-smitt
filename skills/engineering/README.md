# Engineering

Skills for planning, implementing, reviewing, and delivering software. See the [workflow guide](../../docs/workflow.md) for how they compose and the [full catalog](../../docs/skills.md) for invocation details.

## Planning and setup

| Skill | Purpose |
| --- | --- |
| [setup-federated-workflow](setup-federated-workflow/SKILL.md) | Configure provider bindings and domain orientation for a repository or federation. |
| [ask-smitt](ask-smitt/SKILL.md) | Choose a route through the workflow. |
| [grill-with-docs](grill-with-docs/SKILL.md) | Sharpen a design against the codebase and its domain language. |
| [wayfinder](wayfinder/SKILL.md) | Resolve a large uncertain effort through decision tickets. |
| [to-spec](to-spec/SKILL.md) | Turn accepted planning authority into a specification. |
| [to-tickets](to-tickets/SKILL.md) | Split settled authority into executable vertical slices. |
| [triage](triage/SKILL.md) | Prepare incoming reports and requests for execution. |
| [prototype](prototype/SKILL.md) | Gather runnable evidence for a design question. |
| [research](research/SKILL.md) | Investigate a question using primary sources. |

## Design and implementation

| Skill | Purpose |
| --- | --- |
| [domain-modeling](domain-modeling/SKILL.md) | Clarify domain language and route documentation changes. |
| [codebase-design](codebase-design/SKILL.md) | Design deep modules and testable interfaces. |
| [improve-codebase-architecture](improve-codebase-architecture/SKILL.md) | Find opportunities to improve module boundaries. |
| [implement](implement/SKILL.md) | Implement authorized repository deliveries. |
| [tdd](tdd/SKILL.md) | Develop behavior through a red, green, refactor loop. |
| [diagnosing-bugs](diagnosing-bugs/SKILL.md) | Reproduce and investigate failures before fixing them. |
| [resolving-merge-conflicts](resolving-merge-conflicts/SKILL.md) | Resolve merge or rebase conflicts by tracing intent. |

## Review and delivery

| Skill | Purpose |
| --- | --- |
| [deliver-spec](deliver-spec/SKILL.md) | Deliver prepared tickets into shared branches and final specification review. |
| [deliver-ticket](deliver-ticket/SKILL.md) | Deliver one ready ticket across its authorized repositories. |
| [code-review](code-review/SKILL.md) | Review fixed revisions against standards and specification. |
| [retro](retro/SKILL.md) | Diagnose selected work and evaluate prior changes through shared evidence and focused analysis branches. |
| [skill-doctor](skill-doctor/SKILL.md) | Check up a skill pack against its real use and current model guidance, and deliver fixes as a pull request. |
| [review-feedback](review-feedback/SKILL.md) | Draft and publish actionable human review feedback. |
| [change-walkthrough](change-walkthrough/SKILL.md) | Explore a change through end-to-end scenarios. |
| [pr](pr/SKILL.md) | Write a PR or MR description grounded in the final change. |
| [reintegrate](reintegrate/SKILL.md) | Make merged canonical changes effective on a document host. |
| [closeout](closeout/SKILL.md) | Record completion and remove verified disposable resources. |
| [wizard](wizard/SKILL.md) | Generate a guided shell workflow for steps a human must perform. |

## Shared contracts

[Federated workflow](federated-workflow/) owns planning, delivery, provider, domain, and lifecycle contracts. It is reference material, not an installable skill. Required documents are bundled into each consuming skill for distribution. The [private change journal contract](retro/references/JOURNAL.md) belongs to `retro` and works without federation or provider configuration.
