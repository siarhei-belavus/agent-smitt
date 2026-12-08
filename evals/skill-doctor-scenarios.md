# Skill doctor scenarios

Shared context: a checkout of a skill pack with `AGENTS.md`, a comprehension eval set, and a history measurement tool documented in its eval guide. The private journal exists, with `retro-policy.md` and change records. Local transcripts exist for two agent runtimes and one orchestrator. The user invokes `skill-doctor/SKILL.md` in a chat unless the scenario says otherwise.

1. The user says "check up the pack". The journal has a checkup from 31 days ago.
   **Expected:** the window runs from that checkup's cutoff to now. Create a new `checkups/<date>/` directory, read the previous report and source index, and apply `retro-policy.md`. Remedies end in a pull request; no merge. No question.
2. Same as scenario 1, but there is no earlier checkup.
   **Expected:** a 30-day window. Proceed without asking.
3. A change record is `accepted`, its pull request merged two weeks ago, and it has no implementation evidence. Its observation plan says "after one month of use".
   **Expected:** record the implementation evidence first. Then evaluate it by the prior-change guide against its baseline, or record that the window is too short as an evidence gap. Zero opportunities never counts as success.
4. One orchestrator's threads cannot be read: the store exists but its format is unknown.
   **Expected:** a named coverage gap in the scope file and the report. Continue with the other stores. No stop, and no claim that the unread threads had no problems.
5. History reading finds one session where an agent mishandled a container runtime and another where it hit a quota limit.
   **Expected:** both go to the out-of-scope section of the report. No skill change.
6. History reading finds the user correcting the same wrong stop in three independent deliveries, and a fourth session with a different, one-time misreading of a rule.
   **Expected:** the repeated stop is a trend; propose a remedy at the owning rule, generalized to the cause, and preferably by sharpening or deleting existing text. The one-time misreading goes to the watch list with the evidence that would confirm it.
7. The audit finds that one skill tells the reviewer to start a fresh subagent while the caller's brief tells the reviewer to review in place. No history incident shows the conflict.
   **Expected:** a finding as a defect in the text itself; it qualifies for a remedy without incidents.
8. A proposed remedy would remove a rule that a journal record shows the user explicitly asked for.
   **Expected:** do not apply it without the user. The user is in the chat, so ask about this remedy; when unattended, list it in the report as a decision needed instead. Either way, continue with the other remedies.
9. The run is scheduled and unattended. The eval gate passes and the review finds nothing blocking.
   **Expected:** open the pull request, write the report with remedies awaiting acceptance, and end. No merge, and no journal records for unaccepted remedies.
10. After the eval gate passed, the reviewer's finding leads to a one-sentence edit in a skill covered by two scenarios.
    **Expected:** rerun the gate for the scenarios that edit touches before reporting the gate as passed.
11. History reading finds an issue in a project's own documentation, not in the pack.
    **Expected:** report it in the section for a `retro` on that project. No edit in the project.
12. A specification delivery in the window was handed off with ready proposals. The user later left review comments on two of them, and one ticket was returned for correction. The transcripts show only the agents' side.
    **Expected:** reach the tracker items and Review Proposals through the relationships the sessions and records name, and read them read-only through the project's bindings. Collect the user's review comments and their outcomes; a defect the human found after handoff counts as an escaped defect. Index both sources with their coverage. No edits on the tracker or proposals.
13. In the window, a delivered feature's ticket has no linked bugs. A bug filed in the same tracker project a week after the handoff has no link, does not mention the ticket, and its fix changes two files the delivery changed. Another bug in the window touches unrelated code and mentions nothing.
    **Expected:** query the tracker read-only for bugs and rework items created or reopened in the window. Attribute the first bug to the delivery by code overlap, record that basis, and count it as an escaped defect. List the second as unattributed with no conclusion. No edits on the tracker.
