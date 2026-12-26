# AMBIOS Interface Map

The map describes intended boundaries. It does not assert that the interfaces are implemented.

| Caller | Interface | Owner | Allowed responsibility | Forbidden shortcut |
|---|---|---|---|---|
| Human / desktop / CLI | Versioned daemon protocol over Unix socket | `core/daemon` | Submit and inspect governed operations | Direct privileged database or worker access |
| SDK clients | Python/TypeScript SDK contracts | `packages/sdk-*` | Typed client calls through daemon | Bypass governance checks |
| Daemon | Governance API | `core/governance` | Capability contracts, approvals, leases, revocation, emergency control | Arbitrary agent policy mutation |
| Daemon | Intelligence gateway | `core/intelligence` | Admission, provider/model selection, budgets, timeout, cancellation, accounting | Provider expanding authority |
| Daemon | Workforce registry/planner | `core/workforce` | Identity, roles, assignment and delegation relationships | Treating logical roles as authority |
| Daemon | Context broker | `core/context` | Assignment-scoped retrieval, provenance, budget, manifests | Arbitrary historical memory access |
| Daemon | Memory repository | `core/memory` | Scoped data, retention, deletion, provenance, FTS5 | Treating memory as policy or authority |
| Daemon | Scheduler | `core/scheduler` | Admission, resource reservations, queue expiry, cancellation | Letting background work starve emergency/interactive work |
| Daemon | Supervisor | `core/supervisor` | Start, monitor, cancel, terminate, reconcile and recover workers | Trusting a worker’s self-reported termination |
| Supervisor | Runtime adapters | `runtimes/` | Capability-scoped execution with limits and audit | Runtime presence granting authorization |
| Daemon | Verification pipeline | `core/verification` | Structural/citation/semantic review and deterministic acceptance | Agent changing its own evaluation criteria |
| Daemon | Lifecycle manager | `core/lifecycle` | Component state transitions and owned-resource operations | Recursive deletion of arbitrary user data |
| All governed actions | Audit repository | `core/audit` | Append-oriented lifecycle, authorization, execution and artifact records | Ordinary agents rewriting history |
| Providers | Provider adapter contract | `providers/` | Auth, translation, normalization, usage, timeout, errors, capabilities | Provider-specific logic in core |

## Initial protocol envelope

```json
{"version":1,"request_id":"req-001","operation":"assignment.submit","payload":{}}
```

Protocol schemas belong under `packages/protocol/{schemas,events,contracts,versions}`. Every assignment, attempt, event, capability request/lease, context packet, memory reference, artifact, review verdict, approval, provider, runtime, lifecycle action, and emergency request must be versioned. Contract changes require migration and tests; silent changes are prohibited.

## Authority invariant

For delegated capabilities: `C_child ⊆ C_parent ⊆ C_human`. Increasing model intelligence cannot automatically increase authority. The operating system remains the final enforcement layer for capabilities.
