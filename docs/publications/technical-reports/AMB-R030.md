---
source_id: "AMB-R030"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-044-bbb2171b-91bb-4b2c-8510-130782118a9e.md"
release_id: "R030"
---

# AMBIOS AI — AMB-R030
## Immutable Evidence, Crash Containment & Security Qualification

| Metadata | Status |
|---|---|
| Research ID | `AMB-R030` |
| Previous phase | Separate Verification |
| Current phase | Evidence Integrity & Crash Containment |
| Project version | Foundation v0.17 |
| Primary experiments | FE-005 / FE-014 / FE-017 / FE-018 |
| New automated tests | **6/6 passed** |
| Kernel-enforced evidence immutability | Tested |
| Actual parent-process crash injection | Tested |
| Cross-process evidence sharing | Tested |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release introduces kernel-enforced immutable evidence storage and tests actual parent-process termination rather than relying exclusively on simulated failure conditions.

| Deliverable | File |
|---|---|
| Evidence snapshot broker | :chatgpt-content-reference{index="1"} |
| Automated qualification tests | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Experiment documentation | :chatgpt-content-reference{index="4"} |
| Isolation availability | :chatgpt-content-reference{index="5"} |
| Updated README | :chatgpt-content-reference{index="6"} |
| Updated roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

The ZIP archive passed its integrity check. All previous experimental implementations remain preserved.

---

## 02. Architectural Significance

R029 introduced separate research and verification subprocesses. However, both processes independently inspected a live repository.

This creates a potential consistency problem.

Imagine delegating a repository investigation to AMBIOS while you continue developing that same repository. Your source files may change before the assigned reviewer finishes.

The researcher and reviewer could consequently inspect different versions of the source code.

AMBIOS needs to distinguish between:

| Resource | Meaning |
|---|---|
| Live resource | Current state of the user's workspace |
| Captured evidence | Information acquired for a particular assignment |
| Sealed evidence | Captured information that cannot subsequently be modified through its descriptor |
| Candidate findings | Conclusions produced by an agent |
| Verified findings | Results satisfying defined acceptance conditions |
| Durable artifact | Accepted deliverable persisted by AMBIOS |

**An agent's conclusions should be associated with identifiable evidence, not merely the current state of a changing workspace.**

---

## 03. Previous Architecture vs. R030

### R029 — Live repository reinspection

```mermaid
flowchart LR
    REPO[Live Repository]
    R[Research Worker]
    V[Verification Worker]
    ACCEPT[Acceptance Gate]

    REPO --> R
    REPO --> V
    R --> ACCEPT
    V --> ACCEPT
```

Both workers access the live repository at different points during execution.

### R030 — Sealed evidence architecture

```mermaid
flowchart TB
    HUMAN[Human Authorization]
    MANIFEST[Authorized File Manifest]
    REPO[Live Repository]
    BROKER[Evidence Acquisition Broker]
    SNAPSHOT[Sealed Evidence Snapshot]
    HASH[SHA-256 Identity]
    RESEARCH[Research Process]
    VERIFY[Deterministic Verification]
    ACCEPT[Acceptance Gate]
    STORE[(Durable Artifact Store)]

    HUMAN --> MANIFEST
    MANIFEST --> BROKER
    REPO --> BROKER
    BROKER --> SNAPSHOT
    SNAPSHOT --> HASH
    SNAPSHOT --> RESEARCH
    SNAPSHOT --> VERIFY
    RESEARCH --> ACCEPT
    VERIFY --> ACCEPT
    HASH --> ACCEPT
    ACCEPT -.-> STORE
```

The sealed evidence mechanism and subprocess access have been tested independently. Integration with the existing durable daemon remains pending.

---

## 04. Implementation Progress

