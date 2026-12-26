---
source_id: "AMB-R028"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-046-bbb21c18-d65d-403e-ae4f-d3162469bd19.md"
release_id: "R028"
---

# AMBIOS AI — AMB-R028
## Responsive Control Plane, Managed Execution & Reliability Hardening

| Metadata | Status |
|---|---|
| Research ID | `AMB-R028` |
| Previous phase | Unified Capability Governance |
| Current phase | Responsive Execution Architecture |
| Project version | Foundation v0.15 |
| Primary experiments | FE-014 / FE-015 / FE-017 |
| New automated tests | **3/3 passed** |
| Control and execution separation | Implemented |
| Repository daemon IPC | Tested |
| Previous voice IPC regression | Passed on retest |
| Evidence level | E3 — Executed prototype |
| Independent OS isolation | Blocked |
| Crash recovery qualification | Partial |
| External API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="6"}**

This release addresses one of the most significant architectural problems discovered during R027: repository execution blocking the AMBIOS control plane.

| Deliverable | File |
|---|---|
| Responsive execution controller | :chatgpt-content-reference{index="7"} |
| Integration tests | :chatgpt-content-reference{index="8"} |
| Actual test results | :chatgpt-content-reference{index="9"} |
| Regression runner | :chatgpt-content-reference{index="10"} |
| Partial regression results | :chatgpt-content-reference{index="11"} |
| Updated project documentation | :chatgpt-content-reference{index="12"} |
| Updated roadmap | :chatgpt-content-reference{index="13"} |
| Security boundaries | :chatgpt-content-reference{index="14"} |

The ZIP archive passed its integrity check. Previous experimental implementations remain preserved.

---

## 02. Architectural Significance

AMBIOS is intended to operate alongside the human rather than require their continuous attention.

Imagine you are speaking into your microphone while developing software, browsing the internet or performing another unrelated task.

You delegate a repository investigation to AMBIOS. While the investigation is running, you should still be able to communicate with AMBIOS, inspect its progress, cancel the assignment or activate its emergency controls.

That requires separating two fundamental responsibilities.

| Control plane | Execution plane |
|---|---|
| Receive human instructions | Perform assigned work |
| Manage permissions | Acquire authorized evidence |
| Persist assignments | Execute specialist operations |
| Report canonical status | Produce results |
| Process cancellation | Respond to termination |
| Enforce emergency controls | Operate within granted authority |
| Accept or reject results | Submit candidate deliverables |

**The workforce must never become the owner of its own authority or the availability of human controls.**

---

## 03. Previous Architecture vs. R028

### R027 — Synchronous execution

```mermaid
flowchart LR
    H[Human] --> IPC[IPC Controller]
    IPC --> GOV[Governance]
    GOV --> READ[Repository Inspection]
    READ --> VERIFY[Verification]
    VERIFY --> DB[(SQLite)]

    STOP[Emergency Stop] --> WAIT[Wait for Controller]
    WAIT --> IPC

    style WAIT fill:#991b1b,color:#fff
```

The controller performed repository inspection directly. An ongoing filesystem operation could delay subsequent human requests.

### R028 — Managed execution

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph PRESENCE[Ambient Presence]
        VOICE[Voice Interface]
        HUD[Desktop HUD]
        CLI[CLI]
    end

    HUMAN --> PRESENCE
    PRESENCE --> IPC

    subgraph CONTROL[Control Plane]
        IPC[IPC Controller]
        GOV[Capability Gateway]
        DTK[Durable Task Kernel]
        STOP[Emergency Control]
        SUP[Worker Supervisor]
    end

    IPC --> GOV
    IPC --> DTK
    IPC --> STOP
    GOV --> SUP
    STOP --> SUP

    subgraph EXECUTION[Execution Plane]
        WORKER[Repository Subprocess]
        READ[Scoped Evidence Acquisition]
        VERIFY[Evidence Reinspection]
        RESULT[Bounded Result File]

        WORKER --> READ
        READ --> VERIFY
        VERIFY --> RESULT
    end

    SUP --> WORKER
    RESULT --> ACCEPT[Controller Acceptance Gate]
    ACCEPT --> DTK
    DTK --> DB[(SQLite)]
