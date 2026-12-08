# History evidence

Metrics show where behavior changed; reading shows why. Spend reading on the sessions that explain the numbers and on the behavior metrics cannot see.

## Choose what to read

Read in this order, within the context budget of each assignment:

1. **The user's messages** in every main session of the window: corrections, repeated requests, status pings, and questions about why an agent stopped or kept going. Extract them by script, then open the surrounding actions for each one.
2. **Long-running and recent work** in full: delivery coordinators and the chats that continued the same work after a handoff, including new chats on the same ticket or specification. Recent work shows the current pack revision in use.
3. **Outliers** from the metrics: the most tokens, review rounds, compactions, or stops for a role.
4. **One session per role on the newest pack revision**, to confirm separately that the agent loaded the instructions and that it followed them.
5. **The work tracker and Review Proposals of the work you read.** Transcripts miss what happened outside the agent: human review comments after a handoff, tickets returned or reopened, proposals reverted or reworked, and the lifecycle records agents wrote. Reach them through the relationships the sessions and records name, as [work scope discovery](references/bundled/retro/WORK-SCOPE.md) describes, and read them through each project's bindings with read-only tools. Collect the user's review comments and their outcomes as [review feedback](references/bundled/retro/REVIEW-FEEDBACK.md) describes; a defect a human found after handoff is an escaped defect, the strongest evidence a checkup has.

Count applicable opportunities where nothing went wrong as well as failures.

## Record incidents

For each correction or consequential surprise, record the preceding assumption or action, what the user expected, the resulting decision, the pack revision available at the time, and whether the agent loaded the instruction that covers it. Check later messages for revisions or withdrawals.

Group evidence by cause rather than by chat. Retries, recovery, and review of the same event are one incident. Classify each incident by owner: the pack's instructions, a project's documentation or checks, a change in the user's preference, the environment or tools, or a model limitation.

Return evidence items in the shape of [evidence reader results](references/bundled/retro/ANALYSIS-WORKERS.md#evidence-readers), with source locators, so the coordinator can reconcile without rereading histories.

## Report coverage

For each store, including each tracker and code host reached, state the sessions or items indexed and read, the date its history begins, and content that is encrypted, truncated, or unreadable. A store or segment you did not read is a gap, never evidence that nothing happened.

Keep extracted evidence in the checkup directory. Shared artifacts carry aggregates and paraphrases only.
