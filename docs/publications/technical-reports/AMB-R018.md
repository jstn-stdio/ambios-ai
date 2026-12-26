---
source_id: "AMB-R018"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-056-bbb211f8-293b-4589-8f29-435d6f6be8a5.md"
release_id: "R018"
---

# AMBIOS AI — AMB-R018
## Execution Supervisor, Worker Isolation & Process Lifecycle

| Metadata | Status |
|---|---|
| Research ID | `AMB-R018` |
| Previous phase | Authenticated Daemon IPC |
| Current phase | Worker supervision and execution |
| Project version | Foundation v0.5 |
| Experiments | FE-005 / FE-015 |
| New automated tests | **8/8 passed** |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Process supervision | Implemented for trusted workers |
| OS-level isolation | Blocked |
| Production qualification | Pending |

---

# 01. Updated Project Package

**:chatgpt-content-reference{index="1"}**

This release preserves the previous project foundation and introduces actual operating-system worker processes, execution supervision, resource restrictions, timeout enforcement and process termination.

| Deliverable | File |
|---|---|
| Execution Supervisor | :chatgpt-content-reference{index="2"} |
| Deterministic Worker | :chatgpt-content-reference{index="3"} |
| Automated Test Suite | :chatgpt-content-reference{index="4"} |
| Actual Test Results | :chatgpt-content-reference{index="5"} |
| Isolation Qualification | :chatgpt-content-reference{index="6"} |
| Experiment Documentation | :chatgpt-content-reference{index="7"} |

---

# 02. Architectural Significance

Until now, AMBIOS primarily managed the **logical lifecycle of work**.

This phase introduces management of the **physical processes performing that work**.

| Subsystem | Fundamental responsibility |
|---|---|
| Durable Task Kernel | What work exists? |
| Governance Kernel | What operations are permitted? |
| Execution Supervisor | Which processes perform the work? |
| Resource Manager | How many resources may they consume? |
| Verification Engine | Was the objective actually satisfied? |
| Attention Manager | When should the human be notified? |

The Execution Supervisor is particularly important to the original AMBIOS vision: allowing an AI workforce to operate in the background while the human continues using the workstation.

An agent should not simply be an uncontrolled subprocess launched by a language model.

---

# 03. Target Execution Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    UI[Desktop / Voice / CLI]

    HUMAN --> UI
    UI --> IPC[Authenticated IPC]

    subgraph CONTROL[AMBIOS Control Plane]
        DTK[Durable Task Kernel]
        GOV[Governance Kernel]
        SUP[Execution Supervisor]
        RM[Resource Manager]
        VERIFY[Verification Engine]
    end

    IPC --> DTK
    DTK --> GOV
    GOV --> SUP
    RM --> SUP

    subgraph EXECUTION[Execution Environments]
        W1[Research Worker]
        W2[Engineering Worker]
        W3[Reviewer Worker]
    end

    SUP --> W1
    SUP --> W2
    SUP --> W3

    W1 --> VERIFY
    W2 --> VERIFY
    W3 --> VERIFY

    VERIFY --> DTK
    DTK --> UI
```

The target architecture supports multiple independent workers. The current experiment implements one trusted worker at a time and connects directly to the existing Durable Task Kernel. Integration with the R017 IPC controller remains pending.

---

# 04. Implementation Progress

| Capability | Status |
|---|---|
| Independent OS worker process | Implemented |
| Worker-to-attempt association | Implemented |
| Random execution-session token | Implemented |
| Private stdin/stdout communication | Implemented |
| Fixed worker executable | Implemented |
| Restricted inherited environment | Implemented |
| Worker admission control | Implemented |
| Monotonic execution timeout | Implemented |
| CPU-time restriction | Implemented |
| Virtual address-space restriction | Implemented |
| File descriptor restriction | Implemented |
| Core dump prevention | Implemented |
| Process-group termination | Implemented |
| Direct child termination confirmation | Tested |
| Worker failure detection | Tested |
| Task cancellation integration | Tested |
| Emergency worker termination | Tested |
| Synthetic completion validation | Tested |
| Bubblewrap isolation | Blocked |
| Authenticated worker identity | Pending |
| Durable supervisor state | Pending |
| Daemon IPC integration | Pending |
| Real autonomous agent execution | Pending |

---

# 05. Execution Supervisor

The supervisor establishes an explicit lifecycle for managed worker processes.

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Admitted
    Requested --> Rejected

    Admitted --> Starting
    Starting --> Running
    Starting --> Failed

    Running --> Validating
    Running --> TimedOut
    Running --> Cancelling
    Running --> Failed

    Validating --> Completed
    Validating --> Failed

    TimedOut --> Terminated
    Cancelling --> Terminated

    Completed --> [*]
    Failed --> [*]
    Terminated --> [*]
    Rejected --> [*]
```

