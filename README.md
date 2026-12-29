![Agent Smitt workshop: an idea becomes a specification, delivery tasks, coordinated repositories, and a result approved by a human.](docs/assets/agent-smitt-banner.png)

[![Validate](https://github.com/siarhei-belavus/agent-smitt/actions/workflows/validate.yml/badge.svg)](https://github.com/siarhei-belavus/agent-smitt/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Agent skills for taking an idea through design, specification, implementation, review, and delivery across one or several repositories.

One process never fits every team, so Agent Smitt has a conceptual core and [project adapters](docs/workflow.md#configure-the-repositories). Multi-repo enterprise teams and solo pet projects need different setups, and sometimes one standalone skill is enough.

This is my evolution of [Matt Pocock's skills](https://github.com/mattpocock/skills). It keeps the emphasis on asking hard questions, deep modules, and tests through public interfaces, and extends the workflow with repository-owned provider configuration, shared domain modeling, and coordinated delivery across repositories.

## Install

With Node.js and npm available, run this in your project:

```sh
npx skills add siarhei-belavus/agent-smitt
```

Choose the skills and agents in the installer. To install the complete workflow for Codex or Claude Code:

```sh
npx skills add siarhei-belavus/agent-smitt --skill '*' --agent codex
npx skills add siarhei-belavus/agent-smitt --skill '*' --agent claude-code
```

Add `--global` to install across projects. To browse the catalog first:

```sh
npx skills add siarhei-belavus/agent-smitt --list
```

You can install an individual skill with `--skill diagnosing-bugs`. Its linked reference files travel with it. Skills that compose other skills, such as `implement` using `tdd`, also need those skills installed. Install the full pack for the complete workflow.

[Installation and requirements](docs/installation.md) · [Workflow guide](docs/workflow.md) · [Skill catalog](docs/skills.md)

## Start with the work you have

| Your situation | Start here |
| --- | --- |
| Set up a repository or a group of repositories | `setup-federated-workflow` |
| Sharpen an idea against an existing codebase | `grill-with-docs` |
| Explore a plan without a codebase | `grill-me` |
| Resolve a large effort with unanswered decisions | `wayfinder` |
| Turn accepted decisions into a specification | `to-spec` |
| Split a specification into executable slices | `to-tickets` |
| Deliver a prepared specification through its tickets | `deliver-spec` |
| Deliver one ready ticket across its repositories | `deliver-ticket` |
| Implement a small, settled task directly | `implement` |
| Investigate a failure | `diagnosing-bugs` |
| Learn from selected work and check whether prior improvements helped | `retro` |
| Check whether the skills still fit how agents use them | `skill-doctor` |
| Choose a route through the skills | `ask-smitt` |

Ask your agent to use a skill by name. Invocation syntax depends on the agent. For example:

```text
Use grill-with-docs to work through adding team invitations.
```

## The main workflow

```mermaid
flowchart TD
    Setup([Configure repositories]) --> Effort{Design fits one session?}
    Effort -->|Yes| Idea["grill-with-docs<br/>Sharpen the idea"]
    Effort -->|No| Wayfinder["wayfinder<br/>Resolve open decisions"]
    Wayfinder --> Spec["to-spec<br/>Capture accepted decisions"]
    Idea --> Evidence{Need runnable evidence?}
    Evidence -->|Yes| Prototype["prototype<br/>Gather evidence"]
    Prototype -.->|Findings| Idea
    Evidence -->|No| Scope{Several delivery slices?}
    Scope -->|No| Implement["implement<br/>Build the settled change"]
    Scope -->|Yes| Spec
    Spec --> Tickets["to-tickets<br/>Define vertical slices"]
    Tickets --> Whole["deliver-spec<br/>Coordinate the specification"]
    Tickets --> Delivery["deliver-ticket<br/>Deliver one ready ticket"]
    Whole --> Human
    Delivery --> Human([Human acceptance<br/>Review and merge as needed])
    Implement --> Human
    Human --> Close([closeout<br/>Record and clean up])
    Human -.->|Product specification on a Document Host| Reintegrate["reintegrate<br/>Make merged changes effective"]
    Reintegrate -.-> Close

    classDef planning fill:#dbeafe,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px
    classDef discovery fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95,stroke-width:1.5px
    classDef execution fill:#dcfce7,stroke:#22c55e,color:#14532d,stroke-width:1.5px
    classDef human fill:#fef3c7,stroke:#f59e0b,color:#78350f,stroke-width:1.5px
    classDef neutral fill:#f1f5f9,stroke:#94a3b8,color:#334155,stroke-width:1.5px

    class Idea,Spec,Tickets planning
    class Wayfinder,Prototype discovery
    class Implement,Delivery,Whole,Reintegrate execution
    class Human human
    class Setup,Effort,Evidence,Scope,Close neutral
```

Keep idea refinement, specification, and ticket preparation in one conversation. A ready ticket carries the decisions another conversation needs to execute it. Use `handoff` when ownership or repository context changes.

`deliver-ticket` prepares isolated repository worktrees, delegates implementation and review, publishes proposals, and validates one ticket's combined result. It leaves the ticket open for explicit closeout.

`deliver-spec` schedules prepared tickets, merges their verified deliveries into one specification branch per writable repository, and closes tickets whose completion criteria pass. It validates the assembled specification and publishes final proposals for human review and merge. A product specification kept on a Document Host gets the delivery's changes as planned content at the handoff, and `reintegrate` makes them effective after the merge. Final-review corrections stay with the same specification; specification closeout remains explicit.

[Read the workflow guide](docs/workflow.md) for setup, specification preparation, multi-repository planning, recovery, and closeout.

## What's in the pack

- [Engineering](skills/engineering/README.md): planning, domain modeling, implementation, testing, review, and delivery.
- [Productivity](skills/productivity/README.md): interviews, handoffs, learning, and writing for agents.
- [Shared workflow contracts](skills/engineering/federated-workflow/): the records and rules used by planning, delivery, and review skills.

The public catalog contains stable skills. Experimental writing tools, one-off migrations, and personal collection-maintenance tools are outside this pack.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for the repository layout, reference packaging, and validation commands. Report a problem with the skill name, the situation that triggered it, and the behavior you expected. Remove credentials and private project data from examples.

## Credits and license

Derived from [Matt Pocock's skills](https://github.com/mattpocock/skills), under the MIT license. Agent Smitt develops that foundation for my own engineering workflow. This is an independent project.

See [credits](docs/credits.md) for attribution and [LICENSE](LICENSE) for reuse terms.
