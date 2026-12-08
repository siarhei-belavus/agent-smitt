# Instruction audit

Use [writing-for-agents](references/bundled/writing-for-agents/SKILL.reference.md) as the criteria for each document: pointers, information hierarchy, completion criteria, leading words, constraints and stops, final state, and pruning. This guide adds what only shows across documents, across invocation paths, and against current models.

## Read as each role

Follow each role from its entry skill through the files the text tells that role to read on its normal path, and record the files and bytes. Do this for every way the skill is invoked: inside the workflow, on its own in a repository without workflow configuration, unattended with no human to answer, and resumed after compaction or in a new chat. Record:

- contracts a role loads but never acts on;
- must-follow steps that fall outside what the runtime keeps of a skill after compaction, using the runtime's current documented limit;
- composed skills reached only through an invocation the runtime may skip, where a file link would deliver the same rules.

## Compare documents

- **Contradictions:** two documents that tell the same reader opposite things, including a caller's brief that conflicts with the callee's role file.
- **Duplicates:** one rule stated in several files, especially with drifting wording or definitions. Name the owner whose responsibility the rule is; the others link to it.
- **Undecidable conditions:** a condition a literal reader cannot evaluate from the facts it has, such as an unstated test for whether a human is available.
- **Drift:** stale names and pointers, and generated copies out of sync with their sources. Run the pack's own check for generated files.
- **Reopened decisions:** text that undoes what an accepted journal record or a stated user preference settled.
- **Unread records:** artifacts the instructions make agents write that later runs never consult, judged from the history evidence.

## Refresh provider guidance

For each provider whose models run the pack, read the current official prompting, skill or agent authoring, and model migration guidance. Start from the previous checkup's source list and record new or changed pages with their dates. Turn each applicable point into a finding tied to the passages it affects, and record points that do not apply with the reason. Where providers disagree, follow the priority the user set and record the trade-off.

Look especially for prescriptions written for weaker models: procedures for what current models do by default, emphasis and repeated warnings, and absolutes that have exceptions.

## Return findings

For each finding, give its location, type, the affected reader and path, the evidence (a quote, measurement, guidance passage, or incident reference), its consequence, and the smallest remedy with its owner. Include coverage for each skill and role path in scope. Report no finding where none is justified.
