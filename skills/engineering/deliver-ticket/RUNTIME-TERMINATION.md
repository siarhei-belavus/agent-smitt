# Runtime termination

An assignment already on the ticket, together with lifecycle records or a recorded execution reference, means an earlier activation claimed it. Before any mutation, establish whether that activation is still running. Judge it through [execution host liveness](references/bundled/federated-workflow/EXECUTION-HOST.md#liveness-and-termination): elapsed time and memory of an earlier session decide nothing, and a runtime reference supports liveness diagnosis only.

- **Still running.** Stop without changing anything and report the live execution and its reference. A second coordinator must not work the same ticket.
- **Indeterminate.** The claim is not yours to release. Take the [human boundary](HUMAN-BOUNDARY.md) and leave the ticket's assignment and routing unchanged.
- **Proven terminated.** The termination source is valid when its provider record identifies the interrupted activation through its execution reference and scope, and the termination outcome is proven under the liveness contract.

For proven termination, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md) and reconstruct the checkpoint from durable Work Tracker and Code Host state, keeping the recorded execution choices and any confirmed or pending merge operations. Check the recorded child executions too: the coordinator's termination proves a child stopped only when that child holds a `session` reference in the coordinator's hosting session. Settle every live or indeterminate child before releasing or reacquiring the claim. Neither a merged proposal nor the termination itself supplies a missing automatic merge permission, and local-only work stays excluded until a human establishes its provenance.

Then return the ticket to unassigned `ready-for-agent`, reacquire the Workflow Identity claim, and continue at the [Resume Gate](RECOVERY.md#resume-gate) with runtime termination as the sole source.

**Complete when:** a live execution was reported with nothing changed; provider or runtime evidence proves termination and binds to the reconstructed checkpoint; or one human boundary owns the unresolved liveness.
