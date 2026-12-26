---
source_id: "AMB-R015"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-059-bbb21767-5d08-4116-bcd2-684f47134b01.md"
release_id: "R015"
---

# AMBIOS AI — AMB-R015
## Durable Task Kernel, Canonical Contracts & Daemon Foundation

| Metadata | Status |
|---|---|
| Research ID | `AMB-R015` |
| Previous phase | Executable Project Foundation |
| Current phase | Control Plane Implementation |
| Architecture milestone | M2 — Durable Task Kernel |
| Experiment | FE-004 v2 |
| Evidence level | E3 — Executed prototype |
| Automated tests | **10/10 passed** |
| CLI demonstration | Passed |
| External dependencies | Zero |
| API cost | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This package preserves the previous foundation documentation and FE-004 prototype while introducing an expanded, executable control-plane experiment.

| Deliverable | File |
|---|---|
| Durable Task Kernel v2 | :chatgpt-content-reference{index="1"} |
| Persistent daemon prototype | :chatgpt-content-reference{index="2"} |
| Command-line interface | :chatgpt-content-reference{index="3"} |
| Automated test suite | :chatgpt-content-reference{index="4"} |
| Test results | :chatgpt-content-reference{index="5"} |
| Execution demonstration | :chatgpt-content-reference{index="6"} |
| Experiment documentation | :chatgpt-content-reference{index="7"} |

---

## 02. Implementation Progress

The previous prototype demonstrated basic task persistence and state transitions. This version introduces the infrastructure necessary for independent background execution.

| Capability | v0.1 | v0.2 |
|---|---|---|
| Durable task submission | Implemented | Retained |
| Idempotency | Implemented | Tested |
| SQLite persistence | Implemented | Expanded |
| Task attempts | — | Implemented |
| Local scheduler | — | Implemented |
| Worker claiming | — | Implemented |
| Worker leases | — | Implemented |
| Worker heartbeats | — | Implemented |
| Lease expiration | — | Implemented |
| Interrupted-worker recovery | — | Tested |
| Concurrent task claiming | — | Tested |
| Stale-worker rejection | — | Tested |
| Transactional outbox storage | — | Implemented |
| Artifact records | — | Implemented |
| Versioned database initialization | — | Implemented |
| Canonical JSON schemas | — | Drafted |
| Persistent daemon | — | Prototype |
| CLI | — | Implemented |
| Authenticated IPC | — | Pending |
| Real agent execution | — | Pending |

---

## 03. Updated Repository Structure

```text
ambios-r015/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── docs/
│   ├── architecture/
│   ├── product/
│   ├── research/
│   └── validation/
│
└── experiments/
    ├── EXPERIMENT-INDEX.md
    ├── FE-001/
    │   ├── README.md
    │   └── diagnose.sh
    │
    └── FE-004/
        ├── README.md
        ├── kernel.py
        ├── test_kernel.py
        ├── results.txt
        │
        └── v2/
            ├── README.md
            ├── kernel.py
            ├── ambiosd.py
            ├── ambiosctl.py
            ├── test_kernel.py
            ├── results.txt
            ├── demo.txt
            └── schemas/
                ├── task.schema.json
                ├── event.schema.json
                └── artifact.schema.json
```

The previous experiment remains intact to preserve historical implementation evidence.

---

## 04. Implemented Control Plane Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CLI[ambiosctl]
    DAEMON[ambiosd]
    SCHEDULER[Local Scheduler]
    KERNEL[Durable Task Kernel]
    WORKER[Simulated Worker]

    HUMAN --> CLI
    CLI --> KERNEL
    DAEMON --> SCHEDULER
    SCHEDULER --> KERNEL
    SCHEDULER --> WORKER
    WORKER --> KERNEL

    subgraph STORAGE[SQLite Persistence]
        TASKS[Tasks]
        ATTEMPTS[Execution Attempts]
        EVENTS[Domain Events]
        OUTBOX[Transactional Outbox]
        ARTIFACTS[Artifacts]
    end

    KERNEL <--> STORAGE