| Capability | R029 | R030 |
|---|---|---|
| Explicit source authorization | Implemented | Retained |
| Source content hashing | Implemented | Retained |
| Stable captured evidence | Pending | Implemented |
| Kernel-enforced snapshot sealing | Pending | Tested |
| Snapshot identity validation | Pending | Tested |
| Cross-process snapshot sharing | Pending | Tested |
| Deterministic result comparison | Implemented | Strengthened |
| Forged result rejection | Partial | Additional test passed |
| Parent-death signaling | Implemented | Actual process death tested |
| Durable snapshot persistence | Pending | Pending |
| Full daemon crash recovery | Pending | Pending |
| Independent OS sandbox | Blocked | Blocked |

---

## 05. Evidence Acquisition Broker

The Evidence Acquisition Broker is responsible for capturing explicitly authorized information before specialists begin their analysis.

### Implemented acquisition pipeline

```mermaid
flowchart TD
    REQUEST[Authorized Manifest]
    VALIDATE[Validate File Scope]
    READ[Scoped Source Reader]
    SERIALIZE[Serialize Evidence]
    MEMFD[Create Anonymous Memory File]
    SEAL[Apply Kernel Seals]
    HASH[Generate Snapshot Identity]
    HANDLE[Return Descriptor and Digest]

    REQUEST --> VALIDATE
    VALIDATE --> READ
    READ --> SERIALIZE
    SERIALIZE --> MEMFD
    MEMFD --> SEAL
    SEAL --> HASH
    HASH --> HANDLE
```

The prototype reuses the existing R026 repository reader, retaining its preliminary path-validation, file-type, symlink, hardlink and file-size restrictions.

### Experimental limits

| Resource | Configuration |
|---|---:|
| Maximum authorized files | 32 |
| Maximum source bytes per file | 64 KiB |
| Maximum aggregate source input | 2 MiB |
| Maximum serialized snapshot | 16 MiB |
| Snapshot storage | Anonymous memory-backed file |
| Snapshot identity | SHA-256 |
| Supported platform | Linux |
| External data transfer | Disabled |
| Repository execution | Disabled |

The larger serialized snapshot limit accommodates JSON encoding overhead.

---

## 06. Linux Memory File Sealing

Rather than relying exclusively on application-level conventions, R030 uses Linux `memfd_create()` and file seals.

### Implemented mechanism

```python
fd = os.memfd_create(
    "ambios-evidence",
    os.MFD_CLOEXEC | os.MFD_ALLOW_SEALING
)
```

After writing the captured evidence, the broker applies:

```python
SEALS = (
    fcntl.F_SEAL_WRITE
    | fcntl.F_SEAL_GROW
    | fcntl.F_SEAL_SHRINK
    | fcntl.F_SEAL_SEAL
)

fcntl.fcntl(fd, fcntl.F_ADD_SEALS, SEALS)
```

### Seal responsibilities

| Seal | Responsibility |
|---|---|
| `F_SEAL_WRITE` | Prevent modification of captured contents |
| `F_SEAL_GROW` | Prevent expansion |
| `F_SEAL_SHRINK` | Prevent truncation |
| `F_SEAL_SEAL` | Prevent subsequent changes to the seal configuration |

These restrictions are enforced by the Linux kernel rather than solely by the AMBIOS application.

Actual attempts to modify and truncate the sealed snapshot were rejected during testing.

This protects the snapshot's integrity. It does not independently restrict a worker's access to other host resources.

---

## 07. Evidence Identity & Provenance

Every captured snapshot receives a SHA-256 digest of its serialized representation.

```mermaid
flowchart LR
    SOURCE[Authorized Source Files]
    FILEHASH[Individual Source Hashes]
    SERIALIZED[Serialized Evidence]
    SNAPSHOT[Sealed Snapshot]
    DIGEST[Snapshot Digest]

    SOURCE --> FILEHASH
    SOURCE --> SERIALIZED
    FILEHASH --> SERIALIZED
    SERIALIZED --> SNAPSHOT
    SERIALIZED --> DIGEST
```

