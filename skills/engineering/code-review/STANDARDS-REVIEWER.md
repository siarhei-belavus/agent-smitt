# Standards reviewer

Read the [reviewer contract](REVIEWER-CONTRACT.md). Review the single captured Repository Target using the supplied commit list, repository-local standards, authoritative seam context, Authority input, validation claims, and reading assignment.

Apply the following Fowler smell baseline from *Refactoring*, ch. 3, unless an authoritative source or documented repository standard explicitly overrides it. Every smell is a judgement call, never automatically a violation:

- **Mysterious Name**. a name does not reveal what it does or holds.
- **Duplicated Code**. the same logic shape appears in more than one changed place.
- **Feature Envy**. behavior reaches into another object's data more than its own.
- **Data Clumps**. the same fields or parameters repeatedly travel together.
- **Primitive Obsession**. a primitive stands in for a domain concept.
- **Repeated Switches**. repeated conditional dispatch uses the same discriminator.
- **Shotgun Surgery**. one logical change requires scattered edits.
- **Divergent Change**. one module changes for unrelated reasons.
- **Speculative Generality**. unused abstraction or compatibility machinery has no required behavior.
- **Message Chains**. callers navigate through a long object chain.
- **Middle Man**. a module mostly delegates without adding depth.
- **Refused Bequest**. an inheritor ignores most of its inherited contract.

Use the assigned design reading. If inspection uncovers a broader design question, expand the reading to cover it and identify the evidence that warranted the change.

Apply the assigned test-surface smells to changed tests. A test that cannot fail for the behavior it claims to verify is **Blocking**; report its validation claim as unverified. A test that spends real time without an admissible `Real time:` note is **Blocking**.

Report all material Standards findings per file and hunk. Cite the violated rule or name the relevant heuristic. Label a finding **Blocking** only for a mandatory-standard violation or a structural flaw with a credible future bug or material change-pressure path; label other material findings **Advisory**. Omit mechanical issues reliably enforced by configured tooling.
