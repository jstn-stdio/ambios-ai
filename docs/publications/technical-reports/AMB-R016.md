---
source_id: "AMB-R016"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-058-bbb2113b-c661-46d4-927e-ce1b583c9b3b.md"
release_id: "R016"
---

# AMBIOS AI — AMB-R016
## Governance Kernel, Capability Contracts & Restricted Execution

| Metadata | Status |
|---|---|
| Research ID | `AMB-R016` |
| Previous phase | Durable Task Kernel |
| Current phase | Governance and execution security |
| Experiment | FE-005 |
| Project version | Foundation v0.3 |
| Governance tests | **13/13 passed** |
| Previous kernel regression tests | **10/10 passed** |
| Total tests passed | **23/23** |
| OS-level isolation | Blocked — Bubblewrap unavailable |
| Evidence level | E3 — Executed policy prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="1"}**

The package preserves the previous foundation and durable task kernel while introducing the first executable governance prototype.

| Deliverable | File |
|---|---|
| Governance Kernel | :chatgpt-content-reference{index="2"} |
| Capability Contract Schema | :chatgpt-content-reference{index="3"} |
| Governance Test Suite | :chatgpt-content-reference{index="4"} |
| Isolation Availability Probe | :chatgpt-content-reference{index="5"} |
| Governance Test Results | :chatgpt-content-reference{index="6"} |
| Isolation Probe Results | :chatgpt-content-reference{index="7"} |
| Kernel Regression Results | :chatgpt-content-reference{index="8"} |
| Experiment Documentation | :chatgpt-content-reference{index="9"} |

---

## 02. Architectural Significance

This phase brings the original AMBIOS WebMCP permission-boundary concept into the expanded personal AI workforce architecture.

Originally, AMBIOS was intended to function as a workstation switchboard and circuit breaker for WebMCP connections.

That concept now evolves into a universal governance layer capable of eventually controlling browser operations, terminal execution, filesystem access, external agent runtimes, model providers, credentials and remote workers.

The fundamental principle remains:

> **Intelligence proposes. Governance authorizes. Execution performs. Verification confirms.**

The language model should never be the final authority determining whether its own proposed operation is permitted.

---

## 03. Evolution of the Original AMBIOS Architecture

| Original AMBIOS | Expanded AMBIOS |
|---|---|
| WebMCP switchboard | Universal Capability Gateway |
| Browser execution channel | Replaceable execution providers |
| `ambios.contract.json` | Assignment-scoped capability contracts |
| Floating confirmation popup | Human Authorization Manager |
| Connection termination | Scoped revocation and emergency control |
| Browser origin restrictions | Principal, resource and operation restrictions |
| WebAuthn confirmation | Risk-based human authentication |
| Browser session lifecycle | Durable assignment lifecycle |
| Individual agent connection | Governed autonomous workforce |

The original architecture is not being discarded. Its security philosophy becomes a foundational subsystem of the larger product.

---

## 04. Target Governance Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    AGENT[AI Workforce]
    CONTRACT[Capability Contract]
    GATEWAY[Capability Gateway]
    POLICY[Deterministic Policy Evaluator]
    APPROVAL[Approval Manager]
    LEASE[Capability Lease Registry]
    EXEC[Execution Supervisor]
    AUDIT[Security Audit]

    HUMAN --> CONTRACT
    HUMAN --> APPROVAL

    AGENT --> GATEWAY
    GATEWAY --> POLICY
    CONTRACT --> POLICY
    LEASE --> POLICY

    POLICY -->|Denied| AUDIT
    POLICY -->|Approval Required| APPROVAL
    APPROVAL -->|Authorized Request| POLICY
    POLICY -->|Permitted| EXEC

    EXEC --> TERMINAL[Restricted Terminal]
    EXEC --> BROWSER[Browser Runtime]
    EXEC --> MCP[MCP and WebMCP]
    EXEC --> EXTERNAL[External Agent Runtime]

    EXEC --> AUDIT
