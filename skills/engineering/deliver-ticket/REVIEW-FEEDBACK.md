# Actionable Review Feedback

For a ticket that a person returned to unassigned `ready-for-agent` after a review round. Re-read the affected Review Proposals and enumerate attributable feedback by permanent provider ID. When feedback changes accepted behavior, [the source changes first](references/bundled/federated-workflow/ARTIFACT-MODEL.md#the-source-changes-first). Another fix of the same behavior is its next [correction round](references/bundled/federated-workflow/EVIDENCE.md#correction-rounds).

Corrections reuse only still-open proposals, returned to draft until step 9 marks them ready. If feedback requires changing an already merged delivery, that proposal stays merged and the correction gets a follow-up proposal: enter the human boundary for its plan, unless the project approved such a follow-up in advance.

Return to the [Resume Gate](RECOVERY.md) with Review Feedback as the sole source, and carry the feedback IDs and affected deliveries into it. Recovery owns Authority input, evidence classification, and the Resumption Record. Resume corrections at the earliest required step in [the delivery workflow](SKILL.md#5-execute-one-flat-attempt), reusing existing open proposals. That workflow owns implementation, item dispositions, validation, and fresh reviews.

**Complete when:** attributable actionable feedback and the human-completed review round qualify as the sole Resume Gate source, with affected deliveries and existing proposals identified and any changed behavior in the text of its source; otherwise the human boundary owns the unresolved condition.
