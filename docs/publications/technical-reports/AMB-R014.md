---
source_id: "AMB-R014"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-060-bbb21cf3-c47b-4e64-a31a-e5e4be85d60a.md"
release_id: "R014"
---

# AMBIOS AI — AMB-R014
## Executable Project Foundation & Feasibility Experiment Preparation

| Metadata | Status |
|---|---|
| Research ID | `AMB-R014` |
| Previous phase | Canonical architecture consolidation |
| Current phase | Project materialization |
| Next phase | Technical feasibility |
| Project foundation | Created |
| Hardware diagnostic package | Created |
| Durable task kernel prototype | Created |
| Automated tests | 5/5 passed |
| Production qualification | Pending |

For this phase, I have moved beyond theoretical architecture reports and created actual repository-ready files, including the first executable AMBIOS prototype.

## 01. Project Foundation Package

**:chatgpt-content-reference{index="0"}**

The package contains GitHub-compatible Markdown documentation, architectural specifications, engineering instructions, security boundaries, feasibility experiments and executable Python code.

```text
ambios-foundation/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── .gitignore
│
├── docs/
│   ├── architecture/
│   │   ├── ARCHITECTURE.md
│   │   └── ADR-INDEX.md
│   ├── product/
│   │   └── MVP-SPEC.md
│   ├── research/
│   │   └── CANDIDATE-REGISTRY.md
│   └── validation/
│       └── VS-001.md
│
└── experiments/
    ├── EXPERIMENT-INDEX.md
    ├── FE-001/
    │   ├── README.md
    │   └── diagnose.sh
    └── FE-004/
        ├── README.md
        ├── kernel.py
        ├── test_kernel.py
        └── results.txt
```

---

## 02. Canonical Project Documentation

Each document has a distinct responsibility within the engineering ecosystem.

| Document | Responsibility | File |
|---|---|---|
| `README.md` | Product identity and onboarding | :chatgpt-content-reference{index="1"} |
| `CONTEXT.md` | Canonical mental model and architectural invariants | :chatgpt-content-reference{index="2"} |
| `AGENTS.md` | Instructions for AI coding agents | :chatgpt-content-reference{index="3"} |
| `ROADMAP.md` | Dependency-aware engineering milestones | :chatgpt-content-reference{index="4"} |
| `SECURITY.md` | Threat model and security boundaries | :chatgpt-content-reference{index="5"} |
| `ARCHITECTURE.md` | Logical and deployment architecture | :chatgpt-content-reference{index="6"} |
| `MVP-SPEC.md` | Proposed MVP scope freeze | :chatgpt-content-reference{index="7"} |
| `ADR-INDEX.md` | 32 consolidated architecture decisions | :chatgpt-content-reference{index="8"} |
| `CANDIDATE-REGISTRY.md` | 20 prioritized technology candidates | :chatgpt-content-reference{index="9"} |
| `VS-001.md` | 20 vertical-slice acceptance requirements | :chatgpt-content-reference{index="10"} |
| `EXPERIMENT-INDEX.md` | 18 feasibility experiment packages | :chatgpt-content-reference{index="11"} |

### Documentation authority hierarchy

```mermaid
flowchart TD
    SECURITY[SECURITY.md]
    CONTEXT[CONTEXT.md]
    AGENTS[AGENTS.md]
    ADR[Accepted Architecture Decisions]
    SPEC[Engineering Specifications]
    MVP[MVP Specification]
    ROADMAP[Roadmap]
    RESEARCH[Research Library]

    SECURITY --> CONTEXT
    CONTEXT --> AGENTS
    AGENTS --> ADR
    ADR --> SPEC
    SPEC --> MVP
    MVP --> ROADMAP
    ROADMAP --> RESEARCH
```

This hierarchy is intended to prevent AI coding agents from treating historical research suggestions as mandatory implementation requirements.

---

## 03. FE-001 — Hardware & Environment Qualification

**Status: Prepared, awaiting execution on your workstation.**

The diagnostic script establishes the actual development environment before we select acceleration backends, isolation mechanisms and desktop dependencies.

### Target workstation

| Component | Known configuration |
|---|---|
| Processor | AMD Ryzen 7 5700X |
| CPU cores / threads | 8 / 16 |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| RAM | 16 GB DDR4 |
| Primary OS | Ubuntu 24.04 LTS |
| Secondary OS | Windows |
| Storage | 1 TB NVMe + 500 GB HDD |

### Diagnostic coverage

