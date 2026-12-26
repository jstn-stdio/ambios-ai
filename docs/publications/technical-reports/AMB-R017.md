---
source_id: "AMB-R017"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-057-bbb2164c-72e3-4251-b700-b103aa6a7555.md"
release_id: "R017"
---

# AMBIOS AI — AMB-R017
## Authenticated Daemon IPC, Governed Execution & Durable Action Lifecycle

| Metadata | Status |
|---|---|
| Research ID | `AMB-R017` |
| Previous phase | Governance Kernel |
| Current phase | Control Plane Integration |
| Project version | Foundation v0.4 |
| Experiments | FE-004 / FE-005 v2 |
| New integration tests | **7/7 passed** |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| OS-level isolation | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release preserves the previous research documentation and experimental implementations while introducing a local IPC controller, durable action journal, persistent approvals and task-aware authorization.

| Deliverable | File |
|---|---|
| Integrated control plane | :chatgpt-content-reference{index="1"} |
| Integration test suite | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Experiment documentation | :chatgpt-content-reference{index="4"} |
| Updated project overview | :chatgpt-content-reference{index="5"} |

---

# 02. Architectural Significance

Previously, AMBIOS had two independently tested foundations:

| Component | Responsibility |
|---|---|
| Durable Task Kernel | Determines what work exists and its execution state |
| Governance Kernel | Determines what operations are permitted |

The current experiment connects durable task state with a narrow authorization implementation behind a local daemon interface.

This establishes the foundation through which future desktop interfaces, voice pipelines and agent runtimes can communicate with AMBIOS without directly managing its database.

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph CLIENTS[Client Interfaces]
        CLI[CLI - Implemented]
        TRAY[Tauri Tray - Future]
        VOICE[Voice Interface - Future]
        MOBILE[Mobile Companion - Future]
    end

    HUMAN --> CLIENTS
    CLIENTS --> IPC[Unix Domain Socket]

    subgraph DAEMON[AMBIOS Control Plane]
        AUTH[Peer Identity Check]
        ROUTER[Request Dispatcher]
        DTK[Durable Task Kernel]
        POLICY[Authorization Evaluator]
        ACTION[Action Journal]
        APPROVAL[Approval Manager]
        STOP[Emergency Latch]
    end

    IPC --> AUTH
    AUTH --> ROUTER
    ROUTER --> DTK
    ROUTER --> POLICY
    POLICY --> APPROVAL
    POLICY --> STOP
    POLICY --> ACTION

    DTK --> DB[(SQLite)]
    ACTION --> DB
    APPROVAL --> DB
    STOP --> DB

    ACTION --> FIXTURE[Synthetic Resource Execution]
```

The current implementation is intentionally restricted to synthetic resource operations. It does not yet execute arbitrary programs or autonomous agent instructions.

---

# 03. Implementation Progress

| Capability | v0.3 | v0.4 |
|---|---|---|
| Durable task persistence | Implemented | Retained |
| Worker attempts | Implemented | Integrated |
| Transactional events | Implemented | Extended |
| Deterministic authorization | In-memory prototype | Durable experimental baseline |
| Local daemon IPC | Pending | Implemented |
| Unix domain socket | Pending | Implemented |
| OS peer identity verification | Pending | Implemented |
| CLI without direct database access | Pending | Experimental implementation |
| Single daemon ownership | Pending | File-lock implementation |
| Durable action journal | Pending | Implemented |
| Persistent approvals | Pending | Implemented |
| Approval replay protection | In memory | Database-backed |
| Task-aware authorization | Synthetic callback | Database-backed |
| Persistent emergency latch | Pending | Implemented |
| Restart invalidation | Pending | Tested |
| Authenticated worker sessions | Pending | Pending |
| Real process supervision | Pending | Pending |
| OS sandbox | Blocked | Pending |
| External action reconciliation | Pending | Pending |

---

# 04. AMBIOS Local Communication Protocol

## 04.1 Communication architecture

The experimental controller now uses a Linux Unix domain socket.

```mermaid
sequenceDiagram
    participant C as CLI Client
    participant S as Unix Socket
    participant D as AMBIOS Daemon
    participant K as Task Kernel
    participant DB as SQLite

    C->>S: JSON request
    S->>D: Verify peer UID
    D->>K: Submit assignment
    K->>DB: Persist task and event
    DB-->>K: Transaction committed
    K-->>D: Task identifier
    D-->>C: JSON response
