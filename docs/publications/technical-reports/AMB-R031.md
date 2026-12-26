---
source_id: "AMB-R031"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-043-bbb21586-68fb-4bdb-944a-db253ddc06e6.md"
release_id: "R031"
---

# AMBIOS AI — AMB-R031
## Canonical Runtime Consolidation & End-to-End Integration

| Metadata | Status |
|---|---|
| Research ID | `AMB-R031` |
| Previous phase | Immutable Evidence & Crash Containment |
| Current phase | Canonical Runtime Consolidation |
| Project version | Foundation v0.18 |
| Primary experiments | FE-005 / FE-017 / FE-018 |
| New automated tests | **3/3 passed across separate executions** |
| Canonical daemon entry point | Implemented |
| Sealed evidence integration | Implemented |
| Durable evidence identity | Implemented |
| Actual daemon IPC | Tested |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release begins the transition from fragmented feasibility experiments toward a canonical AMBIOS application runtime.

| Deliverable | File |
|---|---|
| Canonical daemon | :chatgpt-content-reference{index="1"} |
| Integration tests | :chatgpt-content-reference{index="2"} |
| Runtime documentation | :chatgpt-content-reference{index="3"} |
| Execution test results | :chatgpt-content-reference{index="4"} |
| Daemon IPC test results | :chatgpt-content-reference{index="5"} |
| Initial unsuccessful execution | :chatgpt-content-reference{index="6"} |
| Project roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

The ZIP archive passed its integrity check. Historical experiments remain preserved.

---

## 02. Architectural Transition

Until R030, AMBIOS primarily consisted of independently developed feasibility experiments.

```text
Research
    └── Architectural hypotheses
          └── Feasibility experiments
                └── Tested components
                      └── Canonical runtime ← Current stage
                            └── Usable application
                                  └── Private alpha
```

R031 introduces the first canonical experimental daemon entry point:

```text
services/core/ambiosd.py
```

Rather than requiring users to choose between multiple historical daemon implementations, subsequent development should converge on this entry point.

The existing experiments remain useful as qualification evidence and implementation dependencies. They have not yet been fully refactored into independent production modules.

---

## 03. Updated Runtime Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph INTERFACE[Interface Layer]
        CLI[CLI]
        HUD[Desktop HUD - Planned Integration]
        VOICE[Voice - Planned Integration]
    end

    HUMAN --> CLI
    HUMAN -.-> HUD
    HUMAN -.-> VOICE

    CLI --> CORE
    HUD -.-> CORE
    VOICE -.-> CORE

    subgraph CONTROL[Canonical AMBIOS Runtime]
        CORE[ambiosd]
        GOV[Capability Gateway]
        DTK[Durable Task Kernel]
        SUP[Worker Supervisor]
        STOP[Emergency Circuit Breaker]
    end

    CORE --> GOV
    CORE --> DTK
    GOV --> SUP
    STOP --> SUP

    subgraph EXECUTION[Managed Execution]
        CAPTURE[Evidence Acquisition Worker]
        SNAPSHOT[Sealed Evidence Descriptor]
        RESEARCH[Research Worker]
        VERIFY[Verification Worker]

        CAPTURE --> SNAPSHOT
        SNAPSHOT --> RESEARCH
        SNAPSHOT --> VERIFY
    end

    SUP --> CAPTURE
    RESEARCH --> ACCEPT[Acceptance Gate]
    VERIFY --> ACCEPT
    ACCEPT --> DTK
    DTK --> DB[(SQLite)]