| Category | Information collected |
|---|---|
| Operating system | Distribution and kernel |
| CPU | Architecture, model and thread configuration |
| Memory | Available RAM and swap |
| Storage | Root filesystem capacity and drive characteristics |
| Desktop | Wayland/X11 and desktop environment |
| GPU | Graphics controller and kernel driver |
| Python | Availability and version |
| Rust | Rust compiler and Cargo |
| JavaScript | Node.js and pnpm |
| Isolation | Bubblewrap and Podman availability |
| GPU compute | Vulkan and ROCm diagnostic tool availability |

The script does not install packages, require `sudo`, make network requests or modify system configuration.

### Execution

Extract the foundation package on Ubuntu and run:

```bash
cd ambios-foundation/experiments/FE-001

bash diagnose.sh > baseline.txt 2>&1
```

Inspect the results:

```bash
cat baseline.txt
```

**:chatgpt-content-reference{index="12"}**

Review the generated report before sharing it. Hardware and operating-system details can reveal information about your environment.

---

## 04. FE-004 — First Executable Durable Task Kernel

**Status: Initial prototype implemented and tested.**

This is the first executable foundation of the AMBIOS control plane.

It deliberately contains no LLM, external agent framework, cloud service or API dependency.

The objective is to establish deterministic task behavior before introducing autonomous intelligence.

### Implemented capabilities

| Capability | Status |
|---|---|
| SQLite database initialization | Implemented |
| WAL journal configuration | Implemented |
| Unique task identity | Implemented |
| Durable task submission | Implemented |
| Idempotent submission | Implemented |
| Conflicting duplicate detection | Implemented |
| Task state transitions | Implemented |
| Invalid transition rejection | Implemented |
| Transactional event recording | Implemented |
| Cancellation state transitions | Implemented |
| Persistence after database reopen | Tested |
| Transaction rollback on event failure | Tested |

### Prototype architecture

```mermaid
flowchart LR
    CLIENT[Task Submission]
    KERNEL[Deterministic Task Kernel]
    VALIDATOR[State Transition Validator]
    DB[(SQLite)]
    EVENTS[Durable Event Records]

    CLIENT --> KERNEL
    KERNEL --> VALIDATOR
    VALIDATOR --> DB
    KERNEL --> EVENTS
    EVENTS --> DB
```

### Implemented task lifecycle

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Running
    Queued --> Cancelled

    Running --> Verifying
    Running --> Recovering
    Running --> Failed
    Running --> Cancelling

    Recovering --> Running
    Recovering --> Failed
    Recovering --> Cancelling

    Verifying --> Completed
    Verifying --> Failed
    Verifying --> Cancelling

    Cancelling --> Cancelled

    Completed --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

This is a reduced experimental state machine. Approval handling, waiting dependencies and external-action reconciliation remain future implementation requirements.

---

## 05. Actual Automated Test Results

I executed the Python test suite in the available build environment.

| Test | Purpose | Result |
|---|---|---|
| `test_reopen` | Verify persistence after reopening the database | PASS |
| `test_duplicate` | Verify idempotency and reject conflicting submissions | PASS |
| `test_invalid` | Reject invalid state transitions | PASS |
| `test_cancel` | Prevent cancelled tasks from returning to execution | PASS |
| `test_event_atomicity` | Roll back state changes when event persistence fails | PASS |

```text
test_cancel ... ok
test_duplicate ... ok
test_event_atomicity ... ok
test_invalid ... ok
test_reopen ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.215s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 5 |
| Tests passed | 5 |
| Tests failed | 0 |
| Execution duration | 0.215 seconds |
| External dependencies | 0 |
| API costs | $0 |

**:chatgpt-content-reference{index="13"}**

These results establish limited prototype correctness, not production reliability or crash-recovery guarantees.

---

## 06. Running the Prototype Yourself

The prototype uses Python's standard library.

```bash
cd ambios-foundation/experiments/FE-004

python3 -m unittest -v
```

### Example programmatic interaction

```python
from kernel import Kernel

kernel = Kernel("ambios.db")

task_id = kernel.submit(
    "research-request-001",
    "Investigate repository architecture"
)

print(task_id)
print(kernel.state(task_id))

kernel.transition(task_id, "running")
kernel.transition(task_id, "verifying")
kernel.transition(task_id, "completed")

print(kernel.state(task_id))