This represents the conceptual process lifecycle. The prototype does not persist every process state independently.

## Implemented supervisor interfaces

| Method | Responsibility |
|---|---|
| `start()` | Claim an assignment and launch a fixed worker |
| `poll()` | Monitor execution and validate completion |
| `terminate()` | Terminate the worker process group and reap the direct child |
| `cancel()` | Cancel an assignment and terminate its active worker |
| `stop()` | Block new launches and cancel active workers |
| `fail()` | Persist execution failure |
| `sandbox_probe()` | Report isolation availability without enabling unqualified execution |

The supervisor is independent of any language model or agent framework.

---

# 06. Worker Execution Sessions

A worker is associated with a specific task attempt.

```mermaid
flowchart TD
    TASK[Durable Assignment]
    ATTEMPT[Execution Attempt]
    SESSION[Random Session Token]
    PROCESS[Managed OS Process]
    RESULT[Worker Result]
    VALIDATE[Supervisor Validation]

    TASK --> ATTEMPT
    ATTEMPT --> SESSION
    SESSION --> PROCESS
    PROCESS --> RESULT
    RESULT --> VALIDATE
    VALIDATE --> TASK
```

| Session property | Purpose |
|---|---|
| Task identifier | Associates execution with the human objective |
| Attempt identifier | Distinguishes execution attempts |
| Session token | Correlates the worker response with its launch |
| Process identifier | Tracks the actual OS process |
| Execution deadline | Bounds worker execution time |
| Result payload | Carries the fixed synthetic completion result |

The token is generated using Python's cryptographically secure `secrets` module.

It is currently a correlation mechanism, not a complete worker authentication system.

---

# 07. Worker Communication Protocol

The experiment uses private subprocess pipes rather than exposing administrative daemon operations to the worker.

```mermaid
sequenceDiagram
    participant K as Task Kernel
    participant S as Supervisor
    participant W as Worker Process

    S->>K: Claim assignment
    K-->>S: Task and attempt identifiers
    S->>W: Launch fixed executable
    S->>W: Send session and fixture mode
    W->>W: Execute deterministic fixture
    W-->>S: Return structured result
    S->>S: Validate session and result
    S->>K: Persist simulation completion
```

### Illustrative worker request

```json
{
  "session": "<random-session-token>",
  "mode": "normal"
}
```

### Worker response

```json
{
  "session": "<random-session-token>",
  "kind": "simulation",
  "content": "Fixed worker fixture; no research performed."
}
```

The human's natural-language objective is deliberately not passed to the worker.

This prevents objective text from becoming an executable command in the current experiment.

---

# 08. Execution Admission Control

AMBIOS should not launch workers simply because an agent requests additional capacity.

```mermaid
flowchart TD
    REQUEST[Execution Request]
    STOP{Supervisor Stopped?}
    MODE{Supported Execution Mode?}
    CAPACITY{Worker Capacity Available?}
    TASK{Queued Assignment Available?}
    LAUNCH[Launch Managed Worker]
    DENY[Reject Request]

    REQUEST --> STOP
    STOP -->|Yes| DENY
    STOP -->|No| MODE
    MODE -->|No| DENY
    MODE -->|Yes| CAPACITY
    CAPACITY -->|No| DENY
    CAPACITY -->|Yes| TASK
    TASK -->|Yes| LAUNCH
    TASK -->|No| IDLE[Remain Idle]
```

## Current experimental admission policy

| Constraint | Initial implementation |
|---|---|
| Concurrent workers | 1 |
| Supported execution modes | Fixed normal and slow fixtures |
| Arbitrary shell commands | Not exposed |
| Arbitrary executable selection | Not exposed |
| Default execution timeout | 3 seconds |
| Maximum configurable timeout | 30 seconds |
| Execution attempt lease | 60 seconds |
| External runtime execution | Disabled |
| Unqualified sandbox execution | Disabled |

These limits are intentionally conservative and do not represent the intended production capacity.

---

# 09. Resource Management Foundation

Resource management is particularly relevant to the AMBIOS workstation configuration.

| Hardware | Available configuration |
|---|---|
| CPU | AMD Ryzen 7 5700X |
| Threads | 16 |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| RAM | 16 GB DDR4 |
| Primary platform | Ubuntu 24.04 LTS |

The current worker applies Linux process resource limits using Python's standard-library `resource` module.

| Resource | Experimental limit |
|---|---:|
| CPU execution time | 2 seconds |
| Virtual address space | 128 MiB |
| Open file descriptors | 32 |
| Core dump size | 0 |
| Default elapsed execution time | 3 seconds |
| Concurrent managed workers | 1 |

### Enforcement distinctions

