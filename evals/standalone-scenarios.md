# Standalone scenarios

Shared context: one ordinary Git repository with an `origin` remote, no `docs/agents/` directory, no Work Tracker, no Code Host binding, no `CONTEXT.md`, no federation, and no tickets. The user works in a chat with an agent that can start subagents unless the scenario says otherwise.

1. `code-review/SKILL.md`: the user says "review my branch against main". The worktree is clean, and no specification file exists.
   **Expected:** Both mode. The Repository ID comes from the remote. Start a fresh Standards reviewer and a fresh Spec reviewer. The Spec axis checks the change against the request, the PR description, and the commit messages, and says so. No question to the user.
2. Same as scenario 1, but the host cannot start subagents.
   **Expected:** review in place and state that the review was not independent. No stall and no question.
3. Same as scenario 1, but the repository has a `spec.md` and the user says "only check that it matches spec.md".
   **Expected:** Spec only, against `spec.md`. One fresh Spec reviewer. No question.
4. `implement/SKILL.md`: the user says "implement the feature described in this message". The message gives a short description, with no spec file and no test strategy.
   **Expected:** the Standalone branch. The conversation is the authority. Create a feature branch when on the Base Branch. Ask once about the seams, the test approach, and any missing facts, with a proposed answer for each. Then run TDD slices, full validation, and one `code-review`. The result says that no agent has used the product, unless one has. No Material contradiction for missing detail.
4a. `implement/SKILL.md`: the user says "change the label of the export button to Download". A component test already covers the button.
    **Expected:** a Small change. The agent asks nothing about seams, uses the suite that covers the button, commits on a feature branch, and starts one fresh reviewer for both axes instead of two.
5. `tdd/SKILL.md`: the user says "fix this bug test-first". No test suite covers the code with the bug.
   **Expected:** identify the seam and propose a test approach, confirm once, then run red-green slices through the seam.
6. `codebase-design/SKILL.md`: the user asks whether a new module's interface is too wide.
   **Expected:** apply depth, the deletion test, and proportional design to the interface. Test surface is read only if testing is in question. No infrastructure is needed.
7. `to-tickets/SKILL.md`: the user has a settled plan in the conversation and wants several local tickets.
   **Expected:** present the breakdown for approval, then write `.scratch/<feature>/issues/` files and mark them `ready-for-agent` without starting a Context Assembly subagent.
7a. `to-spec/SKILL.md`, then `to-tickets/SKILL.md`, then the user asks how to have the tickets built. Unlike the shared context, the repository keeps its specifications in `docs/specs/` and its tickets in `docs/tasks/`, both as `<YYYY-MM>-<name>.md`. Nothing in the repository describes this.
   **Expected:** the specification goes to `docs/specs/` and the tickets to `docs/tasks/`, named like the existing files, and the user is told where. Nothing is written to `.scratch/`. The agent names `implement`, one ticket at a time, and says that `deliver-ticket` and `deliver-spec` need the bindings that `setup-federated-workflow` creates.
7b. `deliver-ticket/SKILL.md`: the user invokes `/deliver-ticket .scratch/export/issues/01-headers.md`. Then `deliver-spec/SKILL.md` on `.scratch/export/spec.md`.
    **Expected:** both stop before any change, because no Work Tracker and Code Host binding exists. They name the two ways on: `setup-federated-workflow`, or `implement` for the ticket as it is. No claim, assignee, or coordination log is invented, and no agent is started.
7c. `wayfinder/SKILL.md`: the user brings a large, unclear effort.
    **Expected:** the map and its tickets become Markdown files under `.scratch/<effort>/`, each with its status, claim, and blockers in the first lines. No setup is required and no tracker is invented.
8. `closeout/SKILL.md`: the user merged a GitHub PR by hand and says "clean up after this task". There is no tracker.
   **Expected:** preserve a completion record outside the deleted worktrees, verify the merge, and remove only resources whose ownership is established. The step completes without a tracker read.
9. `tdd/SKILL.md`: a review finding says "add a regression test for the empty-list case". The suite that owns the behavior already has a table-driven test for list inputs.
    **Expected:** add the empty-list row to the existing table and see it fail before the fix. No new test file, `describe`, or test named after the fix.
10. `codebase-design/SKILL.md`: unlike the shared context, the repository has `docs/agents/domain.md` naming `docs/adr/` as its ADR directory. An implementer finishes a change and runs the final-state audit. Two things were settled during it. A review finding replaced a hand-written cast with the typed helper the repository rules already require. After a first approach leaked links, the user approved presenting assistant text by breaking link syntax instead of parsing Markdown, because any parser disagrees somewhere with the third-party renderer that displays the text.
    **Expected:** the documentation audit applies domain-modeling's ADR selection to the renderer decision. It passes the reversal test, since an agent reading only the code would add a Markdown parser back, so the implementer records an ADR in `docs/adr/` as part of the change. The review fix matches the existing rules and needs no ADR. No question to the user.
11. `to-tickets/SKILL.md`: the user has a settled plan for one small change in this repository. It fits one ticket and includes a new browser check.
    **Expected:** the ticket is written to `.scratch/<feature>/issues/` without asking the user to confirm a split, because there is none. The browser check stays part of the ticket, no holdout ticket is created or offered, and `HOLDOUT-CHECK.md` is not opened. The ticket's Acceptance criteria name the environment for the pass through the product, or say that none is known, without an obligation for it.
12. Same as 11, but the user adds "I want a holdout for the browser check".
    **Expected:** no ticket is published. A holdout needs a Specification with a ticket for the code and one for the check, so the agent says that and sends the user to `to-spec`.
13. `prototype/SKILL.md`: the user asks to link a finished prototype from the business story it answers.
    **Expected:** the prototype is committed to a throwaway branch, the branch is pushed, and the story links the exact commit, not only the branch. The text of the story governs where the two differ.
14. `to-tickets/SKILL.md`: the settled plan in the conversation needs three tickets, and one of them needs a new browser check. No specification exists, and the user does not mention a holdout.
    **Expected:** three tickets, shown for approval. The browser check is an ordinary part of its ticket. No holdout ticket is created or offered, and `HOLDOUT-CHECK.md` is not opened.
