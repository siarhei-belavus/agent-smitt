# Source drift

**Source drift** is a change in a living source, a ticket or document that people keep editing, that the artifact naming it as an Authority Source neither carries nor records as settled. Look at the changes made after that artifact was created, in the list that the binding or Git history gives, or compare the two. A document that Context Scope names follows the baseline rule for [Document Host sources](DOCUMENT-HOST-SOURCES.md) instead.

The workflow that finds drift settles it. Under `deliver-spec`, a ticket coordinator reports it to that coordinator instead.

- **Nothing or only the wording changed.** Say nothing.
- **It is unclear whether behavior changed.** Ask the user.
- **Behavior changed, and this artifact's code for it is not written yet.** [Reconcile](RESOLUTIONS.md#reconcile-affected-work) the Specification and its tickets, and tell the user in one line. The behavior's owner has already decided, so ask for confirmation only when the change adds a writable repository or a ticket. A ticket claimed by this run, or by a coordinator it started, counts as unclaimed here and keeps its routing.
- **Behavior changed, and this artifact's code for it is written,** in any of its tickets and for whichever version of the behavior. Ask the user one question before any rework: include the change here, or in a separate ticket, which the user prepares with `to-tickets` and the handoff names until then. The answer to a question that this delivery asked belongs here and needs no such question. Reconcile accordingly.

Record the user's answer in the artifact that names the source, so that the next check finds it settled.