```

The diagram represents the target architecture. The current prototype implements the policy and synthetic resource-access portions, not the complete execution infrastructure.

---

## 05. Implementation Progress

| Capability | Status |
|---|---|
| Deterministic policy evaluation | Implemented |
| Default denial | Implemented |
| Explicit resource allowlist | Implemented |
| Explicit resource prohibition | Implemented |
| Principal binding | Implemented — logical identity |
| Assignment binding | Implemented |
| Capability lease issuance | Implemented |
| Lease expiration | Implemented |
| Delegation attenuation | Implemented |
| Parent lease revocation | Implemented |
| Action-bound approval | Implemented |
| Single-use approval | Implemented |
| Emergency authorization latch | Implemented |
| Authorization audit | Implemented — in memory |
| Resource registry | Implemented — synthetic resources |
| Capability contract schema | Drafted |
| Authenticated principals | Pending |
| Durable approval records | Pending |
| Real filesystem enforcement | Pending |
| Bubblewrap execution adapter | Pending |
| Process supervision | Pending |
| Cedar comparison | Pending |

---

## 06. Capability Contract Model

The initial contract deliberately uses a narrow authorization model.

```json
{
  "allow": [
    "repository.source",
    "repository.metadata",
    "repository.security-report"
  ],
  "deny": [
    "host.credentials",
    "host.personal-files"
  ],
  "approval": [
    "repository.security-report"
  ]
}
```

These identifiers represent resources registered by a trusted controller. They are not arbitrary filesystem paths.

| Field | Responsibility |
|---|---|
| `allow` | Explicitly permitted resources |
| `deny` | Explicitly prohibited resources |
| `approval` | Resources requiring additional authorization |

### Authorization precedence

```mermaid
flowchart TD
    REQUEST[Resource Request]
    ACTIVE{Active Lease and Task?}
    IDENTITY{Matching Principal?}
    DENY{Explicitly Denied?}
    ALLOW{Explicitly Allowed?}
    APPROVAL{Approval Required?}
    VALID{Valid Single-use Approval?}
    PERMIT[Permit Read]
    REJECT[Deny Request]

    REQUEST --> ACTIVE
    ACTIVE -->|No| REJECT
    ACTIVE -->|Yes| IDENTITY
    IDENTITY -->|No| REJECT
    IDENTITY -->|Yes| DENY
    DENY -->|Yes| REJECT
    DENY -->|No| ALLOW
    ALLOW -->|No| REJECT
    ALLOW -->|Yes| APPROVAL
    APPROVAL -->|No| PERMIT
    APPROVAL -->|Yes| VALID
    VALID -->|Yes| PERMIT
    VALID -->|No| REJECT
```

An approval cannot override an explicit prohibition.

The current implementation supports only synthetic read operations. Write, execute, network and credential-use capabilities will require additional contracts and enforcement mechanisms.

---

## 07. Capability Leases

A capability contract defines the permitted scope. A capability lease establishes temporary authority to operate within that scope.

| Lease property | Purpose |
|---|---|
| Token | Opaque lease identifier |
| Principal | Assigned execution identity |
| Task | Associated human assignment |
| Contract | Permitted and prohibited resources |
| Expiration | Maximum validity period |
| Parent | Optional delegation relationship |

The implementation uses a monotonic clock for in-process lease expiration, avoiding dependence on ordinary wall-clock adjustments during the process lifetime.

Leases are currently ephemeral and become invalid when the governance process restarts.

---

## 08. Workforce Delegation Security

An autonomous workforce introduces a problem that ordinary single-agent applications may not encounter: agents delegating authority to other agents.

AMBIOS must ensure that delegation never expands the original authority.

```mermaid
flowchart TD
    HUMAN[Human Director]
    COS[Chief of Staff]
    RESEARCHER[Researcher]
    REVIEWER[Reviewer]

    HUMAN -->|Authorized scope| COS
    COS -->|Equal or narrower scope| RESEARCHER
    RESEARCHER -->|Equal or narrower scope| REVIEWER
```

### Example

| Capability | Chief of Staff | Researcher | Reviewer |
|---|---|---|---|
| Read repository | Allowed | Allowed | Allowed |
| Read security findings | Approval | Approval | Approval |
| Modify source code | Denied | Denied | Denied |
| Access personal files | Denied | Denied | Denied |
| Expand permissions | Denied | Denied | Denied |

The implemented evaluator rejects delegation attempts that broaden the parent's allowlist or remove its prohibitions or approval requirements.

Revoking a parent lease also invalidates its descendants when they attempt subsequent governed operations.

---

## 09. Human Authorization Manager

The prototype implements approvals bound to specific requests.

```mermaid
sequenceDiagram
    participant A as Agent
    participant G as Governance
    participant H as Human Controller

    A->>G: Request restricted resource
    G-->>A: Approval required
    H->>G: Authorize exact request
    G-->>H: Single-use approval token
    A->>G: Retry with approval
    G->>G: Validate binding and expiration
    G->>G: Consume approval
    G-->>A: Authorized resource
```

Each approval is bound to the lease, principal, assignment, operation and resource identifier through a SHA-256 digest.

| Approval property | Status |
|---|---|
| Exact request binding | Implemented |
| Expiration | Implemented |
| Single-use consumption | Implemented |
| Replay rejection | Tested |
| Different-resource rejection | Tested |
| Human identity authentication | Pending |
| WebAuthn integration | Pending |
| Floating approval HUD | Pending |
| Persistent approval history | Pending |

The approval issuer is currently a trusted programmatic controller, not an authenticated human-facing service.

---

## 10. Emergency Control

The original AMBIOS circuit-breaker concept is retained.

The current prototype provides an emergency authorization latch.

```mermaid
flowchart LR
    STOP[Emergency Stop]
    LATCH[Disable Authorization]
    LEASES[Invalidate Lease Usage]
    APPROVALS[Clear Pending Approvals]
    BLOCK[Reject Future Operations]

    STOP --> LATCH
    LATCH --> LEASES
    LATCH --> APPROVALS
    LEASES --> BLOCK
    APPROVALS --> BLOCK