```

The repository workflow is now integrated with the canonical daemon.

The desktop and voice prototypes still require migration to the new governed submission interface.

---

## 04. Implementation Progress

| Capability | R030 | R031 |
|---|---|---|
| Canonical application entry point | Pending | Implemented |
| Task-bound repository contracts | Available | Integrated |
| Sealed evidence acquisition | Standalone | Integrated |
| Research from captured evidence | Standalone | Integrated |
| Verification from identical evidence | Standalone | Integrated |
| Snapshot descriptor lifecycle | Caller-managed | Runtime-managed |
| Snapshot digest persistence | Pending | Implemented |
| Durable artifact completion | Available | Integrated |
| Cancellation during verification | Historical | Retested |
| Actual canonical daemon IPC | Pending | Tested |
| Full daemon crash recovery | Pending | Pending |
| Independent OS isolation | Blocked | Blocked |
| Actual model intelligence | Pending | Pending |

---

## 05. Canonical Repository Structure

The project now begins separating its application implementation from its experimental laboratory.

```text
ambios-r031/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── services/
│   └── core/
│       ├── ambiosd.py
│       ├── test_ambiosd.py
│       ├── README.md
│       ├── results.txt
│       ├── ipc-results.txt
│       └── initial-results.txt
│
├── experiments/
│   ├── FE-001/
│   ├── FE-002/
│   ├── FE-003/
│   ├── FE-004/
│   ├── FE-005/
│   ├── FE-006/
│   ├── FE-008/
│   ├── FE-012/
│   └── FE-017/
│       ├── repository/
│       └── governed/
│           ├── gateway.py
│           ├── responsive.py
│           ├── qualified.py
│           └── snapshot.py
│
└── docs/
```

### Repository responsibilities

| Directory | Responsibility |
|---|---|
| `services/` | Canonical application services |
| `experiments/` | Research prototypes and qualification evidence |
| `docs/` | Architecture, product and validation specifications |
| `apps/` | Future human-facing applications |
| `packages/` | Future shared contracts and SDKs |
| `adapters/` | Future external capability integrations |
| `workforce/` | Future specialist profiles and skills |
| `policies/` | Future operational governance policies |

Only the directories required by the current implementation have been introduced.

---

## 06. Integrated Three-Stage Execution Pipeline

R031 replaces live repository reinspection with three sequential managed execution stages.

| Stage | Responsibility | Input | Output |
|---|---|---|---|
| Capture | Acquire authorized evidence | Repository contract | Sealed snapshot |
| Research | Generate deterministic findings | Snapshot descriptor | Candidate inventory |
| Verify | Recompute expected findings | Same snapshot descriptor | Verification inventory |
| Acceptance | Compare and persist results | Both inventories | Durable artifact |

```mermaid
sequenceDiagram
    participant H as Human Director
    participant C as AMBIOS Core
    participant D as Durable Kernel
    participant E as Evidence Worker
    participant R as Research Worker
    participant V as Verification Worker

    H->>C: Submit governed assignment
    C->>D: Persist assignment and contract
    C->>E: Dispatch authorized capture
    E->>E: Acquire and seal evidence
    E-->>C: Snapshot digest

    C->>R: Pass sealed descriptor
    R-->>C: Candidate findings

    C->>V: Pass same sealed descriptor
    V-->>C: Verification findings

    C->>C: Compare results
    C->>C: Revalidate active authority
    C->>D: Commit artifact and snapshot digest
    C->>C: Release snapshot descriptor
    C-->>H: Completed status
```

All three worker stages execute outside the main controller process.

The controller still performs bounded snapshot parsing and final acceptance synchronously.

---

## 07. Evidence-Based Workforce Execution

One of the architectural principles emerging from AMBIOS is that specialists should receive the information necessary to perform their assignments rather than unrestricted access to the environment.

### Traditional agent execution

```mermaid
flowchart LR
    AGENT[Agent] --> FS[Host Filesystem]
    AGENT --> REPO[Repository]
    AGENT --> ENV[Environment Variables]
    AGENT --> TOOLS[Available Tools]
```

### AMBIOS evidence-mediated execution

```mermaid
flowchart LR
    HUMAN[Human Authorization]
    CONTRACT[Capability Contract]
    BROKER[Evidence Broker]
    SNAPSHOT[Sealed Evidence]
    AGENT[Specialist]
    RESULT[Candidate Deliverable]

    HUMAN --> CONTRACT
    CONTRACT --> BROKER
    BROKER --> SNAPSHOT
    SNAPSHOT --> AGENT
    AGENT --> RESULT
