---
source_id: "AMB-R053"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-020-bbb21cd2-304a-42f6-8d7a-9c83be947f9d.md"
release_id: "R053"
---

# AMBIOS AI — AMB-R053
## Inference Resource Scheduler & Human Workstation Coexistence

| Metadata | Status |
|---|---|
| Release ID | `AMB-R053` |
| Previous release | R052 |
| Development phase | Phase II — Intelligence & Autonomy |
| Resource admission controller | 🟢 Implemented |
| Priority-based inference queue | 🟢 Tested |
| Single-generation reservation | 🟢 Tested |
| Workstation operating modes | 🟢 Implemented |
| Linux memory telemetry | 🟢 Tested |
| Emergency admission fence | 🟢 Tested |
| Fresh automated tests | **10/10 passed** |
| Canonical runtime integration | 🟡 Pending |
| Physical workstation qualification | 🟡 Pending |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

R053 addresses a defining requirement of AMBIOS: **your AI workforce should operate alongside you, not compete with you for control of your computer.**

This release introduces a deterministic resource admission subsystem that can prioritize, defer, reserve and reject inference requests according to available memory and human-selected operating modes.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete accumulated R052 implementation alongside the new resource scheduler.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Resource admission controller | :chatgpt-content-reference{index="3"} |
| Automated tests | :chatgpt-content-reference{index="4"} |
| Actual test results | :chatgpt-content-reference{index="5"} |
| Scheduler documentation | :chatgpt-content-reference{index="6"} |
| Updated roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

---

# 02. Core Mental Model — The Human Comes First

Imagine that you are playing a game, programming, editing a video or generating content with ComfyUI while speaking to AMBIOS through your microphone.

Without resource scheduling, multiple specialists could initiate inference simultaneously, exhausting memory and interfering with your primary activity.

AMBIOS needs to manage computational resources in much the same way that an operating system manages competing processes.

| Without resource scheduling | With the intended AMBIOS scheduler |
|---|---|
| Agents request inference independently | Centralized admission |
| Competing model requests | Prioritized requests |
| Uncontrolled concurrency | Bounded concurrency |
| Potential memory exhaustion | Memory admission checks |
| Background work competes with conversation | Conversation receives higher priority |
| Gaming and inference compete for GPU | GPU requests can be deferred |
| Cancellation may release resources prematurely | Reservations remain until release |
| New work continues after stop | Admission fence rejects new work |

The right-hand column describes the intended integrated behavior. R053 implements the standalone admission policy, not yet system-wide enforcement.

---

# 03. Target Resource Scheduler Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph WORKLOADS[AMBIOS Workloads]
        VOICE[Voice Interaction]
        CHAT[Conversation]
        COS[Chief of Staff]
        SPEC[Background Specialists]
        REVIEW[Quality Reviewer]
    end

    HUMAN --> VOICE
    HUMAN --> CHAT

    VOICE --> QUEUE
    CHAT --> QUEUE
    COS --> QUEUE
    SPEC --> QUEUE
    REVIEW --> QUEUE

    subgraph SCHEDULER[Resource Scheduler]
        QUEUE[Priority Queue]
        ADMISSION[Admission Controller]
        RESERVE[Resource Reservation]
        MODE[Operating Mode]
        RAM[Memory Telemetry]
        STOP[Emergency Admission Fence]

        QUEUE --> ADMISSION
        MODE --> ADMISSION
        RAM --> ADMISSION
        STOP --> ADMISSION
        ADMISSION --> RESERVE
    end

    RESERVE --> SUP[Future Integrated Supervisor]
    SUP --> PROVIDER[Local Intelligence Provider]
    PROVIDER --> GPU[GPU or CPU]

    SUP -->|Confirmed release| RESERVE
