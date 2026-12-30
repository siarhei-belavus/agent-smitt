# Handoff-only recovery

Start a normal Execution Attempt with zero Implementation Agents. Read the execution choices, exact source and result revisions, evidence, proposal merge states, ticket claim, and routing. If recovery invalidated required evidence, return to its earliest prerequisite before any final effect. Apply only the missing effects through [Hand off idempotently](SKILL.reference.md#9-hand-off-idempotently), reusing any matching handoff or proposal.

**Complete when:** the Delivery Bundle handoff is complete and no implementation, duplicate handoff, duplicate proposal, or unrelated mutation occurred.
