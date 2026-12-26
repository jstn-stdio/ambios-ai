---
source_id: "AMB-R029"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-045-bbb21e22-740f-49c3-b09f-0c5557ec3c7a.md"
release_id: "R029"
---

# AMBIOS AI — AMB-R029
## Extended Reliability, Independent Verification & Runtime Qualification

| Metadata | Status |
|---|---|
| Research ID | `AMB-R029` |
| Previous phase | Responsive Control Plane |
| Current phase | Reliability & Verification |
| Project version | Foundation v0.16 |
| Primary experiments | FE-014 / FE-017 / FE-018 |
| New automated tests | **4/4 passed** |
| Separate verification process | Implemented |
| Parent-death protection | Preliminary implementation |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release strengthens the execution architecture by separating repository inspection from its subsequent verification and introducing preliminary worker lifecycle protection.

| Deliverable | File |
|---|---|
| Qualified execution controller | :chatgpt-content-reference{index="1"} |
| Updated execution supervisor | :chatgpt-content-reference{index="2"} |
| Qualification tests | :chatgpt-content-reference{index="3"} |
| Actual passing test results | :chatgpt-content-reference{index="4"} |
| Initial failure evidence | :chatgpt-content-reference{index="5"} |
| Regression runner v2 | :chatgpt-content-reference{index="6"} |
| Qualification documentation | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

The ZIP archive passed its integrity check. Previous experimental implementations remain preserved.

---

## 02. Architectural Significance

R028 introduced a managed repository worker, but that worker was also responsible for verifying its own findings.

This creates a trust problem for the future AMBIOS workforce.

An agent should not be able to produce an arbitrary deliverable, declare that deliverable correct and independently mark its assignment complete.

R029 establishes a preliminary separation between execution, verification and acceptance.

| Responsibility | Owner |
|---|---|
| Assignment authority | Human Director |
| Resource authorization | Capability Gateway |
| Evidence acquisition | Research Worker |
| Candidate deliverable | Research Worker |
| Evidence reinspection | Separate Verification Worker |
| Result comparison | Trusted Controller |
| Final completion authority | Durable Task Kernel |
| Cancellation authority | Human-controlled runtime |

**Agents produce candidate results. AMBIOS retains final completion authority.**

This distinction becomes increasingly important when actual language models and external agent runtimes are introduced.

---

## 03. Updated Execution Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    IPC[Local Control Interface]

    HUMAN --> IPC

    subgraph CONTROL[AMBIOS Control Plane]
        GOV[Capability Gateway]
        DTK[Durable Task Kernel]
        SUP[Execution Supervisor]
        STOP[Emergency Circuit Breaker]
        ACCEPT[Acceptance Gate]
    end

    IPC --> GOV
    IPC --> STOP
    GOV --> SUP
    STOP --> SUP

    subgraph EXECUTION[Managed Execution Plane]
        R[Research Worker]
        V[Verification Worker]
    end

    SUP --> R
    SUP --> V

    SOURCE[Authorized Repository Files]

    SOURCE --> R
    SOURCE --> V

    R --> CANDIDATE[Candidate Result]
    V --> CHECK[Verification Result]

    CANDIDATE --> ACCEPT
    CHECK --> ACCEPT

    ACCEPT --> DTK
    DTK --> DB[(SQLite Artifact Store)]
```

Both workers execute outside the controller.

They operate sequentially against the same authorized file manifest and use the same deterministic inspection implementation.

This establishes **process-separated verification**, not independent semantic reasoning.

---

## 04. Implementation Progress

| Capability | R028 | R029 |
|---|---|---|
| Managed repository execution | Implemented | Retained |
| Task-bound capability contracts | Implemented | Retained |
| Research worker | Implemented | Retained |
| Separate verification worker | Pending | Implemented |
| Controller-side result comparison | Limited | Implemented |
| Mismatched evidence rejection | Limited | Tested |
| Cancellation during verification | Pending | Tested |
| Parent-death signal | Pending | Implemented |
| Parent identity validation | Pending | Tested |
| Shared execution deadline | Single worker | Research and verification |
| Regression suite deadlines | Pending | Implemented |
| Immutable evidence snapshot | Pending | Pending |
| Actual daemon-crash recovery | Pending | Pending |
| Priority IPC | Pending | Pending |
| Independent OS sandbox | Blocked | Blocked |

---

## 05. Workforce Separation of Responsibilities

The following separation should eventually apply to every AMBIOS specialist.

| Role | Responsibility | Completion authority |
|---|---|---|
| Chief of Staff | Coordinate assignments | No |
| Researcher | Acquire and interpret evidence | No |
| Engineer | Produce implementation | No |
| Reviewer | Assess deliverables | No |
| Verification Engine | Evaluate acceptance conditions | Conditional |
| Governance Kernel | Enforce authority | Can deny |
| Durable Task Kernel | Commit validated completion | Yes |
| Human Director | Authorize, intervene and cancel | Ultimate authority within system boundaries |

The role hierarchy must not become a permission hierarchy in which an agent can grant itself additional access.

R029 implements a narrow deterministic equivalent of the Researcher–Verifier separation.

---

## 06. Two-Stage Execution Pipeline

```mermaid
sequenceDiagram
    participant H as Human Director
    participant C as Controller
    participant K as Durable Kernel
    participant R as Research Worker
    participant V as Verification Worker

    H->>C: Submit governed assignment
    C->>K: Persist assignment and contract
    C->>R: Launch authorized inspection

    R->>R: Read scoped source files
    R->>R: Generate evidence inventory
    R-->>C: Candidate result

    C->>V: Launch separate verification

    V->>V: Reinspect authorized source files
    V-->>C: Verification result

    C->>C: Compare both results

    alt Results match and attempt remains active
        C->>K: Persist artifact and completion
    else Results differ
        C->>K: Record failure
    else Assignment cancelled
        C->>V: Terminate worker
        C->>K: Reject completion
    end