```

The research and verification subprocesses now receive a descriptor and snapshot digest instead of the live repository path.

This reduces the need to distribute sensitive resource locations.

**However, not providing a filesystem path is not equivalent to denying filesystem access.** Independent OS isolation remains necessary before executing untrusted specialists.

---

## 08. Stable Evidence During Human Activity

This capability directly supports the original ambient workforce vision.

Suppose you are developing a project while AMBIOS investigates its architecture.

| Event | Expected behavior |
|---|---|
| You delegate an investigation | AMBIOS persists the assignment |
| AMBIOS captures authorized files | Creates sealed evidence |
| You continue modifying source code | Captured evidence remains unchanged |
| Research worker analyzes the project | Uses captured evidence |
| Verification worker checks findings | Uses the same captured evidence |
| AMBIOS completes the report | Associates it with the snapshot digest |

### Actual tested scenario

The test initially created a source file containing:

```python
import sqlite3
```

After the capture stage completed, the live source file was changed to:

```python
import socket
```

The final accepted report retained the SQLite finding from the captured evidence rather than switching to the newly modified live file.

| Verification | Result |
|---|---|
| Source captured successfully | PASS |
| Live source modified after capture | PASS |
| Research uses original captured evidence | PASS |
| Verification uses same evidence | PASS |
| Artifact contains original finding | PASS |
| Snapshot digest persisted | PASS |
| Controller descriptor released | PASS |

This demonstrates stable evidence consumption across the research and verification stages.

---

## 09. Durable Evidence Identity

Accepted artifacts now include the SHA-256 identity of their captured evidence.

### Illustrative artifact representation

```json
{
  "snapshot_sha256": "<sha256-digest>",
  "evidence": {
    "kind": "deterministic-source-inventory",
    "files": [
      {
        "path": "src/main.py",
        "sha256": "<file-content-hash>",
        "line_count": 120
      }
    ],
    "findings": [
      {
        "label": "SQLite reference",
        "path": "src/main.py",
        "line": 4,
        "sha256": "<file-content-hash>"
      }
    ]
  },
  "report": "# Scoped repository inspection..."
}
```

### Atomic completion boundary

| Persisted information | Status |
|---|---|
| Accepted artifact | Implemented |
| Snapshot digest | Implemented |
| Action confirmation | Implemented |
| Attempt completion | Implemented |
| Assignment completion | Implemented |
| Completion event | Implemented |

These updates occur within the same SQLite transaction.

The snapshot digest identifies the captured evidence, but the snapshot itself is not durably retained. Consequently, the digest alone cannot reconstruct the original evidence after the descriptor is released.

---

## 10. Snapshot Lifecycle Management

```mermaid
stateDiagram-v2
    [*] --> Allocated
    Allocated --> Capturing
    Capturing --> Sealed
    Sealed --> Researching
    Researching --> Verifying
    Verifying --> Accepted
    Accepted --> Released

    Capturing --> Failed
    Researching --> Failed
    Verifying --> Failed

    Capturing --> Cancelled
    Researching --> Cancelled
    Verifying --> Cancelled

    Failed --> Released
    Cancelled --> Released
    Released --> [*]
```

| Lifecycle responsibility | Implementation |
|---|---|
| Allocate anonymous memory file | Implemented |
| Transfer descriptor to capture worker | Implemented |
| Seal captured contents | Implemented |
| Transfer descriptor to researcher | Implemented |
| Transfer descriptor to verifier | Implemented |
| Release after successful completion | Tested |
| Release after cancellation | Tested |
| Release after managed execution failure | Implemented |
| Recovery after actual daemon crash | Not newly tested |
| Secure memory erasure | Not guaranteed |

The runtime now owns the controller-side descriptor lifecycle rather than requiring an external caller to manage it.

---

## 11. Runtime Resource Configuration

| Resource | R031 configuration |
|---|---:|
| Concurrent managed workers | 1 |
| Sequential execution stages | 3 |
| Shared wall-clock deadline | 10 seconds |
| CPU time limit per worker | 5 seconds |
| Worker address-space limit | 512 MiB |
| Maximum serialized snapshot | 16 MiB |
| Maximum research result | 128 KiB |
| Maximum verification result | 128 KiB |
| Maximum authorized files | 32 |
| Maximum bytes per source file | 64 KiB |
| External inference calls | 0 |
| Arbitrary command execution | Disabled |

These are experimental configuration limits, not measured resource consumption.

### Actual implementation defect discovered

The initial execution encountered:

```text
MemoryError
```

The capture worker attempted to allocate a bounded read buffer under the previous 256 MiB virtual address-space limit.

The worker limit was subsequently increased:

```text
256 MiB → 512 MiB
```

After this correction, the direct execution tests and separate IPC test passed.

This is a temporary compatibility adjustment. Future implementation should investigate actual process memory mappings and use more memory-efficient snapshot copying.

---

## 12. Runtime Health Interface

The canonical daemon exposes its execution mode and current processing stage through the existing health operation.

```json
{
  "op": "health"
}
```

Relevant health fields include:

| Field | Responsibility |
|---|---|
| `mode` | Identifies sealed repository runtime |
| `stage` | Current capture, research or verification stage |
| `managed_workers` | Indicates active managed execution |
| `stopped` | Emergency latch state |
| `sandbox` | Reports existing isolation qualification |
| `fixture_only` | Distinguishes real repository inspection from synthetic fixtures |

This provides the beginning of an authoritative runtime status interface for the future desktop HUD.

CPU utilization, resident memory, GPU utilization and control latency telemetry remain pending.

---

## 13. Cancellation & Emergency Governance

The canonical runtime retains the existing task-bound authorization and managed-worker termination mechanisms.

```mermaid
flowchart TD
    HUMAN[Human Control]
    CANCEL[Cancel Assignment]
    STOP[Emergency Stop]
    FENCE[Invalidate Execution Authority]
    TERMINATE[Terminate Managed Worker]
    DISCARD[Discard Candidate Result]
    RELEASE[Release Snapshot]
    JOURNAL[Persist Interrupted State]

    HUMAN --> CANCEL
    HUMAN --> STOP
    CANCEL --> FENCE
    STOP --> FENCE
    FENCE --> TERMINATE
    TERMINATE --> DISCARD
    DISCARD --> RELEASE
    RELEASE --> JOURNAL