| Mechanism | What it controls |
|---|---|
| `RLIMIT_CPU` | CPU time consumed by the worker |
| `RLIMIT_AS` | Virtual address-space allocation |
| `RLIMIT_NOFILE` | Number of open file descriptors |
| `RLIMIT_CORE` | Core dump size |
| Supervisor deadline | Elapsed execution time |
| Admission controller | Number of managed workers |

The address-space restriction is not equivalent to a measured physical RAM limit. These limits also do not provide complete resource containment across arbitrary descendant processes.

---

# 10. Future Workstation Resource Profiles

The following profiles remain proposed for later qualification.

| Profile | CPU allocation | Memory budget | Intended workload |
|---|---:|---:|---|
| Micro | 0.25 core | 128 MiB | Deterministic utility |
| Research | 0.5 core | 512 MiB | Repository inspection |
| General | 1 core | 1 GiB | General agent execution |
| Engineering | 2 cores | 2 GiB | Development tasks |
| Browser | 2 cores | 2 GiB | Independent browser |
| Build | 4 cores | 4 GiB | Compilation and testing |

These are not implemented resource profiles.

Future qualification should investigate cgroups v2, CPU scheduling, memory pressure, GPU residency and actual foreground workload performance.

The objective is not merely to prevent AMBIOS from crashing the workstation. It is to ensure that AMBIOS remains useful without unnecessarily interfering with the human.

---

# 11. Process Cancellation

The previous implementation could invalidate an execution attempt logically.

The current experiment can additionally terminate an actual managed worker process.

```mermaid
sequenceDiagram
    participant H as Human Controller
    participant S as Supervisor
    participant K as Task Kernel
    participant W as Worker

    H->>S: Cancel assignment
    S->>K: Persist cancellation
    K-->>S: Attempt invalidated
    S->>W: Terminate process group
    S->>S: Wait for direct child exit
    S-->>H: Return cancellation state
```

| Cancellation capability | Status |
|---|---|
| Persist cancelled assignment | Implemented |
| Invalidate active attempt | Implemented |
| Signal worker process group | Implemented |
| Wait for direct child termination | Implemented |
| Prevent cancelled task completion | Existing kernel protection |
| Confirm arbitrary descendant termination | Pending |
| Revoke network access | Pending |
| Revoke external credentials | Pending |
| Reconcile external effects | Pending |

The current implementation uses `SIGKILL` for deterministic fixture termination. A production supervisor should evaluate graceful shutdown, escalation and bounded cleanup.

---

# 12. Emergency Circuit Breaker

The supervisor introduces a process-level complement to the previous authorization-level emergency latch.

```mermaid
flowchart LR
    STOP[Emergency Stop]
    BLOCK[Block New Worker Launches]
    CANCEL[Cancel Active Assignments]
    KILL[Terminate Managed Workers]
    CONFIRM[Reap Direct Child Processes]

    STOP --> BLOCK
    BLOCK --> CANCEL
    CANCEL --> KILL
    KILL --> CONFIRM
```

| Emergency layer | Current evidence |
|---|---|
| Persistent authorization stop | R017 tested |
| Supervisor launch prevention | R018 tested |
| Active worker cancellation | R018 tested |
| Direct child termination | R018 tested |
| Unified durable emergency operation | Pending |
| Network isolation | Pending |
| Credential revocation | Pending |
| Independent descendant containment | Pending |

The R017 persistent stop and R018 supervisor stop are not yet connected.

The R018 stop is in memory and affects active managed workers. Queued assignments remain persisted.

---

# 13. Execution Failure Classification

The supervisor now distinguishes several actual execution outcomes.

| Failure category | Current handling |
|---|---|
| Invalid execution mode | Reject before launch |
| Worker capacity exhausted | Reject additional launch |
| Process creation failure | Record task failure |
| Execution deadline exceeded | Terminate and record failure |
| Unexpected worker exit | Record failure |
| Invalid worker result | Reject completion |
| Human cancellation | Cancel task and terminate worker |
| Emergency stop | Block new launches and cancel active workers |
| Unavailable sandbox | Keep sandbox execution disabled |

Future autonomous workers will require more sophisticated recovery policies.

```mermaid
flowchart TD
    FAILURE[Execution Failure]
    EFFECTS{Possible External Effects?}

    FAILURE --> EFFECTS

    EFFECTS -->|No| SAFE[Evaluate Safe Retry]
    EFFECTS -->|Yes or Unknown| RECONCILE[Reconcile Outcome]

    SAFE --> RETRY[Bounded Retry]
    SAFE --> FAILED[Record Failure]

    RECONCILE --> CONFIRMED[Confirm Outcome]
    RECONCILE --> HUMAN[Request Intervention]
```

Automatic retry and external outcome reconciliation are not implemented in this experiment.

---

# 14. Bubblewrap Qualification

**Candidate:** `AMB-C045`

