---
source_id: "AMB-R019"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-055-bbb21023-9840-4616-ba41-4fa62f32910b.md"
release_id: "R019"
---

# AMBIOS AI — AMB-R019
## Unified Execution Gateway & Control Plane Hardening

| Metadata | Status |
|---|---|
| Research ID | `AMB-R019` |
| Previous phase | Execution Supervisor |
| Current phase | Unified Control Plane |
| Project version | Foundation v0.6 |
| Experiments | FE-004 / FE-005 / FE-015 |
| New automated tests | **6/6 passed** |
| End-to-end IPC demonstration | **Passed** |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| OS-level isolation | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release integrates the R017 local IPC controller with the R018 Execution Supervisor, allowing AMBIOS to automatically dispatch trusted background workers through a persistent daemon.

| Deliverable | File |
|---|---|
| Unified Control Plane | :chatgpt-content-reference{index="1"} |
| Integration Test Suite | :chatgpt-content-reference{index="2"} |
| Actual Test Results | :chatgpt-content-reference{index="3"} |
| End-to-End IPC Evidence | :chatgpt-content-reference{index="4"} |
| Experiment Documentation | :chatgpt-content-reference{index="5"} |
| Updated Roadmap | :chatgpt-content-reference{index="6"} |

All previous experimental implementations and documentation are preserved in the package.

---

## 02. Architectural Significance

The previous releases established individual components. R019 begins consolidating them into a functioning background execution system.

| Release | Engineering contribution |
|---|---|
| R014 | Executable project foundation |
| R015 | Durable assignments and execution attempts |
| R016 | Deterministic capability authorization |
| R017 | Local IPC and persistent approvals |
| R018 | Managed operating-system workers |
| **R019** | **Automatic background execution through unified IPC and supervision** |

Previously, the controller and supervisor operated independently. Now, a client can submit an assignment through IPC, disconnect, and allow the daemon to discover, dispatch, monitor and complete the simulated assignment independently.

This is an important foundation for the intended AMBIOS experience: speaking an instruction into a microphone, returning to another activity and allowing the workforce to continue operating.

---

## 03. Implemented Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CLI[CLI Client]
    TRAY[Future Desktop Tray]
    VOICE[Future Voice Interface]

    HUMAN --> CLI
    HUMAN -.-> TRAY
    HUMAN -.-> VOICE

    CLI --> IPC[Local Unix Socket]
    TRAY -.-> IPC
    VOICE -.-> IPC

    subgraph DAEMON[Unified AMBIOS Daemon]
        AUTH[Peer UID Verification]
        ROUTER[Controller Dispatcher]
        DTK[Durable Task Kernel]
        SCHEDULER[Automatic Scheduler]
        SUP[Execution Supervisor]
        STOP[Emergency Latch]
        VALIDATE[Fixture Result Validator]
    end

    IPC --> AUTH
    AUTH --> ROUTER
    ROUTER --> DTK
    ROUTER --> STOP

    DTK --> SCHEDULER
    SCHEDULER --> SUP
    STOP --> SUP

    SUP --> WORKER[Trusted Worker Process]
    WORKER --> VALIDATE
    VALIDATE --> DTK

    DTK <--> DB[(SQLite)]
```

The diagram distinguishes the implemented control plane from future desktop and voice interfaces.

The general-purpose capability gateway is not yet integrated. Execution remains restricted to a fixed, trusted worker fixture.

---

## 04. Implementation Progress

| Capability | R018 | R019 |
|---|---|---|
| Durable task acceptance | Implemented | Retained |
| Local IPC | Separate experiment | Integrated |
| Managed worker processes | Implemented | Integrated |
| Automatic worker scheduling | Pending | Implemented |
| Independent background execution | Partial | Demonstrated |
| Worker heartbeat renewal | Pending | Implemented |
| Task cancellation through IPC | Partial | Integrated |
| Persistent emergency latch | Separate experiment | Integrated |
| Process termination on emergency stop | Separate experiment | Integrated |
| Artifact retrieval through IPC | Pending | Implemented |
| Execution health inspection | Pending | Implemented |
| Administrative interface restriction | Partial | Improved |
| Unknown action classification | Pending | Preliminary |
| General capability gateway | Pending | Pending |
| OS-level sandbox | Blocked | Unqualified |
| Native agent intelligence | Pending | Pending |

---

## 05. Independent Background Execution

The unified daemon now owns the scheduling lifecycle.

```mermaid
sequenceDiagram
    participant H as Human Client
    participant D as AMBIOS Daemon
    participant K as Durable Kernel
    participant S as Supervisor
    participant W as Worker

    H->>D: Submit assignment
    D->>K: Persist assignment
    K-->>D: Task identifier
    D-->>H: Acknowledge submission

    Note over H: Client can disconnect

    D->>K: Discover queued assignment
    D->>S: Dispatch trusted worker
    S->>W: Launch worker process
    W-->>S: Structured result
    S->>S: Validate fixture result
    S->>K: Persist completion and artifact

    Note over H: Human returns later

    H->>D: Request task status
    D-->>H: Completed
