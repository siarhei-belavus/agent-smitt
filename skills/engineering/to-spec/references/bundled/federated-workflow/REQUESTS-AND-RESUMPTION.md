# Requests to people and resumption

Records of a delivery that stops for a person or starts again. [Lifecycle records](LIFECYCLE-ARTIFACTS.md#writing-a-record) says how to write one.

## Human Action Request

A durable request for one accountable human action. Open with the action and how to respond. Record the request ID, status (`active`, `completed`, or `superseded`), reason, checkpoint, ticket, accountable owner, required action, response location, completion criteria, and next routing transition. Complete or supersede the current request before activating a successor; a successor explains what the previous response left unresolved and records both IDs.

A question asked in the session, [source drift](SOURCE-DRIFT.md), a loop that does not converge, and a question about the run itself, such as whether an earlier execution has ended or how to restore an environment, go to the user who leads the work. When `docs/agents/team.md` exists, any other decision belongs to the role that [the team file](OPEN-DECISIONS.md#the-team-file) gives it to, and the request mentions the people `Reach` leads to and carries that role's mark.

Planning may write a request before any delivery exists, for a question passed to the person who decides it or a scenario that someone has to confirm. It has no checkpoint, so that field is omitted, and one ticket may carry one active request per owner, each completed or superseded on its own. Such a planning request, recognized by the missing checkpoint and no earlier claim note on the ticket, and its response are not lifecycle records of a delivery.

An escalation also records its trigger, observed evidence, affected decisions and deliveries, authoritative pointers, and the reconciliation required.

A planned verification also records prerequisites, reproducible steps, pass and fail criteria, and expected evidence, and keeps the complete procedure in the opening, or links the scenario document that holds it. Derive it from the applicable [acceptance criteria](PLANNING-ARTIFACTS.md#acceptance-criteria) and settled Validation Obligations, keeping source references and criterion identifiers. Carry the declared manual procedure and expected results into the request, add verified build and environment details where the method needs them, and link supplied QA cases. A missing prerequisite stays a visible limitation; it is not invented setup or changed acceptance behavior.

## Human Response

One durable reply from the accountable human. On an unattended host it arrives on the request's Work Tracker surface. In an interactive session the human may answer in the conversation; record that answer as the response, with its source, before acting on it. Its prose has no schema. Record its permanent provider ID, or for an answer in the conversation the ID of the progress note that records it (for a planning request, of the reply written to it), and the request it answers, reconcile it against the requested action and completion criteria, and record whether it completes, supersedes, or leaves the request indeterminate, with the authority and evidence it accepts. Completing or superseding a request removes its role mark.

## Resumption Plan

A human-produced or explicitly delegated execution-ready plan for `replan`. Open with the accepted plan, how it changes the remaining work, and what existing work and evidence it keeps or replaces. Record its ID, authority, source response, accepted intent, affected and preserved deliveries, treatment of checkpoint worktrees, heads, proposals, and evidence, next executable work, settled boundaries, and completion criteria.

## Resumption Record

The durable result of a successful Resume Gate, published and read back before the Execution Attempt it names. Open with the source authorizing resumption, where work restarts, what is reused, and which checks run again and why.

Record its ID, ticket, next Execution Attempt ID, the single response, feedback, or runtime source, `continue` or `replan`, checkpoint, plan when applicable, affected and preserved deliveries, previous and launch delivery heads and Validation Source commits, reused proposals, invalidated and preserved evidence, required refresh, next step, and limitations. Carry over the restored execution choices, current review bases, and per-repository merge states, including any explicit reconciliation of changed options. Verify the launch heads against provider state. A merge result never stands in for the required source.