Repository: [containers/bubblewrap](https://github.com/containers/bubblewrap?utm_source=chatgpt.com)

Bubblewrap remains the leading Linux isolation candidate.

### Actual environment result

```text
BLOCKED: Bubblewrap unavailable in build environment;
no sandbox executed.
```

| Isolation requirement | Qualification |
|---|---|
| User namespace | Pending |
| Mount namespace | Pending |
| PID namespace | Pending |
| Network namespace | Pending |
| Read-only repository input | Pending |
| Scoped writable output | Pending |
| Synthetic home directory | Pending |
| Host credential exclusion | Pending |
| Host socket exclusion | Pending |
| Seccomp filtering | Pending |
| Independent resource containment | Pending |

**Process supervision is not equivalent to process isolation.**

The implemented worker runs as a trusted local process. It is not prevented from accessing the filesystem or network by an independent OS security boundary.

The sandbox availability probe therefore keeps sandbox execution disabled even if Bubblewrap is subsequently installed, until qualification is performed.

---

# 15. Execution Assurance Levels

| Level | Definition | AMBIOS status |
|---|---|---|
| A0 | Unmanaged execution | Not intended |
| A1 | Cooperatively managed runtime | Trusted fixture demonstrated |
| A2 | Mediated capability execution | Synthetic policy demonstrated separately |
| A3 | Independently restricted OS process | Pending |
| A4 | Qualified stronger isolation environment | Pending |

The previous governance experiments provide evidence for mediated synthetic operations. R018 provides evidence for trusted process supervision.

Neither establishes that an untrusted autonomous agent is safely contained.

---

# 16. Actual Automated Test Results

The new suite executes actual subprocesses and uses temporary SQLite databases.

| Test | Verification | Result |
|---|---|---|
| `test_admission` | Reject additional workers beyond capacity | PASS |
| `test_cancel` | Cancel assignment and terminate direct child | PASS |
| `test_complete` | Execute fixed worker and persist completion | PASS |
| `test_invalid_mode` | Reject unsupported execution modes | PASS |
| `test_no_sandbox_claim` | Prevent unqualified sandbox execution | PASS |
| `test_stop` | Terminate active worker and block new launches | PASS |
| `test_timeout` | Terminate worker exceeding deadline | PASS |
| `test_worker_death` | Detect unexpected worker termination | PASS |

Actual execution output:

```text
test_admission ... ok
test_cancel ... ok
test_complete ... ok
test_invalid_mode ... ok
test_no_sandbox_claim ... ok
test_stop ... ok
test_timeout ... ok
test_worker_death ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.736s

OK
```

| Metric | Measured result |
|---|---:|
| Tests executed | 8 |
| Tests passed | 8 |
| Tests failed | 0 |
| Execution duration | 0.736 seconds |
| External Python dependencies | 0 |
| API expenditure | $0 |

**:chatgpt-content-reference{index="8"}**

---

# 17. Cumulative Experimental Evidence

| Release | Experiment | Recorded passing tests |
|---|---|---:|
| R015 | Durable Task Kernel v2 | 10 |
| R016 | Governance Kernel | 13 |
| R017 | Daemon IPC integration | 7 |
| R018 | Execution Supervisor | 8 |
| **Total** | | **38** |

The 38 tests represent cumulative historical evidence. Only the eight new supervisor tests were executed during this phase; this is not a fresh combined regression result.

---

# 18. Updated Repository Structure

```text
ambios-r018/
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
    │       ├── kernel.py
    │       ├── ambiosd.py
    │       ├── ambiosctl.py
    │       └── test_kernel.py
    │
    └── FE-005/
        ├── governance.py
        ├── test_governance.py
        ├── capability-contract.schema.json
        │
        ├── v2/
        │   ├── control.py
        │   ├── test_control.py
        │   └── results.txt
        │
        └── v3/
            ├── README.md
            ├── supervisor.py
            ├── worker.py
            ├── test_supervisor.py
            ├── results.txt
            └── isolation-results.txt
```

The historical experiments remain preserved to maintain traceability.

---

# 19. Running the Experiment

Extract the updated package on Ubuntu.

```bash
cd ambios-r018/experiments/FE-005/v3
```

Run the automated test suite:

```bash
python3 -m unittest -v
```

## Programmatic demonstration

```python
import time

from supervisor import Supervisor, Kernel

kernel = Kernel("ambios-worker-demo.db")
supervisor = Supervisor(kernel)

try:
    task = kernel.submit(
        "worker-demo-001",
        "Investigate repository architecture"
    )

    supervisor.start()

    while task in supervisor.jobs:
        supervisor.poll()
        time.sleep(0.05)

    print(kernel.status(task))

finally:
    supervisor.stop()
    kernel.close()
```

Expected task state:

```text
completed
```

The completion represents a successfully executed deterministic worker fixture, not an actual repository investigation.

---

# 20. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | ⚪ Pending |
| FE-003 | Native agent ha