```

### Actual cancellation test

| Requirement | Result |
|---|---|
| Reach verification stage | PASS |
| Cancel assignment | PASS |
| Release controller snapshot descriptor | PASS |
| Prevent artifact acceptance | PASS |

Emergency-stop behavior is inherited from earlier implementations. It was not separately retested in the new canonical runtime during this phase.

---

## 14. Actual Automated Test Results

### Direct runtime integration

```text
test_stable ... ok
test_cancel ... ok

----------------------------------------------------------------------
Ran 2 tests in 11.411s

OK
```

### Canonical daemon IPC

```text
test_ipc ... ok

----------------------------------------------------------------------
Ran 1 test in 8.941s

OK
```

| Test | Verification | Result |
|---|---|---|
| `test_stable` | Stable evidence, durable digest and descriptor cleanup | PASS |
| `test_cancel` | Cancellation during verification and artifact rejection | PASS |
| `test_ipc` | Actual daemon submission and artifact retrieval | PASS |
| **Total** | | **3/3** |

The tests passed across two separate executions after correcting the memory-limit issue.

The initial combined execution failed or timed out. A fresh combined regression suite was not completed.

---

## 15. Running the Canonical AMBIOS Runtime

Extract the R031 package on Ubuntu.

### Terminal 1 — Start AMBIOS

```bash
cd ambios-r031

python3 services/core/ambiosd.py \
    serve /tmp/ambios-r031-private
```

Use a fresh private runtime directory. Do not share the same runtime directory between different historical daemon implementations.

### Terminal 2 — Check runtime health

```bash
python3 services/core/ambiosd.py \
    request /tmp/ambios-r031-private \
    '{"op":"health"}'
```

### Submit an authorized repository investigation

Replace the repository root with your actual absolute path.

```bash
python3 services/core/ambiosd.py \
    request /tmp/ambios-r031-private \
    '{
        "op": "submit_repository",
        "key": "canonical-research-001",
        "objective": "Inspect selected AMBIOS source files",
        "contract": {
            "version": 1,
            "capability": "repository.inspect",
            "root": "/absolute/path/to/ambios-r031",
            "files": [
                "services/core/ambiosd.py",
                "experiments/FE-004/v2/kernel.py"
            ],
            "authorize_read": true,
            "transfer": "none"
        }
    }'
```

### Inspect assignments

```bash
python3 services/core/ambiosd.py \
    request /tmp/ambios-r031-private \
    '{"op":"tasks"}'
```

### Retrieve accepted artifacts

```bash
python3 services/core/ambiosd.py \
    request /tmp/ambios-r031-private \
    '{"op":"artifacts","task":"TASK_ID"}'
```

### Emergency stop

```bash
python3 services/core/ambiosd.py \
    request /tmp/ambios-r031-private \
    '{"op":"stop"}'
```

### Run integration tests

```bash
python3 -m unittest discover \
    -s services/core -v
```

No language models, API keys or external Python packages are required.

---

## 16. AMBIOS Product Readiness

It is important to distinguish infrastructure progress from actual product functionality.

| Product capability | Current status |
|---|---|
| Durable background assignments | 🟢 Experimental implementation |
| Task-bound resource contracts | 🟢 Experimental implementation |
| Actual repository inspection | 🟢 Implemented |
| Sealed evidence sharing | 🟢 Integrated |
| Deterministic verification | 🟢 Integrated |
| Canonical daemon | 🟢 Tested |
| Desktop presence | 🟡 Separate prototype |
| Voice interaction | 🟡 Separate prototype |
| Model-provider abstraction | 🟡 Transport tested |
| Independent OS isolation | 🔴 Blocked |
| Actual conversational intelligence | ⚪ Pending |
| Model-driven workforce | ⚪ Pending |
| Real microphone interaction | ⚪ Pending |
| Mobile companion | ⚪ Deferred |
| WebMCP integration | ⚪ Pending |
| Autonomous computer interaction | ⚪ Disabled |
| Private alpha | ⚪ Pending |

AMBIOS currently has a governed deterministic background execution runtime.

It does not yet have a functioning intelligent personal workforce.

---

## 17. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Desktop tray and daemon | 🟡 GUI baseline |
| FE-003 | Native agent harness | 🟡 Provider adapter |
| FE-004 | Durable Task Kernel | 🟢 Prototype tested |
| FE-005 | Governance and isolation | 🟡 Managed execution |
| FE-006 | Voice pipeline | 🟡 Partial |
| FE-007 | Independent lifecycles | 🟡 Partial |
| FE-008 | Workforce effectiveness | 🟡 Deterministic baseline |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | 🟡 Transport tested |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial |
| FE-015