```

## 04.2 Transport specification

| Property | Implementation |
|---|---|
| Transport | Unix domain socket |
| Protocol | Newline-delimited JSON |
| Request limit | 64 KiB |
| Server request timeout | 2 seconds |
| Client socket timeout | 5 seconds |
| Peer verification | Linux `SO_PEERCRED` |
| Socket permissions | `0600` |
| Runtime directory permissions | `0700` required |
| Daemon ownership | Exclusive file lock |
| Network exposure | None |
| Database ownership | Daemon through new IPC interface |

### Example request

```json
{
  "op": "submit",
  "key": "research-001",
  "objective": "Investigate repository architecture"
}
```

### Example response format

```json
{
  "ok": true,
  "result": "<task-id>"
}
```

### Error response format

```json
{
  "ok": false,
  "error": "PermissionError"
}
```

The protocol is intentionally small. Version negotiation, streaming, request correlation and generated client bindings remain future requirements.

---

# 05. Local Identity and Trust Boundaries

AMBIOS must distinguish identity from authority.

| Identity | Intended responsibility | Current status |
|---|---|---|
| Human controller | Submit, approve and cancel assignments | Same-UID trusted client |
| Desktop interface | Present information and human controls | Future |
| Chief of Staff | Coordinate assignments | Future |
| Researcher | Perform authorized research | Synthetic representation |
| Reviewer | Review produced findings | Future |
| Execution worker | Perform bounded operations | Synthetic attempt |
| External runtime | Execute delegated assignments | Future |

The operating system provides the peer UID associated with a connected socket.

However, a same-user process is not necessarily a trustworthy application.

**The current IPC implementation authenticates local operating-system identity, not human intent or individual application identity.**

A malicious process running under the same account remains outside the protection provided by this prototype.

---

# 06. Durable Action Journal

The distinction between tasks and actions is now represented in persistent storage.

```mermaid
flowchart TD
    TASK[Human Assignment]
    ATTEMPT[Execution Attempt]

    TASK --> ATTEMPT

    ATTEMPT --> A1[Action 001]
    ATTEMPT --> A2[Action 002]
    ATTEMPT --> A3[Action 003]

    A1 --> CONFIRMED[Confirmed]
    A2 --> APPROVAL[Awaiting Authorization]
    A3 --> DENIED[Denied]
```

An assignment might eventually involve hundreds of operations. Each governed operation requires its own authorization and execution evidence.

## Implemented action record

| Field | Responsibility |
|---|---|
| `id` | Unique action identifier |
| `task` | Associated assignment |
| `attempt` | Associated execution attempt |
| `resource` | Requested resource identifier |
| `state` | Authorization or execution state |
| `result` | Synthetic operation result |

### Illustrative action record

```json
{
  "id": "<action-id>",
  "task": "<task-id>",
  "attempt": "<attempt-id>",
  "resource": "repository.source",
  "state": "confirmed",
  "result": "Synthetic fixture: repository.source"
}
```

Action identifiers and resource bindings are generated or recorded by the trusted controller.

---

# 07. Implemented Action Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    [*] --> Authorized
    [*] --> Denied

    Proposed --> Authorized: Approval granted
    Proposed --> Abandoned: Cancel or restart

    Authorized --> Confirmed: Governed synthetic read
    Authorized --> Abandoned: Cancel or restart

    Confirmed --> [*]
    Denied --> [*]
    Abandoned --> [*]
```

