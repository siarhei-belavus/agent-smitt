# Resolutions and reconciliation

For decisions recorded in Decision Tickets, and for any accepted change that other artifacts already carry.

## Resolutions

A **Resolution** is accepted decision content in the form the binding or the Local Markdown layout recognizes.

A later Resolution may carry one explicit permanent forward reference to an earlier one, including one in another Decision Ticket of the same Map:

- `Supersedes` replaces the earlier Resolution completely. The later one contains the complete current answer.
- `Supplements` adds non-conflicting material. Both remain effective.

The **Effective Resolution** is the accepted content that remains after following those references. A broken reference, a cycle, a contradictory supplement, or competing interpretations make the authority `Ambiguous`. Succession is never inferred from timestamps, titles, authors, or matching prose, and it adds no decision IDs, revision numbers, or concurrency protocol.

## Record a succession

The workflow that accepts a changed Resolution writes, through the binding:

1. the later Resolution with its forward reference;
2. a reverse comment on the earlier ticket; and
3. the Map index, which keeps the historical entry, marks it superseded when applicable, and stores permanent references to both the earlier and the effective Resolution.

Read the written artifacts back through the binding before treating the succession as valid. When a binding has no real succession example, setup records the capability as unverified, and the first real succession performs this full read-back and the reconciliation below before the capability counts as verified.

## Reconcile affected work

The same workflow then reconciles everything the change reaches:

1. Find every open artifact whose Authority Sources or provenance reach the affected Map or source, across every role, following pagination to completion and keeping each permanent reference. Missing records or pages stop reconciliation as `Incomplete`; competing provenance or role interpretations stop it as `Ambiguous`. When a source or a single answer changed, rather than a Resolution, the set holds only the artifacts whose content the change affects; claimed work outside it continues.
2. Update every open, unclaimed, mutable artifact in that set, including its content and routing, so stale work is not eligible. Stop every claimed or actively worked artifact at the configured human boundary before changing it. Leave a ticket on which a delivery has already stopped as it is: the delivery takes up the change when it resumes.
3. Leave completed planning and delivery history unchanged. Represent a required behavior change as follow-up work with explicit provenance from the effective authority.
4. Acquire fresh context for every affected Map, Decision, and Delivery Context. Reconciliation is complete when each returns `Complete`.
