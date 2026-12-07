# Runtime termination

An assignment already on the ticket, together with lifecycle records or a recorded execution reference, means an earlier activation claimed it. Before any mutation, establish whether that activation is still running. Judge it through [execution host liveness](references/bundled/federated-workflow/EXECUTION-HOST.md#liveness-and-termination): elapsed time and memory of an earlier session decide nothing, and a runtime reference supports liveness diagnosis only.

- **Still running.** Stop without changing anything and report the live execution and its reference. A second coordinator must not work the same ticket.
- **Started again by the human.** When the human invokes the coordinator for this ticket in a new conversation, that invocation confirms the earlier conversation has ended, unless a recorded execution reference shows a live execution. Treat it as proven termination and record the invocation as the termination source in the reconstructed checkpoint.
- **Indeterminate.** The claim is not yours to release. Ask the human in the session when one is reachable, as the [human boundary](HUMAN-BOUNDARY.md) describes, since their answer can prove termination. Otherwise take the durable human boundary: write a fresh checkpoint and request, set the routing to `ready-for-human`, and leave the assignment unchanged.
- **Proven terminated.** The termination source is valid when its provider record identifies the interrupted activation through its execution reference and scope, and the termination outcome is proven under the liveness contract.

For proven termination, read [lifecycle records](references/bundled/federated-workflow/LIFECYCLE-ARTIFACTS.md) and reconstruct the checkpoint from durable Work Tracker and Code Host state, keeping the recorded execution choices and any confirmed or pending merge operations. Check the recorded child executions too: the coordinator's termination proves a child stopped only when that child holds a `session` reference in the coordinator's hosting session. Settle every live or indeterminate child before releasing or reacquiring the claim. Neither a merged proposal nor the termination itself supplies a missing automatic merge permission, and local-only work stays excluded until a human establishes its provenance.

Then return the ticket to unassigned `ready-for-agent`, reacquire the Workflow Identity claim, and continue at the [Resume Gate](RECOVERY.md#resume-gate) with runtime termination as the sole source.

**Complete when:** a live execution was reported with nothing changed; provider or runtime evidence proves termination and binds to the reconstructed checkpoint; or one human boundary owns the unresolved liveness.