| State | Meaning |
|---|---|
| Proposed | Additional approval required |
| Authorized | Eligible for execution, subject to revalidation |
| Denied | Operation prohibited |
| Confirmed | Synthetic operation completed |
| Abandoned | Pending operation invalidated |

The full canonical lifecycle will eventually introduce `Prepared`, `Dispatched`, `OutcomeUnknown`, `Reconciling` and `InterventionRequired`.

Those states are necessary for real external side effects but are not implemented in this experiment.

---

# 08. Task-Aware Authorization

The authorization implementation checks the associated execution attempt against the Durable Task Kernel.

```mermaid
flowchart TD
    REQUEST[Execute Action]
    STOP{Emergency Stop Active?}
    ATTEMPT{Active Execution Attempt?}
    STATE{Action Authorized?}
    RESOURCE{Resource Permitted?}
    APPROVAL{Approval Required?}
    VALID{Valid Unused Approval?}
    EXECUTE[Execute Synthetic Read]
    COMMIT[Persist Result and Event]
    DENY[Deny Operation]

    REQUEST --> STOP
    STOP -->|Yes| DENY
    STOP -->|No| ATTEMPT
    ATTEMPT -->|No| DENY
    ATTEMPT -->|Yes| STATE
    STATE -->|No| DENY
    STATE -->|Yes| RESOURCE
    RESOURCE -->|No| DENY
    RESOURCE -->|Yes| APPROVAL
    APPROVAL -->|No| EXECUTE
    APPROVAL -->|Yes| VALID
    VALID -->|No| DENY
    VALID -->|Yes| EXECUTE
    EXECUTE --> COMMIT
```

### Synthetic policy fixtures

| Resource | Policy |
|---|---|
| `repository.source` | Allowed |
| `repository.review` | Human-controller approval required |
| `host.credentials` | Denied |
| Any unknown resource | Denied |

These fixtures contain no real repository files, credentials or personal information.

The policy is currently a fixed allowlist, rather than the complete configurable capability-contract evaluator envisioned for AMBIOS.

---

# 09. Persistent Approval Manager

The previous governance experiment stored approvals in memory.

This version introduces database-backed approval records.

```mermaid
sequenceDiagram
    participant W as Synthetic Worker
    participant G as Governance Controller
    participant H as Trusted Human Client
    participant DB as SQLite

    W->>G: Propose restricted action
    G->>DB: Persist proposed action
    H->>G: Approve action identifier
    G->>DB: Persist approval and expiration
    W->>G: Request execution
    G->>DB: Revalidate attempt and approval
    G->>DB: Consume approval and confirm action
    G-->>W: Synthetic result
```

| Approval property | Status |
|---|---|
| Durable storage | Implemented |
| Binding to action identifier | Implemented |
| Binding to execution attempt | Implemented through action |
| Expiration | Implemented |
| Single-use consumption | Implemented |
| Replay prevention | Tested |
| Denied-action approval rejection | Tested |
| Cancellation invalidation | Tested |
| Restart invalidation | Tested |
| Authenticated human confirmation | Pending |
| WebAuthn | Pending |
| Floating confirmation HUD | Pending |

The current approval lifetime is 60 seconds, using wall-clock expiration. This is a provisional experimental setting.

---

# 10. Persistent Emergency Circuit Breaker

The emergency authorization latch now survives daemon restarts.

```mermaid
flowchart LR
    HUMAN[Emergency Stop]
    LATCH[Persist Stop Flag]
    APPROVAL[Invalidate Approvals]
    ACTION[Abandon Pending Actions]
    TASK[Cancel Tasks]
    DENY[Reject Subsequent Execution]

    HUMAN --> LATCH
    LATCH --> APPROVAL
    LATCH --> ACTION
    LATCH --> TASK
    LATCH --> DENY
```

