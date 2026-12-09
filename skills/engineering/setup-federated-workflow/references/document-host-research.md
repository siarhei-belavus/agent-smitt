# Document Host research

Each Document Host binding belongs to the Ticket Origin Repository and is keyed by its Document Host ID, as the [Document Host binding contract](bundled/federated-workflow/PROVIDER-BINDINGS.md#document-host) states. Choose the Document Host ID as a stable short name of the host, such as `confluence`; Context Pointers carry it. A host that holds only supporting material still needs a binding when tickets name its documents in Context Scope. Answer the binding's fixed questions:

1. where the host is and how it is accessed;
2. what the permanent reference and version are;
3. how the document for a topic is located, including what must not be taken as current, such as archives and drafts;
4. what a read returns, what acquisition attaches to a document, and what it cannot return;
5. whether and how the Workflow Identity writes, including who publishes when a person owns the document, and the planned marker if the project uses one;
6. which project templates and conventions apply, linked and not copied.

Research until each answer is correct for the project, using what the question needs: instructions, documentation, templates, and existing automation such as project assistants; representative documents compared in stored and rendered form to find transcluded, image-only, or attached content; measurement of the configured trees; and a trace of recently completed deliveries, showing which documents changed, who changed them, when relative to merge, and which links connect ticket and document. The trace shows how the team works, as opposed to how it describes its work.

Propose each answer with its evidence for human confirmation. Material ambiguity the evidence cannot resolve goes to the human.

Prefer an existing tool for each port operation. Only when no existing tool implements a required operation with the needed fidelity may setup draft a helper as part of the proposed change. Limit the helper to the port's operations, validate the draft non-destructively against a representative source from a private temporary location outside every checkout, and record unverified capabilities as gaps. The helper enters the repository only when setup applies the confirmed change.

**Complete when:** every question has an evidenced answer ready for confirmation, every drafted helper stays within the port's operations, and every unverified capability or unhandled kind of content is a recorded gap.