```

### Architectural responsibilities

| Layer | Responsibility |
|---|---|
| Workforce | Request intelligence |
| Scheduler | Decide when requests may proceed |
| Governance | Decide whether operations are authorized |
| Supervisor | Manage execution and termination |
| Provider | Perform actual inference |
| Operating system | Enforce available resource boundaries |

Resource admission does not grant operational permissions.

---

# 04. Inference Request Schema

R053 introduces an immutable request representation.

```python
@dataclass(frozen=True)
class Request:
    id: str
    kind: str
    ram_mib: int
    gpu: bool
    deadline: float
    sequence: int
```

| Field | Responsibility |
|---|---|
| `id` | Unique request identity |
| `kind` | Workload priority classification |
| `ram_mib` | Estimated incremental RAM requirement |
| `gpu` | Whether GPU resources are requested |
| `deadline` | Monotonic expiration deadline |
| `sequence` | FIFO ordering within equal priorities |

The request deliberately excludes executable commands, credentials, filesystem permissions and model prompts.

It represents a request for computational resources, not authority to perform an action.

### Validation boundaries

| Parameter | Accepted range |
|---|---|
| Pending requests | Maximum 64 |
| Active reservations | Maximum 1 |
| Requested RAM | 1–65,536 MiB |
| Request lifetime | 1–300 seconds |
| GPU requirement | Strict boolean |
| Workload type | Defined enumeration |
| Request identity | Generated UUID |

---

# 05. Priority-Based Inference Queue

The scheduler implements deterministic priority ordering.

| Priority | Workload | Example |
|---|---|---|
| P0 | Voice | Human initiates spoken interaction |
| P1 | Chat | Human requests a conversational response |
| P2 | Foreground | Human explicitly awaits an assignment |
| P3 | Background | Specialist performs discretionary work |

Emergency stop remains outside the inference queue.

```mermaid
flowchart LR
    V[Voice P0] --> Q[Priority Queue]
    C[Chat P1] --> Q
    F[Foreground P2] --> Q
    B[Background P3] --> Q

    Q --> A{Eligible?}
    A -->|Yes| R[Reserve]
    A -->|No| D[Defer]

    D --> Q
    R --> E[Future Execution Adapter]
```

### Scheduling behavior

| Situation | Implemented decision |
|---|---|
| Voice and background requests waiting | Voice considered first |
| Equal-priority requests | FIFO ordering |
| Active reservation exists | No additional admission |
| High-priority request lacks resources | Consider another eligible request |
| Request deadline expires | Remove pending request |
| Emergency stop activated | Clear pending queue and reject new requests |

This is non-preemptive scheduling. An incoming voice request does not automatically interrupt an already running background inference operation.

---

# 06. Human Workstation Operating Modes

The resource scheduler supports five manually selectable operating modes.

| Mode | Intended activity | Implemented admission policy |
|---|---|---|
| `balanced` | Everyday workstation use | Admit eligible requests |
| `focus` | Programming and productivity | Defer background requests |
| `gaming` | GPU-intensive gaming | Defer GPU requests |
| `creative` | Rendering and ComfyUI | Defer GPU requests |
| `idle` | Unattended workstation | Admit eligible requests |

### Example: Gaming mode

```mermaid
flowchart TD
    MODE[Gaming Mode]

    MODE --> REQUEST{Inference Request}
    REQUEST --> GPU{Requires GPU?}

    GPU -->|Yes| DEFER[Keep Pending]
    GPU -->|No| RAM{RAM Available?}

    RAM -->|Yes| ADMIT[Reserve Resources]
    RAM -->|No| DEFER