```

The current CLI communicates through the shared local database. Authenticated daemon IPC will replace this experimental arrangement before untrusted runtimes are introduced.

---

## 05. Durable Task Kernel v2

The Durable Task Kernel establishes the authoritative lifecycle of work delegated to AMBIOS.

### Implemented interfaces

| Method | Responsibility |
|---|---|
| `submit()` | Durably accept an assignment |
| `status()` | Retrieve authoritative task state |
| `tasks()` | List accepted assignments |
| `events()` | Retrieve lifecycle history |
| `claim()` | Reserve queued work |
| `heartbeat()` | Extend an active worker lease |
| `finish()` | Complete a deterministic simulated assignment |
| `cancel()` | Cancel and invalidate active attempts |
| `recover()` | Requeue expired simulated attempts |
| `pending()` | Retrieve undelivered outbox events |
| `ack()` | Acknowledge an outbox event |

The kernel does not depend on Pydantic AI, Ruflo, OpenCode, OpenJarvis or any model provider.

This preserves the architectural requirement that AMBIOS owns its canonical task state.

---

## 06. Task and Execution Attempt Separation

A human assignment and the process executing that assignment are different entities.

```mermaid
flowchart TB
    TASK[Human Assignment]
    TASK --> A1[Attempt 001]
    TASK --> A2[Attempt 002]
    TASK --> A3[Attempt 003]

    A1 --> FAILED[Worker Interrupted]
    A2 --> EXPIRED[Lease Expired]
    A3 --> SUCCESS[Completed]
```

If a worker disappears, the original human assignment should not disappear with it.

| Entity | Lifecycle |
|---|---|
| Task | Represents the human's durable objective |
| Attempt | Represents one execution attempt |
| Worker | Represents an execution participant |
| Lease | Represents temporary execution ownership |
| Artifact | Represents a produced deliverable |
| Event | Represents a recorded lifecycle occurrence |

The implemented recovery behavior is currently limited to simulated workers without external side effects.

---

## 07. Worker Lease and Heartbeat Mechanism

```mermaid
sequenceDiagram
    participant S as Scheduler
    participant K as Task Kernel
    participant W as Worker

    S->>K: Claim queued task
    K-->>S: Task and attempt ID
    S->>W: Begin execution
    W->>K: Heartbeat
    K-->>W: Extend lease
    W->>K: Submit completion
    K->>K: Validate active attempt
    K->>K: Persist artifact and completion
```

### Lease responsibilities

| Condition | Kernel behavior |
|---|---|
| Active attempt | Accept valid worker operations |
| Incorrect worker identity | Reject operation |
| Expired lease | Reject completion |
| Cancelled attempt | Reject completion |
| Worker heartbeat | Extend valid lease |
| Expired simulated attempt | Requeue task |
| Concurrent worker claims | Allow only one claim for a task |

Worker identifiers are currently logical labels rather than authenticated security identities.

---

## 08. Interrupted Worker Recovery

The prototype now supports recovery from a terminated execution process.

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Running
    Running --> Queued: Expired simulated attempt
    Running --> Completed: Simulation accepted
    Running --> Cancelled
    Queued --> Cancelled
    Completed --> [*]
    Cancelled --> [*]
```

An actual subprocess-exit test was executed:

1. Submit an assignment.
2. Launch a separate Python process.
3. Claim the assignment.
4. Terminate the process without normal cleanup.
5. Allow the execution lease to expire.
6. Recover the original assignment.
7. Verify that its state returns to `queued`.

**Result: PASS.**

For real external operations, automatic requeueing will require outcome reconciliation. A terminated worker does not necessarily mean its external actions failed.

---

## 09. Transactional Outbox Foundation

The kernel now persists lifecycle events and corresponding outbox records within the same database transaction.

```mermaid
flowchart LR
    ACTION[Task Operation]
    ACTION --> TX[Database Transaction]

    TX --> STATE[Update Task State]
    TX --> EVENT[Insert Domain Event]
    TX --> OUTBOX[Insert Outbox Record]

    STATE --> COMMIT[Atomic Commit]
    EVENT --> COMMIT
    OUTBOX --> COMMIT

    COMMIT --> CONSUMER[Future Event Consumer]
```

This provides the foundation for future desktop notifications, progress streaming, mobile synchronization, audit records and runtime coordination.

| Outbox capability | Status |
|---|---|
| Transactional event creation | Implemented |
| Persistent pending records | Implemented |
| Pending event retrieval | Implemented |
| Event acknowledgement | Implemented |
| Persistence after database reopen | Tested |
| Automatic delivery transport | Pending |
| Consumer deduplication | Pending |
| Delivery retry scheduling | Pending |

---

## 10. Canonical Contract Foundation

Three initial JSON Schema contracts have been created.

| Contract | Purpose | File |
|---|---|---|
| Task | Canonical assignment representation | :chatgpt-content-reference{index="8"} |
| Event | Structured lifecycle occurrence | :chatgpt-content-reference{index="9"} |
| Artifact | Produced deliverable representation | :chatgpt-content-reference{index="10"} |

### Example task representation

```json
{
  "id": "task-uuid",
  "request_key": "research-request-001",
  "objective": "Investigate repository architecture",
  "state": "queued",
  "created": 1798040557.8259017
}
```

### Example domain event