```

### Lifecycle separation

| Lifecycle | Owner |
|---|---|
| Client connection | IPC transport |
| Human assignment | Durable Task Kernel |
| Execution attempt | Scheduler |
| Worker process | Execution Supervisor |
| Completion evidence | Artifact storage |
| Emergency authorization | Persistent controller state |

Closing the submitting CLI no longer requires terminating the associated assignment.

The daemon remains responsible for execution.

---

## 06. Automatic Scheduler

The initial scheduler is deliberately simple and deterministic.

```mermaid
flowchart TD
    TICK[Scheduler Tick]
    STOP{Emergency Stop Active?}
    POLL[Monitor Existing Worker]
    HEARTBEAT[Renew Active Lease]
    CAPACITY{Worker Capacity Available?}
    QUEUE{Queued Assignment Exists?}
    LAUNCH[Launch Trusted Fixture]
    WAIT[Wait for Next Tick]

    TICK --> STOP
    STOP -->|Yes| WAIT
    STOP -->|No| POLL
    POLL --> HEARTBEAT
    HEARTBEAT --> CAPACITY
    CAPACITY -->|No| WAIT
    CAPACITY -->|Yes| QUEUE
    QUEUE -->|No| WAIT
    QUEUE -->|Yes| LAUNCH
    LAUNCH --> WAIT
```

### Experimental configuration

| Parameter | Current setting |
|---|---:|
| Server polling interval | 50 ms |
| Heartbeat renewal interval | 1 second |
| Worker lease duration | 60 seconds |
| Concurrent workers | 1 |
| Default worker deadline | 3 seconds |
| Scheduling policy | First queued assignment |
| Arbitrary command execution | Disabled |
| External runtime execution | Disabled |

These are configuration values, not measured performance benchmarks.

Priority scheduling, parallel execution, dependency graphs and resource-aware admission remain future requirements.

---

## 07. Execution Gateway Foundation

The intended execution gateway will become the central entry point for operations proposed by agents.

```mermaid
flowchart LR
    AGENT[Agent Proposal]
    GATEWAY[Execution Gateway]
    POLICY[Deterministic Authorization]
    JOURNAL[Action Journal]
    SUP[Execution Supervisor]
    VERIFY[Verification]

    AGENT --> GATEWAY
    GATEWAY --> POLICY
    POLICY --> JOURNAL
    JOURNAL --> SUP
    SUP --> VERIFY
```

### Current qualification

| Gateway capability | Status |
|---|---|
| Central automatic fixture dispatch | Implemented |
| Fixed executable selection | Implemented |
| Execution attempt association | Implemented |
| Session-correlated result | Implemented |
| Worker deadline | Implemented |
| Deterministic fixture validation | Implemented |
| General capability-contract evaluation | Pending |
| Durable pre-dispatch action record | Pending |
| Runtime-specific permissions | Pending |
| Human approval integration with workers | Pending |
| Independent OS enforcement | Pending |

The current implementation is a narrow execution entry point, not yet the complete universal gateway.

---

## 08. Administrative and Worker Interface Separation

The new automatic controller restricts its externally exposed operations.

| Operation | Availability |
|---|---|
| `submit` | Enabled |
| `tasks` | Enabled |
| `status` | Enabled |
| `events` | Enabled |
| `actions` | Enabled — inspection |
| `artifacts` | Enabled |
| `health` | Enabled |
| `cancel` | Enabled |
| `stop` | Enabled |
| `claim` | Disabled |
| `propose` | Disabled |
| `approve` | Disabled |
| `execute` | Disabled |
| Arbitrary shell execution | Not exposed |

Manual execution operations from R017 are disabled in automatic fixture mode.

This avoids allowing controller clients to interfere with the scheduler's ownership of execution attempts. It also means that real approval-driven worker execution remains to be implemented.

Workers continue communicating through private subprocess pipes rather than administrative IPC.

---

## 09. Persistent Emergency Control

The previous persistent authorization latch and process supervisor are now connected.

```mermaid
flowchart TD
    HUMAN[Human Emergency Stop]
    IPC[Controller Request]
    LATCH[Persist Emergency Latch]
    REVOKE[Invalidate Pending Actions and Approvals]
    CANCEL[Cancel Assignments]
    TERMINATE[Terminate Managed Workers]
    BLOCK[Block Subsequent Scheduling]

    HUMAN --> IPC
    IPC --> LATCH
    LATCH --> REVOKE
    REVOKE --> CANCEL
    CANCEL --> TERMINATE
    TERMINATE --> BLOCK