| Emergency behavior | Status |
|---|---|
| Persistent stop flag | Implemented |
| Reject new assignments | Implemented |
| Reject new worker claims | Implemented |
| Reject subsequent execution | Implemented |
| Invalidate pending approvals | Implemented |
| Abandon pending actions | Implemented |
| Cancel existing tasks | Implemented |
| Preserve stop across restart | Tested |
| Terminate process trees | Pending |
| Revoke external network access | Pending |
| Revoke credentials | Pending |
| Emergency reset workflow | Pending |

There is deliberately no remote reset operation in this experiment.

This remains an authorization-level circuit breaker, not a complete process termination mechanism.

---

# 11. Restart and Recovery Behavior

The current synthetic operations have no external side effects. This permits conservative invalidation and requeueing.

```mermaid
flowchart TD
    START[Daemon Startup]
    LOCK[Acquire Exclusive Lock]
    DB[Open Persistent Database]
    INVALIDATE[Invalidate Outstanding Approvals]
    ABANDON[Abandon Pending Actions]
    EXPIRE[Expire Interrupted Attempts]
    RECOVER[Requeue Synthetic Assignments]
    STOP{Persistent Stop Flag?}
    BLOCK[Execution Disabled]
    READY[Accept Controller Requests]

    START --> LOCK
    LOCK --> DB
    DB --> INVALIDATE
    INVALIDATE --> ABANDON
    ABANDON --> EXPIRE
    EXPIRE --> RECOVER
    RECOVER --> STOP
    STOP -->|Yes| BLOCK
    STOP -->|No| READY
```

| Interrupted entity | Recovery behavior |
|---|---|
| Accepted task | Preserved |
| Running synthetic attempt | Expired and requeued |
| Proposed action | Abandoned |
| Authorized action | Abandoned |
| Outstanding approval | Invalidated |
| Confirmed synthetic action | Preserved |
| Emergency stop flag | Preserved |

This recovery policy must not be applied blindly to real external operations such as sending emails, publishing content, modifying remote infrastructure or making payments.

---

# 12. Database Architecture

The previous FE-004 persistence layer is reused.

```mermaid
erDiagram
    TASKS ||--o{ ATTEMPTS : contains
    TASKS ||--o{ EVENTS : produces
    TASKS ||--o{ ARTIFACTS : produces
    TASKS ||--o{ ACTIONS : authorizes
    ATTEMPTS ||--o{ ACTIONS : performs
    ACTIONS ||--o| APPROVALS : requires
    EVENTS ||--|| OUTBOX : publishes
```

| Table | Origin | Responsibility |
|---|---|---|
| `tasks` | FE-004 | Canonical assignment state |
| `attempts` | FE-004 | Execution attempts |
| `events` | FE-004 | Lifecycle events |
| `outbox` | FE-004 | Pending event delivery |
| `artifacts` | FE-004 | Deliverable records |
| `actions` | R017 | Durable governed operations |
| `approvals` | R017 | Action-specific approvals |
| `control_flags` | R017 | Persistent emergency state |

Approval consumption, synthetic execution confirmation and corresponding event recording occur within the same transaction.

The cancellation and global-stop workflows still span multiple transactions and require further crash-consistency testing.

---

# 13. Controller Operations

The new IPC interface exposes a narrow set of operations.

| Operation | Responsibility |
|---|---|
| `submit` | Accept assignment |
| `tasks` | List assignments |
| `status` | Retrieve assignment state |
| `events` | Retrieve lifecycle events |
| `claim` | Claim a synthetic execution attempt |
| `propose` | Record proposed action |
| `approve` | Authorize eligible action |
| `execute` | Execute governed synthetic read |
| `actions` | Inspect action journal |
| `cancel` | Cancel assignment |
| `stop` | Activate persistent emergency latch |

All these operations are currently exposed to trusted same-user controller clients.

A future worker-facing protocol must expose a substantially narrower interface without administrative approval or emergency-reset privileges.

---

# 14. Actual Automated Test Results