```

For example, a future CPU-based conversational model could remain eligible while GPU-based specialist inference is deferred.

However, R053 does not automatically migrate models between CPU and GPU, unload models or detect running games.

---

# 07. Resource Admission Controller

Before admitting a request, the scheduler checks available system memory.

### Implemented admission formula

```text
Available RAM >= Estimated Request RAM + Reserved Headroom
```

The initial reserved headroom is:

```text
2,048 MiB
```

### Illustrative admission scenarios

| Available RAM | Request estimate | Required headroom | Decision |
|---:|---:|---:|---|
| 8,192 MiB | 2,048 MiB | 2,048 MiB | Admit |
| 4,096 MiB | 2,048 MiB | 2,048 MiB | Admit |
| 3,072 MiB | 2,048 MiB | 2,048 MiB | Defer |
| 2,048 MiB | 1,024 MiB | 2,048 MiB | Defer |
| Unknown | Any | 2,048 MiB | Defer |

These examples illustrate the implemented policy, not actual model memory consumption.

The headroom is a provisional engineering default that must be adjusted using physical workstation measurements.

---

## 08. Linux Memory Telemetry

R053 reads Linux memory availability from:

```text
/proc/meminfo
```

Specifically:

```text
MemAvailable
```

This avoids introducing additional monitoring dependencies.

| Telemetry source | Status |
|---|---|
| Available system RAM | 🟢 Implemented |
| CPU utilization | ⚪ Pending |
| CPU temperature | ⚪ Pending |
| AMD GPU utilization | ⚪ Pending |
| Available VRAM | ⚪ Pending |
| GPU temperature | ⚪ Pending |
| Swap pressure | ⚪ Pending |
| cgroups memory limits | ⚪ Pending |
| Active application detection | ⚪ Pending |

If memory telemetry is unavailable or invalid, the scheduler does not admit a request.

Host-level `MemAvailable` may differ from the actual memory available to a container or restricted process. It is an admission signal, not a hard resource guarantee.

---

# 09. Target Hardware Resource Strategy

For your existing workstation:

| Component | Configuration |
|---|---|
| CPU | AMD Ryzen 7 5700X |
| CPU cores / threads | 8 / 16 |
| GPU | AMD RX 6700 XT |
| VRAM | 12 GB |
| System RAM | 16 GB |
| Operating system | Ubuntu 24.04 LTS |
| External inference budget | $0 |

The initial strategy remains a single resident inference model shared by multiple logical specialists.

```mermaid
flowchart TB
    COS[Chief of Staff]
    RESEARCH[Research Specialist]
    ENGINEER[Engineering Specialist]
    REVIEW[Quality Reviewer]

    COS --> SCHED[Shared Scheduler]
    RESEARCH --> SCHED
    ENGINEER --> SCHED
    REVIEW --> SCHED

    SCHED --> MODEL[Single Resident Model]
    MODEL --> GPU[RX 6700 XT]
```

### Proposed resource allocation

| Resource | Initial policy |
|---|---|
| Resident language models | 1 |
| Active inference reservation | 1 |
| Logical specialists | Multiple |
| Initial model class | 3–4B Q4 |
| Secondary model experiment | 7–8B Q4 |
| RAM headroom | 2 GiB provisional |
| GPU allocation | Requires future VRAM admission |
| Cloud fallback | Disabled |

A logical workforce does not require a separate loaded model for every specialist.

---

# 10. Reservation Lifecycle

A significant scheduling requirement is avoiding premature release of resources.

A request that has expired or been cancelled does not necessarily mean its underlying provider has stopped computing.

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Reserved: Admission successful
    Pending --> Expired: Deadline reached
    Pending --> Cancelled: Operator cancellation
    Pending --> Cancelled: Emergency stop

    Reserved --> Overdue: Deadline reached
    Reserved --> Released: Explicit release
    Overdue --> Released: Explicit release

    Expired --> [*]
    Cancelled --> [*]
    Released --> [*]
```

### Implemented lifecycle rules

| Event | Behavior |
|---|---|
| Submit request | Add to pending queue |
| Admit request | Create active reservation |
| Cancel pending request | Remove from queue |
| Pending deadline expires | Remove expired request |
| Active deadline expires | Mark detectable as overdue |
| Active request overdue | Keep reservation occupied |
| Explicit release | Free active reservation |
| Invalid release identity | Reject |