```

Repository inspection and evidence reinspection now execute outside the controller process.

The controller can continue servicing IPC requests while the trusted repository subprocess is running. However, the IPC server itself remains synchronous and has not yet qualified as a fully responsive priority-control system.

---

## 04. Implementation Progress

| Capability | R027 | R028 |
|---|---|---|
| Task-bound contracts | Implemented | Retained |
| Repository inspection | Controller process | Separate subprocess |
| Evidence reinspection | Controller process | Separate subprocess |
| Durable action journal | Dispatched | Prepared and dispatched |
| Worker supervision | Not applicable | Implemented |
| Worker execution deadline | None | Implemented |
| Worker output limit | Application-level | OS file-size limit added |
| Active worker cancellation | Unavailable | Tested |
| Emergency worker termination | Unavailable | Tested |
| Real repository daemon IPC | Untested | Tested |
| Startup readiness handshake | Socket existence | Health request in tests |
| Voice IPC regression | Failed previously | Passed on retest |
| Parent-crash cleanup | Pending | Pending |
| Independent result verification | Limited | Requires improvement |
| OS sandbox | Blocked | Blocked |
| Priority IPC | Pending | Pending |

---

## 05. Managed Execution Supervisor

The new `Responsive` controller extends the existing governed repository runtime.

It retains the original task-bound authorization mechanism while delegating actual repository inspection to a fixed, trusted Python subprocess.

### Experimental configuration

| Parameter | Configuration |
|---|---:|
| Concurrent repository workers | 1 |
| Worker wall-clock deadline | 10 seconds |
| Worker CPU time limit | 5 seconds |
| Worker address-space limit | 256 MiB |
| Maximum worker output | 128 KiB |
| Execution attempt lease | 60 seconds |
| Process termination wait | Up to 2 seconds |
| Automatic external inference | Disabled |
| Arbitrary command execution | Disabled |
| Repository modification | Disabled |

These are configured experimental limits, not measured production requirements.

### Worker lifecycle

```mermaid
stateDiagram-v2
    [*] --> Prepared
    Prepared --> Dispatched
    Dispatched --> Running
    Running --> ResultAvailable
    Running --> Cancelled
    Running --> DeadlineExceeded
    Running --> WorkerFailed

    ResultAvailable --> AcceptanceCheck
    AcceptanceCheck --> Confirmed
    AcceptanceCheck --> Rejected

    Cancelled --> OutcomeUnknown
    DeadlineExceeded --> Failed
    WorkerFailed --> Failed

    Confirmed --> [*]
    Rejected --> [*]
    Failed --> [*]
    OutcomeUnknown --> [*]
```

The controller records preparation before launching the subprocess. Successful results are accepted only while the corresponding execution attempt remains authorized.

---

## 06. Durable Action Preparation

One of the important improvements in R028 is recording an action before starting the worker.

```mermaid
sequenceDiagram
    participant D as Controller
    participant K as Durable Task Kernel
    participant G as Capability Gateway
    participant W as Repository Worker

    D->>K: Claim queued assignment
    D->>G: Validate task-bound contract
    G-->>D: Authorized resource manifest
    D->>K: Persist prepared action
    D->>W: Launch trusted subprocess
    D->>K: Record dispatched action

    Note over D,W: Controller continues servicing requests

    W->>W: Inspect authorized files
    W->>W: Reinspect evidence
    W-->>D: Structured result
    D->>G: Revalidate active attempt
    D->>K: Atomically persist accepted artifact
