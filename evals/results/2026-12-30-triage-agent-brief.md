# Triage: Agent Brief as the request's contract

Change: `ARTIFACT-MODEL.md` defines the Agent Brief as the contract of a triaged request, Context Assembly names it in the pack index, and `triage` runs `grilling` with `domain-modeling` directly. Delivery scenario 54 is new.

| Set | Claude Sonnet | Claude Opus |
| --- | --- | --- |
| Delivery (38) | 38 pass | 38 pass |
| Document Host (29) | 29 pass | 29 pass |

Both models reported that nothing supplied the author's role needed to recognize a maintainer's brief. The Context Assembly profile and the binding contract now ask for it. The sets were not rerun after that clarification.

## Combined with open decisions and holdout checks

The change was written before those two and then merged with them. Twelve scenarios ran on the merged text: open decisions 13, 15, 18, 21, 28, 29, and 30, delivery 54 and 55, grilling 11, a triage session with a passed question, and the end of a `grill-with-docs` session. Claude Opus 5.6 and Claude Sonnet 5.5 had no failures.

Both found one gap: when the person who decides the behavior changed it in a comment after the brief, a delivery could silently build the older version. Such a comment now makes the authority `Ambiguous`, which is delivery scenario 55. Both models confirmed the new wording.

Open: the text does not say whether `deliver-ticket` may publish the new brief after the answer or returns the ticket to `triage`, and the Context Assembly Agent is not told who holds a role.

## Depth of an interview

A session on an idea or a story now asks everything, technical design included, unless it writes the story: the user asked for one or writes stories by role. Before, a session that started from a story could be read as one that prepares it, and an engineer would have had to say that a specification follows. Eight scenarios ran on both models without failures, including a story requested only at the end and `to-spec` in the same chat, which asks none of the settled questions again. Open decision scenario 9 now names the user's role, and 9a is new.