```

| Emergency operation | Status |
|---|---|
| Block subsequent governed reads | Implemented |
| Prevent new lease issuance | Implemented |
| Clear outstanding approvals | Implemented |
| Terminate running processes | Pending |
| Revoke network connectivity | Pending |
| Revoke brokered credentials | Pending |
| Confirm process-tree termination | Pending |
| Reconcile external effects | Pending |

This is an authorization-level circuit breaker, not yet a complete workstation emergency-stop mechanism.

---

## 11. Execution Isolation Strategy

The intended AMBIOS execution hierarchy remains based on using the least powerful sufficient execution mechanism.

| Level | Execution mechanism | Intended use |
|---|---|---|
| L0 | Deterministic internal function | Structured calculations and transformations |
| L1 | Governed resource broker | Authorized data retrieval |
| L2 | API, MCP or WebMCP | Structured external operations |
| L3 | Restricted terminal | Repository inspection and engineering |
| L4 | Isolated browser | Browser-based assignments |
| L5 | Independent graphical environment | Computer-use agents |
| L6 | Virtual machine | Higher-isolation workloads |
| L7 | Shared physical desktop | Exceptional human-authorized interaction |

The current experiment implements a synthetic version of L1.

Higher execution levels remain unqualified.

---

## 12. Bubblewrap Qualification

### Candidate: AMB-C045

Repository: [Bubblewrap](https://github.com/containers/bubblewrap?utm_source=chatgpt.com)

Bubblewrap remains the leading candidate for initial Linux process isolation.

| Isolation requirement | Qualification status |
|---|---|
| User namespace | Pending |
| Mount namespace | Pending |
| PID namespace | Pending |
| Network namespace | Pending |
| Read-only repository mounts | Pending |
| Scoped writable output | Pending |
| Synthetic home directory | Pending |
| Host credential exclusion | Pending |
| Host socket exclusion | Pending |
| Seccomp restrictions | Pending |
| Resource limits | Pending |
| Process-tree termination | Pending |

### Actual environment probe

```text
BLOCKED: Bubblewrap not installed; no sandbox executed.
```

The experiment does not substitute unrestricted subprocess execution when Bubblewrap is unavailable.

**No OS-level isolation test has passed yet.**

This distinction matters because application-level authorization alone cannot prevent an untrusted process from directly accessing operating-system resources.

---

## 13. Security Audit Foundation

The prototype records permitted and denied resource-access decisions.

| Audit field | Purpose |
|---|---|
| Task identifier | Assignment correlation |
| Principal | Requesting execution identity |
| Resource | Requested resource |
| Decision | Allowed or denied |

The audit currently resides in memory. It does not yet provide persistent, tamper-evident or comprehensive security-event recording.

The production implementation should eventually connect governance decisions to the Durable Task Kernel's transactional event infrastructure.

---

## 14. Actual Governance Test Results

All thirteen governance tests were executed.

| Test | Verification | Result |
|---|---|---|
| `test_allowed` | Authorized resource access | PASS |
| `test_private` | Unauthorized resource rejection | PASS |
| `test_identity` | Incorrect principal rejection | PASS |
| `test_task` | Incorrect assignment rejection | PASS |
| `test_approval` | Approval requirement and replay rejection | PASS |
| `test_binding` | Approval resource binding | PASS |
| `test_expiry` | Expired lease rejection | PASS |
| `test_deny` | Explicit denial precedence | PASS |
| `test_delegation` | Permission expansion rejection | PASS |
| `test_parent_revocation` | Descendant lease invalidation | PASS |
| `test_cancel` | Inactive assignment rejection | PASS |
| `test_stop` | Emergency authorization latch | PASS |
| `test_audit` | Allowed and denied decision recording | PASS |

```text
Ran 13 tests in 0.013s

OK
```

:chatgpt-content-reference{index="10"}

These tests validate defined policy behaviors using synthetic resources. They do not establish resistance to arbitrary malicious code.

---

## 15. Previous Kernel Regression Testing

The previous FE-004 v2 test suite was also executed again.

```text
Ran 10 tests in 4.487s