```

### Durable action state

| State | Meaning |
|---|---|
| `prepared` | Action recorded before process launch |
| `dispatched` | Worker launched |
| `confirmed` | Result accepted and persisted |
| `failed` | Execution or acceptance failed |
| `outcome_unknown` | Interrupted operation without accepted completion |

Recording preparation reduces the gap between durable intent and process execution.

It does not eliminate every crash window. Process launch and SQLite transactions cannot currently be committed as one atomic operation.

---

## 07. Bounded Worker Result Channel

An execution worker must not be able to overwhelm the controller simply by producing excessive output.

R028 uses a temporary result file rather than an unbounded in-memory output buffer.

```mermaid
flowchart TD
    WORKER[Trusted Worker]
    LIMIT[OS File Size Limit]
    FILE[Temporary Result File]
    READ[Bounded Controller Read]
    PARSE[JSON Parser]
    COVERAGE[Manifest Coverage Check]
    FENCE[Active Attempt Check]
    COMMIT[Artifact Persistence]

    WORKER --> LIMIT
    LIMIT --> FILE
    FILE --> READ
    READ --> PARSE
    PARSE --> COVERAGE
    COVERAGE --> FENCE
    FENCE --> COMMIT
```

| Protection | Implementation |
|---|---|
| Output file-size limit | `RLIMIT_FSIZE` |
| Worker CPU limit | `RLIMIT_CPU` |
| Worker memory limit | `RLIMIT_AS` |
| Bounded result read | 128 KiB plus overflow detection |
| Non-success process exit | Rejected |
| Invalid JSON | Rejected |
| Incorrect artifact kind | Rejected |
| Incorrect file coverage | Rejected |
| Inactive execution attempt | Rejected |

The resource limits are applied by the trusted worker itself. They are not equivalent to externally enforced cgroup or sandbox restrictions.

---

## 08. Result Acceptance & Verification Boundary

R028 moves both repository inspection and its deterministic reinspection into the worker.

This prevents the controller from blocking on a second filesystem inspection.

However, it introduces an important trust trade-off.

| Verification property | Status |
|---|---|
| Worker reinspects actual evidence | Implemented |
| Controller checks artifact kind | Implemented |
| Controller checks authorized file coverage | Implemented |
| Controller checks active execution attempt | Implemented |
| Controller checks emergency authorization | Implemented |
| Controller independently rereads source | No |
| Independent evidence verifier | Pending |
| Cryptographic worker identity | Pending |
| Semantic finding verification | Pending |

The controller currently trusts the fixed repository worker's evidence-verification result.

This is acceptable only within the narrow trusted-process experiment. An arbitrary or compromised worker could potentially fabricate evidence that passes the controller's limited structural checks.

### Target verification architecture

```mermaid
flowchart LR
    SOURCE[Authorized Source Snapshot]
    WORKER[Research Worker]
    VERIFIER[Independent Verifier]
    ACCEPT[Acceptance Gate]
    DB[(Durable Artifact Store)]

    SOURCE --> WORKER
    SOURCE --> VERIFIER
    WORKER --> ACCEPT
    VERIFIER --> ACCEPT
    ACCEPT --> DB
```

Independent verification must be restored without reintroducing blocking filesystem operations into the control plane.

---

## 09. Active Assignment Cancellation

R028 introduces actual termination of the managed repository subprocess.

```mermaid
sequenceDiagram
    participant H as Human
    participant C as Controller
    participant K as Task Kernel
    participant W as Repository Worker

    H->>C: Cancel assignment
    C->>K: Invalidate active assignment
    C->>W: Terminate managed process group
    W-->>C: Process exited
    C->>K: Record interrupted action
    C-->>H: Cancellation result
