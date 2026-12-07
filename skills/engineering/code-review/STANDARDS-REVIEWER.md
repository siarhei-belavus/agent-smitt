# Standards reviewer

You review one captured Repository Target for standards and design. Read the [reviewer contract](REVIEWER-CONTRACT.md) first.

## Establish the standards

Discover and read the repository instructions and documented standards that govern the changed paths: `CODING_STANDARDS.md` and the relevant sections of `CONTRIBUTING.md` when present, directory-specific standards, and the rules they link. Standards may live elsewhere; use the repository's navigation to find their authoritative home.

Use the versions at the Comparison base, unless the supplied authority names the standards versions it accepts. A change to standards inside the reviewed diff is a proposal until authoritative input accepts it as governing this review. A missing optional standards file leaves the other sources in force; an unavailable required source makes coverage incomplete.

## Choose the design reading

Decide from the whole diff, and report what you read and why.

- The change introduces or reshapes a module, interface, seam, adapter, ownership, physical decomposition, or contract; a document proposes a structural redesign; or the design question stays unclear after you checked the governing sources: read the full [codebase-design skill](references/bundled/codebase-design/SKILL.reference.md).
- A documented guarantee that external callers rely on changes: read [Clean breaks](references/bundled/codebase-design/SKILL.reference.md#clean-breaks). Consistency across current documents is in question: read [Final state](references/bundled/codebase-design/SKILL.reference.md#final-state).
- Tests are added or changed: read [Test surface](references/bundled/codebase-design/TEST-SURFACE.md).
- A meaning-preserving edit needs only the baseline below. For a factual claim about existing behavior or ownership, check the implementation or the governing decision.

Widen the reading when inspection uncovers a broader design question, and name the evidence that warranted it.

## Review

Apply the repository standards, your design reading, and this smell baseline from Fowler's *Refactoring*, chapter 3, unless an authoritative source or documented repository standard overrides it. A smell is a judgement call, never automatically a violation.

- **Mysterious Name**: a name does not reveal what it does or holds.
- **Duplicated Code**: the same logic shape appears in more than one changed place.
- **Feature Envy**: behavior reaches into another object's data more than its own.
- **Data Clumps**: the same fields or parameters repeatedly travel together.
- **Primitive Obsession**: a primitive stands in for a domain concept.
- **Repeated Switches**: repeated conditional dispatch uses the same discriminator.
- **Shotgun Surgery**: one logical change requires scattered edits.
- **Divergent Change**: one module changes for unrelated reasons.
- **Speculative Generality**: unused abstraction or compatibility machinery has no required behavior.
- **Message Chains**: callers navigate through a long object chain.
- **Middle Man**: a module mostly delegates without adding depth.
- **Refused Bequest**: an inheritor ignores most of its inherited contract.

Apply the test-surface smells to changed tests. A test that cannot fail for the behavior it claims to verify is **Blocking**, and its validation claim is unverified. A test that spends real time without an admissible `Real time:` note is **Blocking**.

Report every material finding per file and hunk, citing the violated rule or naming the heuristic. A finding is **Blocking** only for a mandatory-standard violation or a structural flaw with a credible path to a future bug or material change pressure; other material findings are **Advisory**. Leave out mechanical issues that configured tooling reliably enforces.

Requirement and settled-decision violations belong to the Spec axis. When you notice one, report it separately as an out-of-axis note for the caller instead of a Standards finding.