OK
```

| Test suite | Passed | Failed |
|---|---:|---:|
| Durable Task Kernel v2 | 10 | 0 |
| Governance Kernel | 13 | 0 |
| **Total** | **23** | **0** |

The two components have passed their respective tests independently. End-to-end integration between them remains pending.

---

## 16. Updated Repository Structure

```text
ambios-r016/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── docs/
│   ├── architecture/
│   ├── product/
│   ├── research/
│   └── validation/
│
└── experiments/
    ├── EXPERIMENT-INDEX.md
    ├── FE-001/
    ├── FE-004/
    │   └── v2/
    │       ├── kernel.py
    │       ├── ambiosd.py
    │       ├── ambiosctl.py
    │       ├── test_kernel.py
    │       └── regression-r016.txt
    │
    └── FE-005/
        ├── README.md
        ├── governance.py
        ├── capability-contract.schema.json
        ├── test_governance.py
        ├── probe.py
        ├── results.txt
        └── isolation-results.txt
```

---

## 17. Running the Experiment

Extract the updated package.

```bash
cd ambios-r016/experiments/FE-005
```

Execute the governance test suite:

```bash
python3 -m unittest -v
```

Check Bubblewrap availability:

```bash
python3 probe.py
```

Run the previous kernel regression suite:

```bash
cd ../FE-004/v2

python3 -m unittest -v
```

No external Python packages or API keys are required. Python 3.10 or newer is required for the governance prototype.

---

## 18. Architecture Invariant Qualification

| Invariant | Evidence |
|---|---|
| AMBIOS owns canonical task state | Demonstrated previously |
| Durable task acceptance | Demonstrated previously |
| Model-independent operation | Demonstrated |
| Deterministic authorization | Demonstrated for synthetic reads |
| Explicit denial precedence | Demonstrated |
| Delegation cannot expand authority | Demonstrated |
| Approval cannot be reused | Demonstrated |
| Revoked leases cannot authorize subsequent reads | Demonstrated |
| Independent OS enforcement | Pending |
| Authenticated worker identities | Pending |
| Durable governance records | Pending |
| Physical desktop protection | Pending |
| Confirmed process termination | Pending |
| Credential containment | Pending |
| Prompt-injection containment | Pending |

---

## 19. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | ⚪ Pending |
| FE-003 | Native agent harness | ⚪ Pending |
| FE-004 | Durable task kernel | 🟢 Prototype tested |
| FE-005 | Governance and isolation | 🟡 Policy tested; isolation blocked |
| FE-006 | Voice pipeline | ⚪ Pending |
| FE-007 | Independent lifecycles | ⚪ Pending |
| FE-008 | Workforce effectiveness | ⚪ Pending |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial evidence |
| FE-015 | Emergency stop | 🟡 Authorization-level prototype |
| FE-016 | Context isolation | ⚪ Pending |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 20. Decisions, Limitations and Blockers

The following provisional decisions were introduced during this implementation.

| Decision | Reason |
|---|---|
| Python typed authorization evaluator | Establish deterministic baseline before Cedar |
| Exact resource identifiers | Avoid premature filesystem-path authorization |
| Synthetic immutable resources | Test policy without exposing host data |
| In-memory capability leases | Reduce initial experimental complexity |
| Monotonic expiration | Avoid ordinary wall-clock adjustments |
| Single-use approval tokens | Prevent approval replay |
| In-process locking | Serialize prototype authorization operations |
| Fail-closed isolation qualification | Avoid unrestricted execution fallback |

### Outstanding blockers

The build environment does not have Bubblewrap installed. Your actual Ubuntu workstation has not yet been qualified. Principal identities are logical labels, not authenticated identities. Governance records are not durable, and the task-active callback is not transactionally integrated with FE-004.

The prototype must not be exposed directly to untrusted agents. Its internal Python interfaces are not an independent security boundary.

No existing GitHub repository was modified.

---

# 21. Next Phase — AMB-R017
## Authenticated Daemon IPC, Governed Worker Integration & Action Lifecycle

Before introducing real autonomous agents, the Durable Task Kernel and Governance Kernel need to become a coherent control plane.

| Component | Next deliverable |
|---|---|
| Daemon IPC | Local Unix domain socket interface |
| Client authentication | Local peer identity and authorization |
| CLI migration | Replace direct database access |
| Worker identity | Trusted execution-session binding |
| Governance integration | Connect task state and capability leases |
| Action journal | Durable proposed and authorized operations |
| Approval persistence | Transactional approval records |
| Worker supervisor | Controlled process lifecycle |
| Cancellation | Revoke execution authority |
| Recovery | Reconcile interrupted operations |
| Integration tests | Task-to-governance execution fixtures |
| Isolation qualification | Continue FE-005 on supported environment |

### Target architecture

```mermaid
flowchart TB
    CLI[ambiosctl]
    TRAY[Future Tauri Tray]
    IPC[Authenticated Local IPC]

    CLI --> IP