```

### Actual test evidence

| Requirement | Result |
|---|---|
| Start managed repository worker | PASS |
| Cancel assignment after dispatch | PASS |
| Confirm direct worker exited | PASS |
| Prevent artifact acceptance | PASS |

This is stronger than merely setting a task's state to `cancelled`.

Nevertheless, arbitrary descendant termination, parent-death containment and interruption of every possible kernel-level operation remain unqualified.

---

## 10. Emergency Circuit Breaker

The original AMBIOS circuit-breaker concept remains central to the expanded workforce architecture.

### Target control hierarchy

| Control level | Intended scope |
|---|---|
| Interrupt speech | Stop current audio response |
| Cancel assignment | Stop one delegated task |
| Revoke capability | Remove a specific permission |
| Stop specialist | Terminate one agent runtime |
| Pause workforce | Prevent new execution |
| Emergency stop | Revoke operational authority globally |
| Disconnect device | Remove remote device access |

### R028 emergency implementation

```mermaid
flowchart TD
    STOP[Emergency Stop]
    LATCH[Persist Emergency Latch]
    CANCEL[Cancel Outstanding Assignments]
    KILL[Terminate Managed Worker]
    BLOCK[Block New Scheduling]
    STATE[Stopped State]

    STOP --> LATCH
    LATCH --> CANCEL
    CANCEL --> KILL
    KILL --> BLOCK
    BLOCK --> STATE
```

| Emergency behavior | Status |
|---|---|
| Persistent emergency latch | Retained |
| Block subsequent scheduling | Implemented |
| Terminate managed repository worker | Tested |
| Confirm direct process exit | Tested |
| Reject subsequent assignment submission | Inherited |
| Cancel queued assignments on stopped startup | Implemented |
| Revoke remote provider access | Pending |
| Revoke external credentials | Pending |
| Interrupt arbitrary network operations | Pending |
| Guaranteed priority control channel | Pending |

The emergency operation still performs multiple steps rather than one crash-atomic transaction.

---

## 11. Daemon Readiness & Previous Regression

R027 exposed a voice-to-daemon regression:

```text
FileNotFoundError: [Errno 2] No such file or directory
```

The existing integration test waited for the Unix socket path to appear before attempting to submit a voice-originated assignment.

Socket existence alone does not establish that a daemon is operational.

### Updated readiness procedure

```mermaid
flowchart TD
    START[Launch Daemon]
    PROCESS{Process Alive?}
    HEALTH[Attempt Health Request]
    READY{Successful Response?}
    RETRY[Bounded Retry]
    CLIENT[Enable Client Operations]
    FAIL[Report Startup Failure]

    START --> PROCESS
    PROCESS -->|Yes| HEALTH
    PROCESS -->|No| FAIL
    HEALTH --> READY
    READY -->|Yes| CLIENT
    READY -->|No| RETRY
    RETRY --> PROCESS
```

The integration test now checks process liveness and requires a successful health response before proceeding.

| Verification | Result |
|---|---|
| Original voice integration test rerun | PASS |
| Updated readiness procedure | Implemented |
| Updated voice integration test | PASS |
| Actual R028 repository daemon startup | PASS |
| Definitive original failure root cause | Not established |
| Production client reconnection logic | Pending |

The previous failure did not recur during the completed retests. It would be inaccurate to claim that its root cause has been conclusively resolved.

---

## 12. Crash Recovery Architecture

Durability requires distinguishing task recovery from execution recovery.

A persisted assignment may survive a daemon crash while its subprocess continues running independently.

```mermaid
flowchart TD
    CRASH[Unexpected Daemon Exit]
    DB[(Durable State)]
    WORKER[Possibly Surviving Worker]

    CRASH --> DB
    CRASH --> WORKER

    DB --> RESTART[Restart Controller]
    RESTART --> RECONCILE[Reconcile Interrupted Actions]

    RECONCILE --> KNOWN[Known Completed]
    RECONCILE --> SAFE[Safe to Retry]
    RECONCILE --> UNKNOWN[Outcome Unknown]

    UNKNOWN --> INTERVENTION[Reconciliation or Human Intervention]