The scheduler deliberately does not release an overdue active reservation automatically.

A future execution supervisor must confirm termination before releasing it.

---

# 11. Emergency Stop Admission Fence

The resource scheduler includes a deterministic stop mechanism.

```mermaid
flowchart TD
    HUMAN[Human Director]
    STOP[Emergency Stop]
    LATCH[Scheduler Stop Latch]
    CLEAR[Clear Pending Requests]
    ACTIVE[Return Active Reservation ID]
    SUP[Future Execution Supervisor]
    DENY[Reject New Requests]

    HUMAN --> STOP
    STOP --> LATCH

    LATCH --> CLEAR
    LATCH --> ACTIVE
    LATCH --> DENY

    ACTIVE --> SUP
```

| Operation | R053 behavior |
|---|---|
| New requests after stop | Rejected |
| Pending requests | Cleared |
| Active reservation | Remains occupied |
| Active reservation identity | Returned to caller |
| New admission | Disabled |
| Automatic reset | Not provided |
| Provider termination | Not implemented |

The scheduler stop latch is currently in-memory and separate from the canonical daemon's persistent emergency stop.

It is not yet an independently qualified system-wide circuit breaker.

---

# 12. Scheduler API

The subsystem exposes a narrow controller interface.

| Method | Responsibility |
|---|---|
| `submit()` | Register a resource request |
| `admit()` | Select and reserve an eligible request |
| `set_mode()` | Change workstation operating mode |
| `expire()` | Remove expired pending requests |
| `cancel()` | Cancel a pending request |
| `release()` | Release an active reservation |
| `overdue()` | Detect an expired active reservation |
| `stop()` | Disable admission and clear pending requests |

### Example usage

```python
from admission import Scheduler

scheduler = Scheduler()

scheduler.set_mode("balanced")

request_id = scheduler.submit(
    kind="background",
    ram_mib=2048,
    gpu=True,
    ttl=60,
)

reservation = scheduler.admit()

if reservation:
    print("Resource reservation accepted")

    # Future supervised inference execution.

    scheduler.release(reservation.id)
```

### Example: Deferring GPU work

```python
scheduler.set_mode("gaming")

request_id = scheduler.submit(
    kind="background",
    ram_mib=2048,
    gpu=True,
    ttl=120,
)

assert scheduler.admit() is None
```

No model inference or arbitrary program execution is performed by these examples.

---

# 13. Actual Automated Test Results

Ten new automated tests were executed successfully.

