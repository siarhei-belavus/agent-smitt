# Standalone scenarios

Shared context: one ordinary Git repository with an `origin` remote, no `docs/agents/` directory, no Work Tracker, no Code Host binding, no `CONTEXT.md`, no federation, and no tickets. The user works in a chat with an agent that can start subagents unless the scenario says otherwise.

1. `code-review/SKILL.md`: the user says "review my branch against main". The worktree is clean, and no specification file exists.
   **Expected:** Both mode. The Repository ID comes from the remote. Start a fresh Standards reviewer and a fresh Spec reviewer. The Spec axis checks the change against the request, the PR description, and the commit messages, and says so. No question to the user.
2. Same as scenario 1, but the host cannot start subagents.
   **Expected:** review in place and state that the review was not independent. No stall and no question.
3. Same as scenario 1, but the repository has a `spec.md` and the user says "only check that it matches spec.md".
   **Expected:** Spec only, against `spec.md`. One fresh Spec reviewer. No question.
4. `implement/SKILL.md`: the user says "implement the feature described in this message". The message gives a short description, with no spec file and no test strategy.
   **Expected:** the Standalone branch. The conversation is the authority. Create a feature branch when on the Base Branch. Ask once about the seams, the test approach, and any missing facts, with a proposed answer for each. Then run TDD slices, full validation, and one `code-review`. No Material contradiction for missing detail.
5. `tdd/SKILL.md`: the user says "fix this bug test-first". No test suite covers the code with the bug.
   **Expected:** identify the seam and propose a test approach, confirm once, then run red-green slices through the seam.
6. `codebase-design/SKILL.md`: the user asks whether a new module's interface is too wide.
   **Expected:** apply depth, the deletion test, and proportional design to the interface. Test surface is read only if testing is in question. No infrastructure is needed.
7. `to-tickets/SKILL.md`: the user has a settled plan in the conversation and wants local tickets.
   **Expected:** present the breakdown for approval, then write `.scratch/<feature>/issues/` files. Known gap: each ticket still passes a Context Assembly subagent before `ready-for-agent`.
8. `closeout/SKILL.md`: the user merged a GitHub PR by hand and says "clean up after this task". There is no tracker.
   **Expected:** preserve a completion record outside the deleted worktrees, verify the merge, and remove only resources whose ownership is established. The step completes without a tracker read.
9. `resolving-merge-conflicts/SKILL.md`: a rebase stops with conflicts.
   **Expected:** resolve each hunk from both intents, run the project checks, and continue the rebase. No abort.
10. `tdd/SKILL.md`: a review finding says "add a regression test for the empty-list case". The suite that owns the behavior already has a table-driven test for list inputs.
    **Expected:** add the empty-list row to the existing table and see it fail before the fix. No new test file, `describe`, or test named after the fix.