### Evidence identity hierarchy

| Identity | Responsibility | Status |
|---|---|---|
| Repository identifier | Identify project | Pending |
| Git commit identifier | Identify committed repository version | Pending |
| File path | Identify authorized resource | Implemented |
| File SHA-256 | Identify original observed file bytes | Implemented |
| Snapshot SHA-256 | Identify captured evidence representation | Implemented |
| Assignment identifier | Associate evidence with durable task | Pending integration |
| Attempt identifier | Associate evidence with execution attempt | Pending integration |
| Artifact identifier | Associate evidence with accepted report | Pending integration |

The current snapshot contains normalized source lines and original file hashes. It does not preserve the exact original raw bytes.

It is also not an atomic snapshot of an entire Git repository.

---

## 08. Cross-Process Evidence Sharing

A specialist does not necessarily need direct filesystem access to investigate source code.

Instead, AMBIOS can acquire authorized evidence and explicitly provide the resulting descriptor to a managed process.

```mermaid
sequenceDiagram
    participant B as Evidence Broker
    participant K as Linux Kernel
    participant R as Research Process
    participant V as Verification Engine

    B->>K: Create memory-backed file
    B->>K: Write captured evidence
    B->>K: Apply immutable seals
    B->>R: Pass descriptor and digest
    R->>K: Read sealed evidence
    R-->>V: Candidate findings
    V->>K: Read same sealed evidence
    V->>V: Recompute expected findings
```

### Architectural advantages

| Property | Potential benefit |
|---|---|
| Descriptor-based access | Avoid distributing repository paths unnecessarily |
| Sealed evidence | Prevent modification of shared captured information |
| Content identity | Associate findings with identifiable input |
| Explicit descriptor inheritance | Limit accidental descriptor distribution |
| Anonymous storage | Avoid creating ordinary persistent source-copy files |
| Shared evidence | Research and verification can operate on the same captured representation |

Actual subprocess descriptor sharing was successfully tested.

The production researcher and reviewer have not yet been migrated to this mechanism.

---

## 09. Evidence Lifecycle & Privacy

The snapshot broker does not introduce permanent source-code storage.

```mermaid
stateDiagram-v2
    [*] --> Acquiring
    Acquiring --> Captured
    Captured --> Sealed
    Sealed --> Shared
    Shared --> Released
    Released --> [*]

    Acquiring --> Failed
    Captured --> Failed
    Failed --> [*]
```

| Lifecycle operation | Status |
|---|---|
| Acquire authorized evidence | Implemented |
| Serialize captured information | Implemented |
| Seal contents | Implemented |
| Pass descriptor to subprocess | Tested |
| Close descriptor | Implemented through caller ownership |
| Release when final descriptor closes | OS-managed |
| Durable retention policy | Pending |
| Assignment-bound cleanup | Pending integration |
| Secure memory erasure | Not guaranteed |
| Swap protection | Not implemented |

Anonymous memory-backed storage must not be confused with guaranteed secure erasure or guaranteed RAM-only retention.

---

## 10. Deterministic Result Acceptance

The existing R029 implementation compares the results of two processes inspecting live source files.

R030 introduces an acceptance function that recomputes the expected inventory from the sealed evidence.

```python
def accept(fd, digest, result):
    return (
        json.dumps(
            result,
            sort_keys=True,
            allow_nan=False
        )
        ==
        json.dumps(
            inventory(fd, digest),
            sort_keys=True,
            allow_nan=False
        )
    )
```

### Acceptance conditions

| Condition | Enforcement |
|---|---|
| Snapshot contains required seals | Required |
| Snapshot digest matches | Required |
| Snapshot remains within size limit | Required |
| Expected deterministic findings match | Required |
| Expected file coverage matches | Required |
| Unexpected result fields | Rejected by exact comparison |
| Incorrect value types | Rejected by canonical JSON comparison |
| Non-finite JSON values | Rejected |

