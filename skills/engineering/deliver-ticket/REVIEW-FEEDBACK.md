# Actionable Review Feedback

Re-read the affected Review Proposals and enumerate attributable feedback by permanent provider ID. A change the user asks for in the conversation is feedback too: its ID is that of the progress note that records it, and the request itself completes the review round and returns the ticket. When feedback changes accepted behavior, [the source changes first](references/bundled/federated-workflow/ARTIFACT-MODEL.md#the-source-changes-first). Another fix of the same behavior is its next [correction round](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds).

Return the open ticket to unassigned `ready-for-agent` through human authority, then return to the [Resume Gate](RECOVERY.md) with Review Feedback qualified as the sole source.

Corrections reuse only still-open proposals. If feedback requires changing an already merged delivery, preserve its confirmed result and enter the human boundary for an explicit follow-up plan. That proposal stays merged; corrections go to the follow-up, not to the merged proposal.

Carry the feedback IDs and affected deliveries into the Resume Gate. Recovery owns Authority input, evidence classification, and the Resumption Record. Resume corrections at the earliest required step in [the delivery workflow](SKILL.md#5-execute-one-flat-attempt), reusing existing open proposals. That workflow owns implementation, item dispositions, validation, and fresh reviews.

**Complete when:** attributable actionable feedback and the human-completed review round qualify as the sole Resume Gate source, with affected deliveries and existing proposals identified and any changed behavior in the text of its source; otherwise the human boundary owns the unresolved condition.