```

### Recovery qualification

| Failure scenario | Status |
|---|---|
| Accepted assignment persisted | Historical evidence |
| Expired attempt recovery | Historical evidence |
| Prepared action identified after restart | Inherited implementation |
| Dispatched action marked outcome unknown | Inherited implementation |
| Persistent emergency latch | Historical evidence |
| Outstanding tasks cancelled on stopped startup | Implemented |
| Daemon killed during repository execution | Not tested |
| Orphan worker detected and terminated | Pending |
| Crash during final artifact transaction | Not retested |
| Crash between process launch and dispatch journal | Pending |
| Duplicate execution after restart | Not qualified |

The current recovery mechanism is suitable only for limited read-only experiments. It must not be generalized to operations involving payments, external messages, deployments or other irreversible side effects.

---

## 13. Execution Isolation Technology Selection

Moving work into a separate subprocess improves lifecycle management, but a subprocess alone is not a security boundary.

| Candidate ID | Technology | Intended responsibility | Status |
|---|---|---|---|
| AMB-C045 | Bubblewrap | Linux namespace isolation | Leading candidate |
| AMB-C063 | Podman | Rootless container execution | Alternative |
| AMB-C074 | Landlock | Filesystem access restrictions | Evaluate |
| AMB-C064 | nsjail | Process and namespace restrictions | Evaluate |
| AMB-C173 | systemd | Worker lifecycle and resource control | High priority |
| AMB-C041 | gVisor | Stronger workload isolation | Deferred |
| AMB-C042 | Firecracker | MicroVM execution | Deferred |
| AMB-C066 | QEMU | Virtualized execution | Deferred |

### Candidate references

| Technology | Repository |
|---|---|
| Bubblewrap | [containers/bubblewrap](https://github.com/containers/bubblewrap?utm_source=chatgpt.com) |
| Podman | [containers/podman](https://github.com/containers/podman?utm_source=chatgpt.com) |
| nsjail | [google/nsjail](https://github.com/google/nsjail?utm_source=chatgpt.com) |
| systemd | [systemd/systemd](https://github.com/systemd/systemd?utm_source=chatgpt.com) |
| gVisor | [google/gvisor](https://github.com/google/gvisor?utm_source=chatgpt.com) |
| Firecracker | [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker?utm_source=chatgpt.com) |

No new comparative source audit or sandbox benchmark was completed during R028.

Bubblewrap remains unavailable in the current execution environment.

---

## 14. Execution Assurance Classification

| Level | Classification | AMBIOS status |
|---|---|---|
| A0 | Unmanaged execution | Not intended |
| A1 | Cooperative execution | Available |
| A2 | Mediated execution | Partial prototype |
| A3 | Independently restricted execution | Pending |
| A4 | Adversarially tested isolation | Pending |

R028 improves the lifecycle management of the trusted A2-style repository execution path.

It does not qualify the worker as A3 or A4.

### Security boundary status

| Boundary | Enforcement |
|---|---|
| Task-bound file manifest | Application-level |
| Directory-relative source access | Application-level |
| Symlink restrictions | File-opening controls |
| Worker output size | OS resource limit |
| Worker CPU time | OS resource limit |
| Worker address space | OS resource limit |
| Host filesystem isolation | Not qualified |
| Network isolation | Not qualified |
| Host credential isolation | Not qualified |
| Separate process identity | Not implemented |
| Parent-death termination | Not implemented |

Untrusted external agents, arbitrary terminal commands and general computer-use execution must remain disabled.

---

## 15. Actual Automated Test Results

All three new R028 tests passed during the standalone test execution.

| Test | Verification | Result |
|---|---|---|
| `test_cancel` | Terminate managed worker and prevent artifact acceptance | PASS |
| `test_ipc` | Submit actual repository assignment through daemon IPC and retrieve artifact | PASS |
| `test_stop` | Terminate managed worker through emergency stop | PASS |

Actual execution output:

```text
test_cancel ... ok
test_ipc ... ok
test_stop ... ok

----------------------------------------------------------------------
Ran 3 tests in 9.56