```

The second process does not receive the candidate findings as its expected answer. It independently computes its own deterministic inspection result.

The controller then compares the two outputs.

---

## 07. Verification Acceptance Policy

### Implemented acceptance conditions

| Condition | Required |
|---|---|
| Research worker exits successfully | Yes |
| Verification worker exits successfully | Yes |
| Results remain within output limits | Yes |
| Both results can be parsed | Yes |
| Candidate and verification results match | Yes |
| Expected artifact kind | Yes |
| Authorized file coverage | Yes |
| Execution attempt remains active | Yes |
| Emergency latch remains inactive | Yes |
| Shared execution deadline remains valid | Yes |

```mermaid
flowchart TD
    R[Research Result]
    V[Verification Result]
    MATCH{Results Match?}
    SCOPE{Authorized Coverage?}
    ACTIVE{Attempt Active?}
    STOP{Emergency Stop?}
    ACCEPT[Persist Artifact]
    REJECT[Reject Completion]

    R --> MATCH
    V --> MATCH

    MATCH -->|Yes| SCOPE
    MATCH -->|No| REJECT

    SCOPE -->|Yes| ACTIVE
    SCOPE -->|No| REJECT

    ACTIVE -->|Yes| STOP
    ACTIVE -->|No| REJECT

    STOP -->|No| ACCEPT
    STOP -->|Yes| REJECT
```

### Verification limitations

Both workers use the same inspection implementation. Consequently, a defect in the inspection rules could produce matching but incorrect findings.

Process separation reduces reliance on a single worker result, but it does not establish that the report is semantically correct.

---

## 08. AMBIOS Verification Assurance Model

The existing verification hierarchy remains applicable.

| Level | Verification type | Current status |
|---|---|---|
| V0 | Structural validation | Partial |
| V1 | Deterministic validation | Implemented |
| V2 | Functional validation | Limited |
| V3 | Environment validation | Pending |
| V4 | Evidence verification | Preliminary |
| V5 | Independent semantic review | Pending |
| V6 | Human acceptance | Pending integration |

R029 strengthens deterministic verification and evidence consistency.

It does not qualify AMBIOS for V5 independent semantic review.

---

## 09. Worker Lifecycle Protection

A significant unresolved problem in R028 was the possibility that a worker could survive an unexpected daemon termination.

R029 introduces Linux parent-death signaling using:

```python
PR_SET_PDEATHSIG = 1
```

The trusted worker configures the kernel to deliver `SIGKILL` when its parent terminates and checks that its current parent matches the expected controller process.

### Implemented protection

```python
def parent_guard(parent):
    libc = ctypes.CDLL(None, use_errno=True)

    if (
        libc.prctl(1, signal.SIGKILL, 0, 0, 0) != 0
        or os.getppid() != parent
    ):
        raise RuntimeError("parent guard unavailable")
```

| Protection | Status |
|---|---|
| Configure Linux parent-death signal | Implemented |
| Validate expected parent PID | Implemented |
| Reject incorrect parent | Tested |
| Actual daemon death during inspection | Not tested |
| Actual daemon death during verification | Not tested |
| Arbitrary descendant termination | Not qualified |
| Independent cgroup containment | Pending |
| Windows equivalent | Pending |
| macOS equivalent | Pending |

The protection is installed after Python module initialization. Therefore, an initial startup window remains.

**Parent-death containment is partially implemented, not fully qualified.**

---

## 10. Shared Execution Budget

Research and verification now operate within one shared execution deadline.

| Resource | Experimental limit |
|---|---:|
| Concurrent managed workers | 1 |
| Sequential execution stages | 2 |
| Combined wall-clock deadline | 10 seconds |
| CPU time limit per worker | 5 seconds |
| Address-space limit per worker | 256 MiB |
| Output limit per worker | 128 KiB |
| Attempt lease | 60 seconds |
| External inference calls | 0 |
| Arbitrary command execution | Disabled |

```mermaid
flowchart LR
    START[Assignment Dispatch]
    R[Research Stage]
    V[Verification Stage]
    END[Acceptance]

    START --> R --> V --> END

    BUDGET[Shared 10-second Deadline]
    BUDGET -.-> R
    BUDGET -.-> V