```

| Emergency behavior | Status |
|---|---|
| Persist emergency authorization state | Implemented |
| Reject subsequent assignments | Tested |
| Prevent new worker launches | Tested |
| Cancel active assignments | Implemented |
| Terminate managed direct children | Implemented |
| Preserve emergency state after restart | Tested |
| Confirm arbitrary descendant termination | Pending |
| Revoke external credentials | Pending |
| Revoke network connectivity | Pending |
| Atomic cancellation and termination | Pending |
| Authenticated reset workflow | Pending |

There is deliberately no reset endpoint in this experiment.

The current emergency operation spans multiple transactions and OS operations. It is not yet a crash-atomic emergency mechanism.

---

## 10. Action Lifecycle and Recovery

The canonical action lifecycle remains:

```mermaid
stateDiagram-v2
    [*] --> Proposed

    Proposed --> Denied
    Proposed --> Authorized

    Authorized --> Prepared
    Prepared --> Dispatched

    Dispatched --> Confirmed
    Dispatched --> Failed
    Dispatched --> OutcomeUnknown

    OutcomeUnknown --> Reconciling
    Reconciling --> Confirmed
    Reconciling --> Failed
    Reconciling --> InterventionRequired

    Confirmed --> [*]
    Failed --> [*]
    Denied --> [*]
```

R019 adds preliminary startup classification for action records found in `prepared` or `dispatched` states, marking them as `outcome_unknown`.

However, the new automatic worker does not yet produce these durable action records. Therefore, this classification is a preparatory mechanism rather than demonstrated external-action recovery.

| Recovery requirement | Status |
|---|---|
| Preserve accepted assignments | Previously demonstrated |
| Recover interrupted synthetic attempts | Previously demonstrated |
| Invalidate stale approvals | Previously demonstrated |
| Preserve emergency state | Demonstrated |
| Classify uncertain action records | Preliminary implementation |
| Durable intent before worker launch | Pending |
| Reconcile external effects | Pending |
| Clean up workers after daemon crash | Pending |
| Prevent duplicate external effects | Pending |

AMBIOS must never assume that an interrupted external operation necessarily failed.

---

## 11. Artifact Retrieval and Verification

Completed assignments now expose their stored artifacts through the unified IPC interface.

### Example artifact

```json
{
  "id": "<artifact-id>",
  "task_id": "<task-id>",
  "kind": "simulation",
  "content": "Deterministic simulation completed; no research performed."
}
```

The explicit simulation label is important.

AMBIOS must distinguish between a worker successfully executing a fixture and an intelligent agent actually satisfying a human objective.

### Verification maturity

| Level | Verification mechanism | Status |
|---|---|---|
| V0 | Structural result validation | Implemented |
| V1 | Deterministic fixture validation | Implemented |
| V2 | Functional objective verification | Pending |
| V3 | Environment-based validation | Pending |
| V4 | Evidence-backed findings | Pending |
| V5 | Independent specialist review | Pending |
| V6 | Human acceptance | Pending |

The current implementation does not claim that a repository has been investigated simply because a worker completed successfully.

---

## 12. Actual Automated Test Results

All six new integration tests were executed successfully.

| Test | Verification | Result |
|---|---|---|
| `test_cancel` | Cancel assignment and terminate managed child | PASS |
| `test_completion` | Automatically execute and persist simulation artifact | PASS |
| `test_no_manual_claim` | Reject manual worker claiming | PASS |
| `test_no_sandbox` | Keep unqualified sandbox execution disabled | PASS |
| `test_serial_queue` | Enforce single-worker scheduling capacity | PASS |
| `test_stop_restart` | Preserve emergency stop across restart | PASS |

Actual output:

```text
test_cancel ... ok
test_completion ... ok
test_no_manual_claim ... ok
test_no_sandbox ... ok
test_serial_queue ... ok
test_stop_restart ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.255s

