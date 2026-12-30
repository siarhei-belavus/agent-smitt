---
name: grill-with-docs
description: A one-session interview that sharpens a plan or design through grilling and output-only domain modeling, returning complete Domain Model Deltas.
disable-model-invocation: true
---

Run a `grilling` session with the `domain-modeling` skill in output-only mode. Return the complete accepted decisions and only their applicable Domain Model Deltas with the sharpened plan or design.

When `docs/agents/team.md` exists, read [open decisions](references/bundled/federated-workflow/OPEN-DECISIONS.md) before the first round. It governs who settles each question, `pass`, active requests on the work, and an idea that no document covers yet. Return passed questions to the skill that started this one; when the user did, show and post them. Output-only limits domain documentation, not the answers, requests, and documents that contract has you write.