```

The verification stage does not receive a fresh ten-second allowance.

This prevents a simple two-stage workflow from automatically doubling the permitted execution duration.

These limits remain experimental configuration values rather than measured optimal settings.

---

## 11. Cancellation During Verification

Cancellation must apply to the entire assignment lifecycle, including the period after the researcher has finished.

### Actual tested scenario

```mermaid
sequenceDiagram
    participant R as Research Worker
    participant C as Controller
    participant V as Verification Worker
    participant H as Human Director

    R-->>C: Candidate result
    C->>V: Begin verification

    H->>C: Cancel assignment
    C->>C: Invalidate assignment authority
    C->>V: Terminate managed process
    C->>C: Discard candidate result
```

| Requirement | Result |
|---|---|
| Research stage completes | PASS |
| Verification process launched | PASS |
| Assignment cancelled | PASS |
| Direct verification process exited | PASS |
| In-memory candidate discarded | PASS |

This strengthens the original AMBIOS circuit-breaker architecture by extending cancellation beyond the initial execution stage.

---

## 12. Evidence Consistency vs. Immutable Snapshots

R029 still reads the live authorized repository.

```mermaid
flowchart LR
    LIVE[Live Repository]
    R[Research Worker]
    V[Verification Worker]
    MATCH[Result Comparison]

    LIVE --> R
    LIVE --> V
    R --> MATCH
    V --> MATCH
```

This can detect differences between independently computed results, but it cannot guarantee that both workers observed a single immutable repository state.

For example, a file could change and later return to its original contents between inspections.

### Required future architecture

```mermaid
flowchart TB
    REPO[Authorized Repository]
    BROKER[Evidence Acquisition Broker]
    SNAPSHOT[Immutable Evidence Snapshot]
    MANIFEST[Content Hash Manifest]

    REPO --> BROKER
    BROKER --> SNAPSHOT
    SNAPSHOT --> MANIFEST

    SNAPSHOT --> R[Research Worker]
    SNAPSHOT --> V[Verification Worker]

    R --> ACCEPT[Acceptance Gate]
    V --> ACCEPT
    MANIFEST --> ACCEPT
```

| Evidence property | Status |
|---|---|
| Explicit authorized file manifest | Implemented |
| Content hashing | Implemented |
| Source line references | Implemented |
| Separate reinspection | Implemented |
| Result consistency comparison | Implemented |
| Immutable snapshot | Pending |
| Snapshot retention policy | Pending |
| Repository commit binding | Pending |
| Independent semantic verification | Pending |

Snapshot-based evidence acquisition remains a priority before allowing more complex model-driven repository investigations.

---

## 13. Regression Runner v2

The previous regression runner could exceed the available execution window without providing clear per-suite timeout handling.

R029 introduces explicit suite deadlines.

```bash
#!/bin/sh

cd "$(dirname "$0")/../../.." || exit 1

status=0

for suite in \
    experiments/FE-017 \
    experiments/FE-017/repository \
    experiments/FE-017/governed \
    experiments/FE-012
do
    echo "=== $suite ==="

    timeout -k 5s 90s \
        python3 -m unittest discover \
        -s "$suite" -v || status=1
done