This is a narrow deterministic acceptance mechanism, not a complete general-purpose artifact schema validator.

---

## 11. Subtle Verification Defect Addressed

Python considers Boolean and integer values equal in certain comparisons.

```python
True == 1
# True
```

A naive dictionary comparison could therefore accept an incorrect Boolean value where an integer source-line reference was expected.

### Expected evidence

```json
{
  "line": 1
}
```

### Malformed evidence

```json
{
  "line": true
}
```

R030 uses canonical JSON comparison to distinguish these representations.

| Verification scenario | Result |
|---|---|
| Correct deterministic inventory | Accepted |
| Boolean substituted for integer line reference | Rejected |
| Incorrect snapshot digest | Rejected |

The malformed line-reference rejection was tested successfully.

A strict versioned artifact schema and duplicate-key rejection at the external parsing boundary remain necessary.

---

## 12. Actual Parent-Process Crash Injection

R029 introduced Linux parent-death signaling but did not test an actual parent-process crash.

R030 executes a controlled experiment.

```mermaid
sequenceDiagram
    participant T as Test Supervisor
    participant P as Test Parent
    participant W as Managed Child
    participant K as Linux Kernel

    T->>P: Launch parent process
    P->>W: Launch managed child
    W->>K: Install parent-death SIGKILL
    W->>W: Validate parent identity
    W-->>T: Signal readiness
    T->>P: Force SIGKILL
    K->>W: Deliver parent-death signal
    T->>K: Inspect child process state
    K-->>T: Child no longer running
```

### Actual result

| Requirement | Result |
|---|---|
| Launch real parent process | PASS |
| Launch real child process | PASS |
| Install parent-death guard | PASS |
| Confirm child readiness | PASS |
| Force parent termination | PASS |
| Confirm child no longer executing | PASS |

The test accepts either an absent child process or a zombie state as evidence that the child is no longer executing.

This is stronger evidence than merely checking whether the parent-death configuration function succeeds.

However, it does not establish that the full AMBIOS daemon recovers its durable assignments correctly following a crash.

---

## 13. Crash Containment Qualification

| Failure scenario | Status |
|---|---|
| Incorrect expected parent PID | Previously tested |
| Actual test-parent termination | Tested |
| Guarded direct child stops executing | Tested |
| Parent dies before guard installation | Not qualified |
| Actual AMBIOS daemon dies during research | Pending |
| Actual AMBIOS daemon dies during verification | Pending |
| Detached descendants survive parent death | Pending |
| Restart reconciles interrupted action | Pending |
| Duplicate assignment execution after restart | Pending |
| Crash during final artifact transaction | Pending retest |
| Persistent emergency state after restart | Historical evidence |

Parent-death protection is one component of execution containment.

It cannot replace independent process-group, cgroup or namespace management.

---

## 14. Target Worker Containment Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CORE[AMBIOS Controller]
    SUP[Lifecycle Supervisor]
    JOURNAL[Durable Action Journal]

    HUMAN --> CORE
    CORE --> SUP
    CORE --> JOURNAL

    subgraph BOUNDARY[Future Independent Execution Boundary]
        CGROUP[Resource and Lifecycle Control]
        NAMESPACE[Filesystem and Network Isolation]
        GUARD[Parent-Death Protection]
        WORKER[Managed Specialist]

        CGROUP --> WORKER
        NAMESPACE --> WORKER
        GUARD --> WORKER
    end

    SUP --> CGROUP
    SUP --> GUARD

    BROKER[Evidence Broker]
    SNAPSHOT[Sealed Evidence]

    BROKER --> SNAPSHOT
    SNAPSHOT --> WORKER
