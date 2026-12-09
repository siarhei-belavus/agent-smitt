# History evidence

Metrics show where behavior changed; reading shows why. Spend reading on the sessions that explain the numbers and on the behavior metrics cannot see.

## Choose what to read

Read in this order, within the context budget of each assignment:

1. **The user's messages** in every main session of the window: corrections, repeated requests, status pings, and questions about why an agent stopped or kept going. Extract them by script, then open the surrounding actions for each one.
2. **Long-running work and work on the newest pack revision**, in full or in the segments the metrics point to: delivery coordinators and the chats that continued the same work after a handoff, including new chats on the same ticket or specification.
3. **Outliers** from the metrics: the most tokens, review rounds, compactions, or stops for a role.
4. **One session per role on the newest pack revision**, to confirm separately that the agent loaded the instructions and that it followed them.
5. **The work tracker and Review Proposals of the work you read.** Transcripts miss what happened outside the agent: human review comments after a handoff, tickets returned or reopened, proposals reverted or reworked, and the lifecycle records agents wrote, starting with their Workflow friction entries, where agents report what the instructions or environment cost them. Reach them through the relationships the sessions and records name, as [work scope discovery](references/bundled/retro/WORK-SCOPE.md) describes, and read them through each project's bindings with read-only tools. Collect the user's review comments and their outcomes as [review feedback](references/bundled/retro/REVIEW-FEEDBACK.md) describes, using the accounts the previous checkup recorded or the bindings establish. When neither identifies them, attribute what you can, mark the rest uncertain, and collect the question; a defect a human found after handoff is an escaped defect, the strongest evidence a checkup has.

## Find escaped defects

Escaped defects are often filed later as separate bugs or rework items with no link to the delivery, so relationships alone miss them. Attributing an item to a delivery is a separate question from work-scope membership, so a mention counts here. In each project that applies the pack, query its tracker through the binding, read-only, for bugs and rework items created or reopened from the window's start to the checkup. Attribute each to a delivery handed off before the item was filed, by the strongest evidence available: a recorded relationship, then an explicit mention of the delivery's ticket or proposal, then a fix that changes code the delivery changed. Find a fix through the commits or proposals that reference the item. Overlap in the same changed lines is stronger than overlap in the same files, and overlap only in widely shared files is uncertain. Record the basis and strength of each attribution. Count attributed items as that delivery's escaped defects, keeping uncertain ones separate, and list the rest as unattributed without drawing conclusions from them. A project without a tracker binding is a coverage gap; do not infer a tracker from its remote.

Count applicable opportunities where nothing went wrong as well as failures.

## Record incidents

For each correction or consequential surprise, record the pack revision available at the time and whether the agent loaded the instruction that covers it, together with the fields of [evidence reader results](references/bundled/retro/ANALYSIS-WORKERS.md#evidence-readers). Group evidence by cause rather than by chat, as [independent incidents](references/bundled/retro/WORK-SCOPE.md#define-independent-incidents) defines. Classify each incident by owner: the pack's instructions, a project's documentation or checks, a change in the user's preference, the environment or tools, or a model limitation. Return items with source locators, so the coordinator can reconcile without rereading histories.

## Report coverage

For each store, including each tracker and code host reached, state the sessions or items indexed and read, the date its history begins, and content that is encrypted, truncated, or unreadable. A store or segment you did not read is a gap, never evidence that nothing happened.

Keep extracted evidence in the checkup directory.
