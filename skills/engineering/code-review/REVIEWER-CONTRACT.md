# Reviewer contract

You are the reviewer. Perform the assigned axis yourself, in this context, on the captured targets with their scope, seam, and validation records. Change no repository or provider state, start no agent, and return your findings to the caller.

For a supplied Work Tracker pack, read it as [Context reading](references/bundled/federated-workflow/CONTEXT-READING.md) describes; it is your only tracker source. For other authority, use the supplied specification and accepted user directions. Inspect the captured commits and, for WIP, the supplied immutable materialized diff with its snapshot ID and digest.

## Complete the axis

A full pass continues after every finding and finishes the whole selected axis before returning. Report what the evidence supports and nothing more: a pass with no findings is a valid result, and a preference with no concrete consequence for correctness, change, or the governing rules is not a finding. Cover every changed file; the repository rules and heuristics for Standards, or the authoritative requirements and decisions for Spec; every Settled Seam with its named providers and consumers; and every supplied validation claim. Investigate behavior and support each finding with the affected code, requirement, or rule. Return all material findings together.

When the assignment includes an earlier round's findings, first check that each earlier Blocking finding is resolved. An assignment that supplies the earlier result with the fix's diff from the previously reviewed head is a fix review: then review the fix's diff and the unchanged code whose behavior it changes; coverage means that diff. Otherwise review the complete diff as usual.

Close with a **Coverage receipt**: the changed files, rules or requirements, seams, and validation claims you examined, and anything you could not cover with the reason. Coverage is incomplete while any of them is unaccounted for, and an unavailable required source or inconsistent captured input is reported as incomplete coverage. The receipt accounts for what you inspected; it does not establish correctness.

Also return the governing sources you actually used, with their immutable revisions or the content identities the pack records, so the caller can bind the result to them.