```text
test_active_deadline ... ok
test_cancel ............ ok
test_expiry ............ ok
test_memory ............ ok
test_modes ............. ok
test_priority .......... ok
test_stop .............. ok
test_telemetry ......... ok
test_unavailable ....... ok
test_validation ........ ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| SCH-T001 | Priority and FIFO ordering | PASS |
| SCH-T002 | Single active reservation | PASS |
| SCH-T003 | Gaming-mode GPU deferral | PASS |
| SCH-T004 | Insufficient-memory deferral | PASS |
| SCH-T005 | Pending request expiration | PASS |
| SCH-T006 | Overdue reservation remains occupied | PASS |
| SCH-T007 | Emergency admission fence | PASS |
| SCH-T008 | Pending request cancellation | PASS |
| SCH-T009 | Actual Linux memory telemetry | PASS |
| SCH-T010 | Invalid inputs and unavailable telemetry | PASS |

The table summarizes behaviors covered by the ten test methods; some methods cover multiple behaviors.

### Evidence distinction

| Qualification | Evidence |
|---|---|
| Scheduler policy | Actual unit tests |
| Linux memory reading | Actual environment |
| Memory-pressure scenarios | Synthetic telemetry |
| Request expiration | Synthetic monotonic clock |
| GPU resource management | Not executed |
| Actual model scheduling | Not executed |
| Physical desktop coexistence | Not executed |
| Provider termination | Not executed |
| Full project regression | Not rerun |

The reported test duration is not an inference or scheduler performance benchmark.

---

# 14. Implementation Coverage

| ID | Component | R053 status |
|---|---|---|
| SCH-001 | Inference request schema | 🟢 Implemented |
| SCH-002 | Priority queue | 🟢 Tested |
| SCH-003 | Resource admission controller | 🟢 Tested |
| SCH-004 | Single-generation concurrency policy | 🟢 Reservation tested |
| SCH-005 | Resource reservation accounting | 🟢 Implemented |
| SCH-006 | CPU and RAM telemetry | 🟡 RAM only |
| SCH-007 | AMD GPU telemetry | ⚪ Pending |
| SCH-008 | Manual operating modes | 🟢 Implemented |
| SCH-009 | Deferred request handling | 🟢 Tested |
| SCH-010 | Queue cancellation | 🟢 Tested |
| SCH-011 | Emergency admission fence | 🟢 Tested |
| SCH-012 | Inference deadline enforcement | 🟡 Detection only |
| SCH-013 | Model residency management | ⚪ Pending |
| SCH-014 | Starvation prevention | ⚪ Pending |
| SCH-015 | Desktop coexistence benchmark | ⚪ Hardware dependent |
| SCH-016 | Canonical runtime integration | ⚪ Pending |

---

# 15. Updated Repository Structure

```text
ambios-r053/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
│
├── services/
│   ├── core/
│   ├── desktop/
│   ├── voice/
│   ├── workforce/
│   ├── memory/
│   ├── isolation/
│   │
│   └── scheduler/                 # NEW
│       ├── admission.py
│       ├── test_admission.py
│       ├── results.txt
│       └── README.md
│
├── qualification/
│   ├── inference/
│   └── workstation/
│
├── experiments/
└── docs/
```

The canonical daemon, conversation provider, voice gateway and existing workforce execution paths remain unchanged.

---

## 16. Running the Scheduler Tests

Download :chatgpt-content-reference{index="1"} and extract the release.

```bash
unzip ambios-r053.zip

cd ambios-r053/services/scheduler

python3 -m unittest -v test_admission
```

To inspect actual Linux memory availability:

```bash
grep MemAvailable /proc/meminfo
```

No language model, GPU driver installation, additional Python dependency or paid API is required to run the scheduler tests.

---

# 17. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Python standard library | Avoid additional dependencies |
| In-memory priority queue | Small initial implementation |
| Maximum 64 pending requests | Bound queue growth |
| One active reservation | Conservative concurrency policy |
| 2 GiB RAM headroom | Provisional workstation protection threshold |
| Manual operating modes | Avoid premature application surveillance |
| Non-preemptive scheduling | Avoid unsafe interruption assumptions |
| Monotonic deadlines | Avoid wall-clock adjustment issues |
| Explicit reservation release | Avoid premature resource reuse |
| Starvation | Lower-priority requests may expire without execution |
| Memory estimates | Supplied by trusted caller, not independently measured |
| GPU telemetry | Not implemented |
| Hard resource enforcement | Not implemented |
| Queue persistence | Not implemented |
| Provider termination | Not implemented |
| Canonical integration | Existing inference paths bypass the scheduler |
| Installer version | Inherited from previous release; not updated or tested |
| Physical workstation | Not accessed |
| Full regression | Not rerun |
| GitHub repository changes | None |

I selected the priority hierarchy, queue capacity, memory headroom, operating modes and non-preemptive scheduling strategy without requesting individual approval.

**The most important remaining limitation is canonical integration.** Until the conversation gateway and specialist inference paths share this scheduler, AMBIOS cannot claim global inference concurrency control or actual workstation resource protection.

---

# Next Phase — AMB-R054
## Voice Intelligence & Ambient Conversational Interaction

R054 returns to the original experience that motivated AMBIOS: speaking to your AI workforce while doing something else.

The objective is to evolve the existing voice gateway from