```

### Defense-in-depth strategy

| Layer | Responsibility | Current status |
|---|---|---|
| Capability contract | Define permitted resources | Prototype |
| Evidence broker | Acquire scoped information | Prototype |
| Memory file seals | Protect captured evidence integrity | Tested |
| Parent-death signaling | Stop guarded direct child | Tested |
| Process-group termination | Cancel managed execution | Historical tests |
| Resource limits | Bound trusted worker consumption | Prototype |
| Cgroups | Independent lifecycle and resource control | Pending |
| Namespaces | Filesystem and network separation | Blocked |
| Seccomp | Restrict system calls | Pending |
| Credential isolation | Prevent unauthorized secret access | Pending |

---

## 15. Security Isolation Qualification

Bubblewrap remains unavailable in the current execution environment.

Actual availability result:

```text
Bubblewrap unavailable; sandbox not qualified.
```

### Execution assurance classification

| Level | Description | AMBIOS status |
|---|---|---|
| A0 | Unmanaged execution | Not intended |
| A1 | Cooperative restrictions | Available |
| A2 | Mediated execution | Partial prototype |
| A3 | Independently restricted execution | Not qualified |
| A4 | Adversarially tested isolation | Not qualified |

R030 demonstrates kernel-enforced integrity for one particular evidence resource.

It does not establish independent isolation of the worker's entire execution environment.

Arbitrary terminal execution, untrusted external runtimes and autonomous computer interaction should remain disabled.

---

## 16. Actual Automated Test Results

All six new tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_digest` | Reject incorrect snapshot identity | PASS |
| `test_forgery` | Reject malformed evidence reference | PASS |
| `test_parent_death` | Stop guarded child after actual parent termination | PASS |
| `test_process` | Transfer sealed evidence descriptor to subprocess | PASS |
| `test_sealed` | Reject modification and truncation | PASS |
| `test_stable` | Preserve captured evidence after live source modification | PASS |

Actual execution output:

```text
test_digest ... ok
test_forgery ... ok
test_parent_death ... ok
test_process ... ok
test_sealed ... ok
test_stable ... ok

----------------------------------------------------------------------
Ran 6 tests in 5.653s

OK
```

:chatgpt-content-reference{index="9"}

| Metric | Actual result |
|---|---:|
| Tests executed | 6 |
| Tests passed | 6 |
| Tests failed | 0 |
| Test duration | 5.653 seconds |
| Kernel file sealing | Executed |
| Cross-process descriptor sharing | Executed |
| Actual test-parent termination | Executed |
| External API expenditure | $0 |

The execution duration is the complete test-suite duration, not a worker-termination latency benchmark.

---

## 17. Running the R030 Experiment

Extract the package on Ubuntu.

```bash
cd ambios-r030
```

Run the new qualification tests:

```bash
python3 -m unittest discover \
    -s experiments/FE-017/governed \
    -p test_snapshot.py \
    -v
```

### Manually exercise the snapshot broker

```bash
cd experiments/FE-017/governed
```

```python
import os
from snapshot import acquire, inventory, accept

fd, digest = acquire(
    "/absolute/path/to/repository",
    ["README.md"]
)

try:
    result = inventory(fd, digest)

    print("Snapshot:", digest)
    print("Findings:", result)
    print("Accepted:", accept(fd, digest, result))
finally:
    os.close(fd)
```

Replace the repository path with a directory containing an explicitly authorized `README.md`.

No external Python package, API key or language model is required.

---

## 18. Updated Repository Structure

```text
ambios-r030/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── docs/
└── experiments/
    ├── FE-001/
    ├── FE-002/
    ├── FE-003/
    ├── FE-004/
    ├── FE-005/
    ├── FE-006/
    ├── FE-008/
    ├── FE-012/
    └── FE-017/
        ├── runtime.py
        ├── test_runtime.py
        ├── repository/
        └── governed/
            ├── gateway.py
            ├── responsive.py
            ├── qualified.py
            ├── snapshot.py
            ├── test_snapshot.py
            ├── snapshot-results.txt
            ├── isolation-r030.txt
            ├── SNAPSHOT.md
