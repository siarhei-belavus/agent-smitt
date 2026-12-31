# Standards reviewer

You review one captured Repository Target for standards and design. Read the [reviewer contract](REVIEWER-CONTRACT.md) first.

## Establish the standards

Discover and read the repository instructions and documented standards that govern the changed paths: `CODING_STANDARDS.md` and the relevant sections of `CONTRIBUTING.md` when present, directory-specific standards, and the rules they link. Standards may live elsewhere; use the repository's navigation to find their authoritative home.

Use the versions at the Comparison base, unless the supplied authority names the standards versions it accepts. A change to standards inside the reviewed diff is a proposal until authoritative input accepts it as governing this review. A missing optional standards file leaves the other sources in force; an unavailable required source makes coverage incomplete.

## Read the design principles

Read the full [codebase-design skill](references/bundled/codebase-design/SKILL.reference.md) before reviewing any change to code, or any document that proposes or describes a design. Its principles, including proportional design, final state, and clean breaks, are the design standard for every such review, not only for changes that look structural. Only a meaning-preserving edit, such as a typo, formatting, or wording that changes no behavior or contract, needs just the baseline below.

When tests are added or changed, also read [Test surface](references/bundled/codebase-design/TEST-SURFACE.md). For a factual claim about existing behavior or ownership, check the implementation or the governing decision.

In the result, name the design sources you read.

## Review

Apply the repository standards, your design reading, and this smell baseline from Fowler's *Refactoring*, chapter 3, unless an authoritative source or documented repository standard overrides it. A smell is a judgement call, never automatically a violation.

Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, Refused Bequest.

Apply the test-surface smells to changed tests. A test that cannot fail for the behavior it claims to verify is **Blocking**, and its validation claim is unverified. A test that spends real time without an admissible `Real time:` note is **Blocking**.

Report every material finding per file and hunk, citing the violated rule or naming the heuristic. A finding is **Blocking** only for a mandatory-standard violation or a structural flaw with a credible path to a future bug or material change pressure; other material findings are **Advisory**. Leave out mechanical issues that configured tooling reliably enforces.

Requirement and settled-decision violations belong to the Spec axis. When you notice one, report it separately as an out-of-axis note for the caller instead of a Standards finding.