```json
{
  "seq": 1,
  "task_id": "task-uuid",
  "type": "task.queued",
  "timestamp": 1798040557.8259017,
  "data": {}
}
```

These are initial experimental contracts. Runtime schema validation and generated Python, Rust and TypeScript bindings remain pending.

---

## 11. Daemon Foundation — `ambiosd`

The daemon prototype operates independently from the CLI.

```mermaid
flowchart TD
    START[Start Daemon]
    DB[Open Database]
    RECOVER[Recover Expired Attempts]
    CLAIM[Claim Queued Assignment]
    EXECUTE[Execute Simulation]
    FINISH[Persist Completion]
    WAIT[Wait]

    START --> DB
    DB --> RECOVER
    RECOVER --> CLAIM
    CLAIM -->|Available| EXECUTE
    CLAIM -->|Unavailable| WAIT
    EXECUTE --> FINISH
    FINISH --> WAIT
    WAIT --> RECOVER
```

This is the beginning of AMBIOS's persistent background runtime.

Eventually, the desktop tray, microphone, floating HUD and mobile companion will interact with this control plane without owning the execution lifecycle.

### Current implementation

| Daemon responsibility | Status |
|---|---|
| Persistent scheduling loop | Implemented |
| Queued assignment discovery | Implemented |
| Expired attempt recovery | Implemented |
| Simulated execution | Implemented |
| Graceful keyboard interruption | Implemented |
| Single-iteration mode | Implemented |
| Authenticated IPC server | Pending |
| Systemd integration | Pending |
| Independent worker supervision | Pending |
| Resource admission | Pending |
| Emergency circuit breaker | Pending |

---

## 12. Running AMBIOS v0.2

Extract the ZIP package and navigate to the experiment.

```bash
cd ambios-r015/experiments/FE-004/v2
```

No external Python packages are required.

### Terminal 1 — Start AMBIOS

```bash
python3 ambiosd.py --db ambios-v2.db
```

### Terminal 2 — Delegate an assignment

```bash
python3 ambiosctl.py --db ambios-v2.db \
  submit "Investigate repository architecture" \
  --key research-001
```

### List assignments

```bash
python3 ambiosctl.py --db ambios-v2.db tasks
```

### Inspect an assignment

```bash
python3 ambiosctl.py --db ambios-v2.db \
  status <task-id>
```

### Inspect lifecycle events

```bash
python3 ambiosctl.py --db ambios-v2.db \
  events <task-id>
```

### Cancel an assignment

```bash
python3 ambiosctl.py --db ambios-v2.db \
  cancel <task-id>
```

The daemon currently completes a deterministic simulation. It does not yet execute the natural-language objective.

---

## 13. Actual Execution Evidence

The CLI and daemon were executed against a temporary database.

The following is the resulting task record:

```json
{
  "id": "d2526bba-5776-4134-a55a-56342713fcb4",
  "request_key": "demo",
  "objective": "Simulate repository investigation",
  "state": "completed",
  "created": 1798040557.8259017
}
```

| Operation | Result |
|---|---|
| CLI task submission | PASS |
| Durable database insertion | PASS |
| Daemon task discovery | PASS |
| Worker claim | PASS |
| Simulated artifact creation | PASS |
| Completion persistence | PASS |
| CLI task retrieval | PASS |

:chatgpt-content-reference{index="11"}

---

## 14. Automated Test Results

All ten tests in the new experiment were executed successfully.

| Test | Verification | Result |
|---|---|---|
| `test_atomicity` | Transaction rollback | PASS |
| `test_cancel_fences` | Reject cancelled worker completion | PASS |
| `test_completion` | Simulated task completion | PASS |
| `test_concurrent_claim` | Prevent duplicate worker claims | PASS |
| `test_expiry` | Recover expired attempts | PASS |
| `test_heartbeat` | Extend active lease | PASS |
| `test_idempotency` | Prevent duplicate submissions | PASS |
| `test_outbox_reopen` | Preserve pending events | PASS |
| `test_process_exit_recovery` | Recover after subprocess termination | PASS |
| `test_wrong_worker` | Reject incorrect worker identity | PASS |

```text
Ran 10 tests in 2.316s

OK
```

| Metric | Measured result |
|---|---:|
| Tests executed | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass rate | 100% |
| Execution duration | 2.316 seconds |
| External dependencies | 0 |
| API expenditure | $0 |

:chatgpt-content-reference{index="12"}

These results demonstrate correctness for the defined fixtures, not comprehensive reliability or security.

---

## 15. Architecture Invariant Qualification