exit "$status"
```

| Feature | Status |
|---|---|
| Separate Python process per suite | Implemented |
| Per-suite execution deadline | 90 seconds |
| Forced termination grace period | 5 seconds |
| Continue after suite failure | Implemented |
| Aggregate failure exit code | Implemented |
| Complete detached-process cleanup | Not guaranteed |
| Machine-readable regression report | Pending |
| Full execution of new runner | Pending |

The runner requires GNU `timeout`, normally available on Ubuntu.

It has been prepared but was not executed during this phase.

---

## 14. Actual Implementation Failure & Resolution

The initial R029 test execution encountered a real implementation defect.

```text
ModuleNotFoundError: No module named 'responsive'
```

The managed worker was launched using Python's isolated mode:

```bash
python3 -I qualified.py
```

Isolated mode prevented the new worker from resolving its neighboring implementation module through the normal script-directory import behavior.

### Resolution

The trusted implementation directory was explicitly added to the worker's module search path.

```python
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent)
)
```

| Execution | Passed | Failed |
|---|---:|---:|
| Initial execution | 1 | 3 |
| Corrected execution | 4 | 0 |

Both execution records are preserved in the package.

This correction assumes that the AMBIOS implementation directory is trusted and protected from unauthorized modification. Production packaging will require stronger code-integrity controls.

---

## 15. Actual Automated Test Results

All four new qualification tests passed after the correction.

| Test | Verification | Result |
|---|---|---|
| `test_match` | Matching research and verification results produce an artifact | PASS |
| `test_mismatch` | Altered candidate findings are rejected | PASS |
| `test_cancel_verifier` | Cancellation terminates verification and discards candidate | PASS |
| `test_parent_guard_wrong_parent` | Worker rejects incorrect expected parent | PASS |

Actual execution output:

```text
test_cancel_verifier ... ok
test_match ... ok
test_mismatch ... ok
test_parent_guard_wrong_parent ... ok

----------------------------------------------------------------------
Ran 4 tests in 19.886s

OK
```

:chatgpt-content-reference{index="10"}

| Metric | Actual result |
|---|---:|
| Final test executions | 4 |
| Passed | 4 |
| Failed | 0 |
| Test duration | 19.886 seconds |
| Separate worker subprocesses | Executed |
| SQLite artifact persistence | Executed |
| Actual daemon crash injection | Not executed |
| Actual LLM inference | Not executed |
| API expenditure | $0 |

The test-suite duration is not a measurement of emergency termination latency or repository inspection performance.

---

## 16. Extended Reliability Qualification Matrix

| Fault scenario | Expected behavior | R029 status |
|---|---|---|
| Matching worker results | Accept deliverable | 🟢 Tested |
| Mismatched worker results | Reject deliverable | 🟢 Tested |
| Cancellation during verification | Terminate worker | 🟢 Tested |
| Incorrect parent identity | Reject worker startup | 🟢 Tested |
| Daemon exits before dispatch | Recover assignment | 🟡 Historical partial evidence |
| Daemon exits after dispatch | Contain abandoned worker | 🟡 Implemented protection; untested crash |
| Worker exceeds deadline | Terminate worker | 🟡 Historical partial evidence |
| Worker returns oversized output | Reject result | 🟡 Existing controls |
| Source changes during investigation | Reject inconsistent result | 🟡 Partial |
| Stale attempt returns result | Reject completion | 🟡 Historical evidence |
| IPC client stalls | Preserve responsiveness | ⚪ Pending |
| Crash during artifact transaction | Preserve atomicity | ⚪ Pending retest |
| Emergency stop during verification | Terminate worker | ⚪ Pending direct test |
| Restart after emergency stop | Remain stopped | 🟡 Historical evidence |
| Detached descendants survive termination | Contain descendants | ⚪ Pending |

The complete reliability qualification gate remains open.

---

## 17. Running the R029 Runtime

Extract the package on Ubuntu.

### Start the verification-enabled daemon

```bash
cd ambios-r029

python3 experiments/FE-017/governed/qualified.py \
    serve /tmp/ambios-r029-private
```

Use a fresh private runtime directory.

### Check daemon health

```bash
python3 experiments/FE-017/governed/qualified.py \
    request /tmp/ambios-r029-private \
    '{"op":"health"}'
```

### Submit a governed repository assignment

Replace the root with your actual extracted project directory.

```bash
python3 experiments/FE-017/governed/qualified.py \
    request /tmp/ambios-r029-private \
    '{
        "op": "submit_repository",
        "key": "verified-research-001",
        "objective": "Inspect selected AMBIOS source files",
        "contract": {
            "version": 1,
            "capability": "repository.inspect",
            "root": "/absolute/path/to/ambios-r029",
            "files": [
                "experiments/FE-017/runtime.py",
                "experiments/FE-004/v2/kernel.py"
            ],
            "authorize_read": true,
            "transfer": "none"
        }
    }'
```

### Retrieve accepted artifacts

```bash
python3 experiments/FE-017/governed/qualified.py \
    request /tmp/ambios-r029-private \
    '{"op":"artifacts","task":"TASK_ID"}'
```

### Execute qualification tests

```bash
python3 -m unittest discover \
    -s experiments/FE-017/governed \
    -p test_qualified.py \
    -v
```

### Execute the prepared regression runner

```bash
sh experiments/FE-017/governed/regress-v2.sh
```

The direct controller and worker execution paths were tested. The complete new R029 daemon IPC path was not separately exercised.

---

## 18. Updated Repository Structure

```text
ambios-r029/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── docs/
└── experiments/
    ├── FE-001/
    ├── FE-002/
    ├──