The integration suite launches the controller as a separate operating-system process and communicates through the Unix domain socket.

| Test | Verification | Result |
|---|---|---|
| `test_read` | Authorized execution and replay rejection | PASS |
| `test_denied` | Prohibited operation cannot be approved or executed | PASS |
| `test_approval` | Approval requirement and single-use consumption | PASS |
| `test_cancel` | Cancelled assignment cannot execute approved action | PASS |
| `test_restart` | Abrupt daemon termination and restart invalidation | PASS |
| `test_stop` | Emergency latch persists after restart | PASS |
| `test_socket_mode` | Socket permissions restricted to owner | PASS |

Actual final execution output:

```text
test_approval ... ok
test_cancel ... ok
test_denied ... ok
test_read ... ok
test_restart ... ok
test_socket_mode ... ok
test_stop ... ok

----------------------------------------------------------------------
Ran 7 tests in 31.104s

OK
```

**:chatgpt-content-reference{index="6"}**

## Cumulative experimental evidence

| Experiment | Previously recorded passing tests |
|---|---:|
| FE-004 v2 — Durable Task Kernel | 10 |
| FE-005 v1 — Governance Kernel | 13 |
| FE-005 v2 — IPC integration | 7 |
| **Total across these experiments** | **30** |

The previous 23 tests were not rerun during R017. The cumulative count represents historical results plus the seven newly executed tests, not a fresh combined regression run.

---

# 15. Updated Repository Structure

```text
ambios-r017/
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
    │
    ├── FE-001/
    │   ├── README.md
    │   └── diagnose.sh
    │
    ├── FE-004/
    │   └── v2/
    │       ├── kernel.py
    │       ├── ambiosd.py
    │       ├── ambiosctl.py
    │       ├── test_kernel.py
    │       └── schemas/
    │
    └── FE-005/
        ├── governance.py
        ├── test_governance.py
        ├── capability-contract.schema.json
        ├── probe.py
        │
        └── v2/
            ├── README.md
            ├── control.py
            ├── test_control.py
            └── results.txt
```

Historical experiments remain preserved rather than overwritten.

---

# 16. Running AMBIOS v0.4

Extract the updated package on Ubuntu.

```bash
cd ambios-r017/experiments/FE-005/v2
```

## Run the integration tests

```bash
python3 -S -m unittest -v
```

## Terminal 1 — Start the control plane

```bash
python3 -S control.py serve /tmp/ambios-private-demo
```

Use a fresh private directory for the experiment.

## Terminal 2 — Submit an assignment

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"submit","key":"demo","objective":"Investigate repository architecture"}'
```

## Inspect assignments

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"tasks"}'
```

## Claim a synthetic execution attempt

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"claim"}'
```

## Propose an authorized resource operation

Replace `ATTEMPT_ID` with the returned attempt identifier.

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"propose","attempt":"ATTEMPT_ID","resource":"repository.source"}'
```

## Execute the proposed action

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"execute","action":"ACTION_ID"}'
```

Expected synthetic result:

```json
{
  "ok": true,
  "result": "Synthetic fixture: repository.source"
}
```

## Activate emergency stop

```bash
python3 -S control.py request /tmp/ambios-private-demo \
  '{"op":"stop"}'
```

The emergency stop remains active for that experimental database after restart.

No API keys, model downloads or external Python packages are required.

---

# 17. Architecture Invariant Qualification

| Invariant | Evidence status |
|---|---|
| AMBIOS owns canonical task state | Demonstrated |
| Durable task acceptance | Demonstrated |
| Model-independent control plane | Demonstrated |
| Separate execution attempts | Demonstrated |
| Deterministic synthetic authorization | Demonstrated |
| Task-aware authorization | Demonstrated |
| Persistent action records | Implemented and exercised |
| Persistent single-use approvals | Demonstrated |
| Cancellation blocks subsequent governed actions | Demonstrated |
| Restart