OK
```

**:chatgpt-content-reference{index="7"}**

---

## 13. Actual End-to-End IPC Demonstration

In addition to the six automated tests, I launched the unified daemon as a separate OS process and communicated with it through its Unix domain socket.

| Operation | Actual result |
|---|---|
| Start unified daemon | PASS |
| Connect through IPC | PASS |
| Submit assignment | PASS |
| Automatically discover queued assignment | PASS |
| Launch managed worker | PASS |
| Persist completion | PASS |
| Retrieve artifact through IPC | PASS |
| Activate emergency stop | PASS |

The resulting task record contained:

```json
{
  "id": "20b65614-f181-4c80-b83c-6a8400aad350",
  "request_key": "demo",
  "objective": "fixture only",
  "state": "completed"
}
```

The resulting artifact explicitly identified the execution as a simulation.

**:chatgpt-content-reference{index="8"}**

This provides evidence of automatic background execution across an actual process boundary.

---

## 14. Cumulative Experimental Evidence

| Release | Experiment | Recorded passing tests |
|---|---|---:|
| R014 | Initial durable kernel | 5 |
| R015 | Durable kernel v2 | 10 |
| R016 | Governance kernel | 13 |
| R017 | Local IPC integration | 7 |
| R018 | Execution Supervisor | 8 |
| R019 | Unified controller | 6 |
| **Total historical test cases** | | **49** |

Only the six new tests and the IPC demonstration were executed during R019. The total represents cumulative historical evidence, including earlier prototype versions, rather than a fresh regression run or 49 independently qualified production requirements.

---

## 15. Updated Repository Structure

```text
ambios-r019/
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
    │
    ├── FE-004/
    │   └── v2/
    │
    └── FE-005/
        ├── governance.py
        ├── test_governance.py
        ├── capability-contract.schema.json
        │
        ├── v2/
        │   └── control.py
        │
        ├── v3/
        │   ├── supervisor.py
        │   └── worker.py
        │
        └── v4/
            ├── README.md
            ├── unified.py
            ├── test_unified.py
            ├── results.txt
            └── ipc-demo.txt
```

The ZIP archive was also checked for integrity and passed.

---

## 16. Running AMBIOS v0.6

Extract the updated package on Ubuntu.

```bash
cd ambios-r019/experiments/FE-005/v4
```

### Run automated tests

```bash
python3 -m unittest -v
```

### Terminal 1 — Start the unified daemon

Use a fresh private directory.

```bash
python3 unified.py serve /tmp/ambios-r019-private
```

### Terminal 2 — Delegate an assignment

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"submit","key":"demo-001","objective":"Simulate repository investigation"}'
```

Unlike the previous controller experiment, manual worker claiming is no longer necessary.

### Inspect assignments

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"tasks"}'
```

### Inspect execution health

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"health"}'
```

### Retrieve a deliverable

Replace `TASK_ID` with the returned identifier.

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"artifacts","task":"TASK_ID"}'
```

### Cancel an assignment

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"cancel","task":"TASK_ID"}'
```

### Emergency stop

```bash
python3 unified.py request /tmp/ambios-r019-private \
  '{"op":"stop"}'
```

The emergency stop persists for that experimental database.

No API keys, external Python dependencies or model downloads are required.

---

## 17. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | ⚪ Pending |
| FE-003 | Native agent harness | 🔵 Upcoming |
| FE-004 | Durable Task Kernel | 🟢 Prototype tested |
| FE-005 | Governance and isolation | 🟡 Partial integration |
| FE-006 | Voice pipeline | ⚪ Pending |
| FE-007 | Independent lifecycles | 🟡 CLI lifecycle demonstrated |
| FE-008 | Workforce effectiveness | ⚪ Pending |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial evidence |
| FE-015 | Emergency stop | 🟡 Integrated trusted-worker prototype |
| FE-016 | Context isolation | ⚪ Pending |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 18. Architecture Invariant Qualification

| Architectural invariant | Evidence |
|---|---|
| AMBIOS owns canonical task state | Demonstrated |
| Durable task acceptance | Demonstrated |
| Model-independent control plane | Demonstrated |
| Runtime-independent task identity | Demonstrated for fixtures |
| Client lifecycle independent of execution | Demonstrated |
| Automatic background execution | Demonstrated |
| Bounded worker execution | Demonstrated |
| Persistent emergency authorization | Demonstrated |
| Managed worker cancellation | Demonstrated |
| Deterministic capability authorization | Demonstrated separately |
| General governed execution | Pending |
| Independent OS enforcement | Pending |
| Resource-aware workstation coexistence | Pending |
| Evidence-backed intelligent deliverables | Pending |
| Ambient voice accessibility | Pending |

---

## 19. Limitations, Blockers & Provisional Decisions

### Outstanding engineering blockers

| Limitation | Required resolution |
|---|---|
| Same-UID controller trust | Stronger application and human authentication |
| General capability gateway incomplete | Consolidate governance and worker authorization |
| No independent OS containment | Qualify Bubblewrap or alternative |
| Synchronous IPC dispatcher | Prevent slow clients from delaying scheduling |
| Single concurrent worker | Resource-aware parallel execution |
| No durable worker pre-dispatch record | Complete action journal |
| Parent crash may leave workers alive | Supervisor-death containment |
| Heartbeat behavior not