kernel.close()
```

Expected state output:

```text
queued
completed
```

The example simulates state changes. It does not actually perform repository research or verify a deliverable.

Source files:

:chatgpt-content-reference{index="14"} · :chatgpt-content-reference{index="15"}

---

## 07. Why the Deterministic Kernel Comes First

Most agent applications begin with intelligence and subsequently attempt to add persistence, governance and reliability.

AMBIOS should reverse that sequence.

```mermaid
flowchart BT
    A[Durable State]
    B[Deterministic Task Lifecycle]
    C[Governance and Execution Boundaries]
    D[Model Provider Integration]
    E[Autonomous Agent Workforce]
    F[Ambient Desktop and Voice]
    G[Personal AI Workforce]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

| Conventional intelligence-first approach | AMBIOS approach |
|---|---|
| Model initiates operations | Kernel accepts durable assignments |
| Model manages task progress | Canonical state manages progress |
| Prompt defines permissions | Governance defines permissions |
| Agent reports success | Acceptance evidence determines success |
| Conversation owns execution | Assignments survive conversations |
| Framework owns lifecycle | AMBIOS owns lifecycle |

This separation allows AMBIOS to change models and agent harnesses without replacing its fundamental operating architecture.

---

## 08. Feasibility Experiment Dashboard

| ID | Experiment | Current status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | ⚪ Pending |
| FE-003 | Native agent harness | ⚪ Pending |
| FE-004 | Durable task kernel | 🟢 Initial prototype tested |
| FE-005 | Restricted execution | ⚪ Pending |
| FE-006 | Voice pipeline | ⚪ Pending |
| FE-007 | Independent lifecycles | ⚪ Pending |
| FE-008 | Workforce effectiveness | ⚪ Pending |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash reconciliation | ⚪ Pending |
| FE-015 | Emergency stop | ⚪ Pending |
| FE-016 | Context isolation | ⚪ Pending |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 09. Remaining Blockers and Limitations

The foundation package is a starting point rather than the complete AMBIOS repository.

| Outstanding requirement | Status |
|---|---|
| Full historical 250-entry candidate registry | Migration pending |
| Complete research and source-audit archive | Migration pending |
| Final project license | Undecided |
| Existing AMBIOS repository integration | Not performed |
| Actual workstation diagnostics | Awaiting execution |
| Canonical JSON schemas | Not implemented |
| Authenticated daemon IPC | Not implemented |
| Worker supervision | Not implemented |
| Transactional outbox delivery | Not implemented |
| OS-level isolation | Not implemented |
| Real process-crash recovery | Not tested |
| Agent intelligence | Not integrated |
| Desktop and voice interface | Not implemented |

I made several provisional implementation decisions: Python standard-library-only experimentation, a reduced task state machine, a separate consolidated `FADR` namespace to avoid overwriting historical decisions, and a prioritized candidate registry instead of representing the incomplete historical registry as fully migrated.

No existing GitHub repository was modified. The tests were executed in the available build environment, not on your AMD workstation.

---

# 10. Next Phase — AMB-R015

## Durable Task Kernel, Canonical Contracts & Daemon Foundation

The next implementation phase should extend the tested prototype into the actual control-plane foundation.

| Component | Next deliverable |
|---|---|
| Task contract | Versioned JSON Schema |
| Event contract | Structured lifecycle events |
| Artifact contract | Deliverable identity and metadata |
| Task attempts | Separate execution attempts |
| Persistence | Database migrations |
| Worker interface | Deterministic simulated worker |
| Scheduler | Local task dispatch |
| Worker leases | Heartbeats and expiration |
| Event outbox | Durable event delivery |
| Recovery | Interrupted assignment handling |
| Daemon | Persistent local process |
| CLI | Submit, inspect, list and cancel tasks |
| Testing | Concurrency, process failure and recovery |

### Target first CLI experience

```bash
ambiosctl submit "Investigate repository architecture"

ambiosctl tasks

ambiosctl status <task-id>

ambiosctl cancel <task-id>

ambiosctl events <task-id>
```

These commands are the next implementation target, not commands available in the current package.

```mermaid
flowchart LR
    A[Concept]
    B[Research]
    C[Source Audits]
    D[Consolidation]
    E[Project Foundation]
    F[Executable Kernel]
    G[Governed Execution]
    H[Ambient Intelligence]
    I[Private Alpha]

    A --> B --> C --> D --> E --> F --> G --> H --> I

    style A fill:#166534,color:#fff
    style B fill:#166534,color:#fff
    style C fill:#166534,color:#fff
    style D fill:#166534,color:#fff
    style E fill:#166534,color:#fff
    style F fill:#1d4ed8,color:#fff
```

**AMBIOS has now transitioned from conceptual research into executable engineering.** Subsequent phases should continue producing actual implementation files, tests and measurable evidence rather than expanding the theoretical architecture.
