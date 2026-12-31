# Return for correction

Return for correction is the human-authorized end of one review round. It changes Work Tracker routing only after the Review Feedback already exists as durable Code Host state.

Read [lifecycle artifact contracts](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md), then read the Ticket Origin Repository's instructions, Work Tracker binding, Routing Label binding, and affected repositories' Code Host bindings.

Affected Review Proposals are those requiring implementation changes to address the feedback in this return operation. Determine that set from the required changes, not merely from where comments are attached. Other proposals in the same Delivery Bundle, including confirmed merged proposals, remain preserved results; their merge state alone does not block returning the affected proposals for correction.

Resolve the delivery ticket through its matching Delivery Bundle handoff and affected Review Proposals. A supplied ticket reference narrows the lookup but does not replace the handoff relationship. Re-read the handoff, ticket, dependencies, routing, assignee, active lifecycle records, proposal heads, and complete affected feedback.

Resolve the Workflow Identity through the Work Tracker binding. Verify that the current provider identity has permission to replace the Routing Label before mutation.

Require all of the following before mutation:

- the current instruction explicitly completes the human review round and returns the delivery for correction;
- one matching completed Delivery Bundle handoff relates the ticket to every affected Review Proposal;
- every affected proposal remains open and unmerged at the exact head recorded by that handoff;
- at least one attributable feedback item is unresolved or explicitly actionable and has a permanent provider ID;
- the ticket is open, unassigned or assigned to the person who gives this instruction, and carries exactly `ready-for-human` among Routing Labels;
- its dependencies remain resolved and no unresolved lifecycle record or competing recovery source exists.

Any other assignee is a recovery condition, not permission to unassign that identity. Preserve the state and report the conflict. Do the same for a changed proposal head, contradictory handoff, ambiguous feedback attribution, active request, or changed dependency.

Feedback on a merged proposal can still be recorded, but this operation cannot return it for correction through the same proposal. Preserve the accepted result and report that it needs a follow-up proposal: `deliver-ticket` with the ticket's reference takes that up as a correction.

Through the Work Tracker binding, replace `ready-for-human` with exactly `ready-for-agent`, and remove that person's assignment. Change no other label or field. Re-read the ticket, dependencies, routing, and assignee after mutation. Re-read the affected feedback so the completed round is proven by current state rather than the mutation responses.

Do not write a Resumption Record. The resumed delivery workflow owns the Resume Gate and its lifecycle records. Do not claim the ticket, change a Review Proposal, resolve feedback, or invoke delivery work.

**Complete when:** the ticket is authoritatively verified as open, unassigned, dependency-ready, and exactly `ready-for-agent`, while every qualifying feedback item remains attributable and durable. A failed precondition stops before mutation. A failed post-mutation verification reports the uncertain state and performs no further mutation.