| Invariant | Current evidence |
|---|---|
| AMBIOS owns task state | Demonstrated |
| Durable task acceptance | Demonstrated |
| Model-independent operation | Demonstrated |
| Separate execution attempts | Demonstrated |
| Concurrent claim protection | Demonstrated |
| Stale-attempt rejection | Demonstrated |
| Worker interruption recovery | Partially demonstrated |
| Transactional lifecycle events | Demonstrated |
| Independent conversation lifecycle | Pending |
| Deterministic authorization | Pending |
| Independent OS enforcement | Pending |
| Delegation attenuation | Pending |
| Evidence-backed real deliverables | Pending |
| Workstation resource coexistence | Pending |

---

## 16. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | ⚪ Pending |
| FE-003 | Native agent harness | ⚪ Pending |
| FE-004 | Durable task kernel | 🟢 Prototype v2 tested |
| FE-005 | Restricted execution | 🔵 Next |
| FE-006 | Voice pipeline | ⚪ Pending |
| FE-007 | Independent lifecycles | ⚪ Pending |
| FE-008 | Workforce effectiveness | ⚪ Pending |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial evidence |
| FE-015 | Emergency stop | ⚪ Pending |
| FE-016 | Context isolation | ⚪ Pending |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 17. Limitations and Outstanding Blockers

The following limitations must be resolved before AMBIOS can execute real autonomous assignments.

| Limitation | Required resolution |
|---|---|
| CLI directly accesses SQLite | Authenticated daemon IPC |
| Worker identifiers are not authenticated | Trusted runtime identities |
| Lease expiry uses wall-clock time | Clock-change and recovery qualification |
| Simulated workers have no external effects | Action journal and reconciliation |
| Cancellation does not terminate processes | Execution supervisor |
| Outbox has no delivery transport | Durable event dispatcher |
| Database initialization is versioned | Actual upgrade migrations |
| JSON schemas are drafts | Runtime validation and contract tests |
| Simulation completion is not real verification | Acceptance and verification engine |
| No operating-system containment | FE-005 isolation experiments |
| AMD workstation remains unqualified | Execute FE-001 locally |

### Provisional decisions introduced

I selected a standard-library-only Python implementation, a polling scheduler, SQLite-backed leases, direct database CLI access for experimentation and a separate v2 experiment directory. These are temporary engineering choices, not finalized production architecture.

No existing GitHub repository was modified. All tests were executed in the available build environment, not on your workstation.

---

# 18. Next Phase — AMB-R016

## Governance Kernel, Capability Contracts & Restricted Execution

The next implementation phase will establish the security boundary before connecting real AI agents.

| Component | Planned deliverable |
|---|---|
| Governance Kernel | Deterministic authorization evaluator |
| Capability contracts | Versioned permission schema |
| Principal registry | Scoped execution identities |
| Resource resolver | Trusted resource identification |
| Capability leases | Bounded execution authority |
| Execution Gateway | Governed operation dispatch |
| Approval manager | Action-specific authorization |
| Bubblewrap adapter | Linux process isolation experiment |
| Emergency control | Revocation and termination |
| Security fixtures | Authorized and unauthorized operation tests |
| Audit records | Traceable authorization decisions |

### Intended architecture

```mermaid
flowchart TB
    TASK[Durable Task Kernel]
    AGENT[Future AI Agent]
    GATEWAY[Capability Gateway]
    CONTRACT[Capability Contract]
    POLICY[Deterministic Policy Evaluator]
    SUPERVISOR[Execution Supervisor]
    SANDBOX[Restricted Environment]
    AUDIT[Security Audit]

    TASK --> AGENT
    AGENT --> GATEWAY
    CONTRACT --> POLICY
    GATEWAY --> POLICY

    POLICY -->|Authorized| SUPERVISOR
    POLICY -->|Denied| AUDIT

    SUPERVISOR --> SANDBOX
    SANDBOX --> AUDIT
```

This is where the original AMBIOS WebMCP permission-boundary concept begins evolving into a universal governance system for an autonomous AI workforce.

---

## 19. Overall Development Progress

```mermaid
flowchart LR
    A[Research]
    B[Source Audits]
    C[Consolidation]
    D[Project Foundation]
    E[Durable Kernel]
    F[Governed Execution]
    G[Agent Intelligence]
    H[Desktop Presence]
    I[Voice Presence]
    J[Integrated MVP]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J

    style A fill:#166534,color:#fff
    style B fill:#166534,color:#fff
    style C fill:#166534,color:#fff
    style D fill:#166534,color:#fff
    style E fill:#166534,color:#fff
    style F fill:#1d4ed8,color:#fff
```

**Current achievement:** AMBIOS has a functioning experimental task kernel, persistent scheduler, CLI, execution leases, artifact records and tested recovery behavior.

**Next objective:** Give AMBIOS the ability to execute real operations without surrendering control of the human's workstation.
