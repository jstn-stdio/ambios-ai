---
source_id: "AMB-R039"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-035-bbb21d9c-0b80-4424-a669-3a3a51265230.md"
release_id: "R039"
---

# AMBIOS AI — AMB-R039
## Architecture Freeze, Implementation Recovery & MVP Execution

| Metadata | Status |
|---|---|
| Research ID | `AMB-R039` |
| Engineering stage | Implementation recovery |
| Latest implemented foundation | R034 — v0.21 |
| Architectural research | MVP scope frozen provisionally |
| Existing source archive | Successfully extracted |
| Fresh regression evidence | 7/7 conversation tests passed |
| Production qualification | Pending |

From this phase onward, AMBIOS should transition from architectural research to implementation-driven development.

We have enough architectural coverage. The remaining challenge is making the individual components function together as a reliable personal AI workforce.

---

## 01. Repository Recovery Audit

I inspected the existing R034 archive and identified **21 Python test modules** covering the previously implemented experiments.

The archive contains the historical experiments, canonical daemon, conversational gateway, intelligence transport and interactive client.

An important finding is that the separately mounted R034 directory contains only a subset of the project files. The ZIP archive contains the more complete implementation and should therefore serve as the recovery baseline.

**:chatgpt-content-reference{index="0"}**

### Freshly executed regression

```text
test_cancel .......... ok
test_chat ............ ok
test_injection ....... ok
test_notification .... ok
test_proposal ........ ok
test_status .......... ok
test_transfer ........ ok

Ran 7 tests

OK
```

These are newly executed conversation tests. They are not a fresh qualification of the entire application.

---

## 02. Architecture Freeze

The following architecture should remain stable throughout MVP development unless implementation evidence demonstrates that a change is necessary.

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph INTERFACE[Human Interface]
        HUD[Floating HUD]
        VOICE[Voice Gateway]
        CLI[Interactive Client]
    end

    HUMAN --> INTERFACE
    INTERFACE --> CIG[Conversational Gateway]

    subgraph CORE[Canonical AMBIOS Runtime]
        CIG --> COS[Chief of Staff]
        COS --> DTK[Durable Task Kernel]
        COS --> ROUTER[Specialist Router]
        ROUTER --> GOV[Capability Gateway]
        GOV --> SUP[Execution Supervisor]
        MEMORY[Memory Kernel] --> CONTEXT[Context Broker]
        CONTEXT --> ROUTER
    end

    SUP --> RESEARCHER[Researcher]
    SUP --> REVIEWER[Reviewer]

    RESEARCHER --> AIG[Intelligence Gateway]
    REVIEWER --> AIG

    AIG --> LOCAL[Local Model]
    AIG --> CLOUD[Explicitly Authorized Provider]

    RESEARCHER --> ARTIFACT[(Artifact Store)]
    REVIEWER --> ACCEPT[Acceptance Engine]

    ARTIFACT --> ACCEPT
    ACCEPT --> DTK
    DTK --> NOTIFY[Attention Gateway]
    NOTIFY --> INTERFACE
```

### Architectural decisions

| Domain | Frozen MVP direction |
|---|---|
| Deployment | Local-first modular application |
| Core runtime | Python |
| Desktop application | Tauri 2, pending qualification |
| Frontend | React and TypeScript |
| Durable persistence | SQLite |
| Local communication | Unix domain sockets |
| Intelligence | Provider-independent |
| Local inference | llama.cpp candidate |
| GPU acceleration | Vulkan-first qualification |
| Workforce | Logical specialists sharing inference |
| Memory | SQLite and FTS5 |
| Governance | Deterministic capability contracts |
| Voice | Explicit push-to-talk |
| Execution | Managed, scoped workers |
| Verification | Evidence and acceptance contracts |
| External runtimes | Adapter-based, deferred until qualified |

These are provisional engineering decisions rather than permanently irreversible technology commitments.

---

## 03. Architectural Non-Negotiables

| ID | Invariant |
|---|---|
| INV-001 | Human authorization remains authoritative |
| INV-002 | Models cannot grant operational permissions |
| INV-003 | Conversation and assignment lifecycles remain independent |
| INV-004 | Accepted assignments must be durably recorded |
| INV-005 | Specialist authority cannot exceed parent authority |
| INV-006 | Closing the interface does not cancel assignments |
| INV-007 | Interrupting speech does not cancel assignments |
| INV-008 | External information transfer requires authorization |
| INV-009 | Retrieved memory cannot grant capabilities |
| INV-010 | Completion requires observable acceptance evidence |
| INV-011 | Emergency controls remain independent of inference |
| INV-012 | External runtimes cannot bypass canonical governance |
| INV-013 | AMBIOS must coexist with human workstation activities |
| INV-014 | Unverified conclusions must remain explicitly unverified |
| INV-015 | Unsupported capabilities must fail safely |

Any implementation violating these invariants should be rejected or redesigned.

---

## 04. Canonical MVP Scope

The MVP should demonstrate one complete, meaningful workflow rather than dozens of incomplete capabilities.

### AMB-VS-001 — Governed Background Investigation

> “Ambios, investigate this repository, identify its architecture and potential security concerns, assign a reviewer, and let me know when the report is ready.”

```mermaid
sequenceDiagram
    participant H as Human
    participant V as Voice Gateway
    participant C as Chief of Staff
    participant G as Governance
    participant R as Researcher
    participant Q as Reviewer
    participant A as Acceptance Engine

    H->>V: Speak objective
    V->>C: Recognized instruction
    C->>G: Propose scoped assignment
    G-->>H: Request authorization
    H->>G: Authorize selected resources
    G->>R: Start durable assignment

    Note over H: Continues unrelated activities

    R->>Q: Submit evidence-backed findings
    Q->>A: Submit review
    A->>A: Validate required deliverables
    A-->>H: Completion notification
```

This remains the target workflow, not a claim that all components currently operate together.

---

## 05. Implementation Gap Analysis

| Subsystem | Specification | Implementation | Qualification |
|---|---|---|---|
| Durable Task Kernel | Complete | Prototype | Partial |
| Capability Gateway | Complete | Prototype | Partial |
| Execution Supervisor | Complete | Prototype | Partial |
| Evidence Broker | Complete | Integrated | Partial |
| Canonical daemon | Complete | Integrated | Partial |
| Intelligence transport | Complete | Integrated | HTTP fixture |
| Conversational gateway | Complete | Integrated | Fresh unit tests |
| Interactive client | Complete | Integrated | Historical integration tests |
| Physical voice | R035 | Pending | Pending |
| Ambient desktop | R036 | Pending | Pending |
| Specialist registry | R037 | Pending | Pending |
| Dynamic delegation | R037 | Partial earlier prototype | Pending |
| Governed memory | R038 | Pending | Pending |
| Context Broker | R038 | Pending | Pending |
| Independent isolation | Complete | Incomplete | Blocked |
| Actual inference | Complete | Transport only | Pending |

The distinction between specification, implementation and qualification must remain visible in every future release.

---

## 06. Implementation Work Packages

| ID | Work package | Dependency | Priority |
|---|---|---|---|
| WP-001 | Repository recovery and regression | R034 | P0 |
| WP-002 | Canonical runtime consolidation | WP-001 | P0 |
| WP-003 | Workstation diagnostic and inference qualification | WP-001 | P0 |
| WP-004 | Physical audio capture and playback | WP-003 | P0 |
| WP-005 | Speech recognition integration | WP-004 | P0 |
| WP-006 | Minimal ambient desktop HUD | WP-002 | P0 |
| WP-007 | Specialist profile registry | WP-002 | P0 |
| WP-008 | Deterministic delegation router | WP-007 | P0 |
| WP-009 | Researcher and reviewer orchestration | WP-008 | P0 |
| WP-010 | SQLite memory kernel | WP-002 | P0 |
| WP-011 | Governed FTS5 retrieval | WP-010 | P0 |
| WP-012 | Context Broker | WP-009, WP-011 | P0 |
| WP-013 | Independent execution isolation | WP-002 | P0 |
| WP-014 | Integrated voice-to-deliverable workflow | WP-004–013 | P0 |
| WP-015 | Workstation coexistence benchmark | WP-014 | P0 |
| WP-016 | Linux installation package | WP-015 | P1 |
| WP-017 | Sustained private alpha | WP-016 | P1 |
| WP-018 | External runtime and WebMCP integration | WP-013 | P1 |

### Dependency graph

```mermaid
flowchart TD
    BASE[Repository Recovery]
    BASE --> CORE[Runtime Consolidation]
    BASE --> HARDWARE[Hardware Qualification]

    HARDWARE --> MODEL[Actual Inference]
    HARDWARE --> AUDIO[Physical Audio]
    AUDIO --> STT[Speech Recognition]

    CORE --> DESKTOP[Desktop HUD]
    CORE --> REGISTRY[Specialist Registry]
    CORE --> MEMORY[Memory Kernel]
    CORE --> SECURITY[Execution Isolation]

    REGISTRY --> WORKFORCE[Workforce Orchestration]
    MEMORY --> RETRIEVAL[Governed Retrieval]

    WORKFORCE --> CONTEXT[Context Broker]
    RETRIEVAL --> CONTEXT

    MODEL --> MVP[Integrated MVP]
    STT --> MVP
    DESKTOP --> MVP
    CONTEXT --> MVP
    SECURITY --> MVP

    MVP --> BENCHMARK[Workstation Qualification]
    BENCHMARK --> ALPHA[Private Alpha]
```

---

## 07. Workstation Qualification Strategy

Given your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM and 16 GB RAM, AMBIOS should qualify progressively rather than immediately loading a complete multi-agent intelligence stack.

| Qualification stage | Configuration |
|---|---|
| Q1 | Deterministic runtime without inference |
| Q2 | Small local model using CPU |
| Q3 | Small local model using Vulkan |
| Q4 | Quantized 7–8B model |
| Q5 | Local speech recognition |
| Q6 | Local speech synthesis |
| Q7 | Conversation and background assignment |
| Q8 | Researcher and reviewer sharing inference |
| Q9 | Desktop and voice coexistence |
| Q10 | Human workload coexistence |

The default external inference budget remains zero.

Actual model performance, GPU compatibility and desktop resource consumption remain unmeasured.

---

## 08. Consolidated Regression Strategy

Previous releases accumulated historical passing test results. Those results are useful evidence, but they cannot replace a fresh regression suite.

The recovered repository contains test coverage across:

| Test domain | Location |
|---|---|
| Desktop interface | FE-002 |
| Agent harness | FE-003 |
| Durable kernel | FE-004 |
| Governance and supervision | FE-005 |
| Voice interaction | FE-006 |
| Workforce coordination | FE-008 |
| Intelligence provider | FE-012 |
| Integrated execution | FE-017 |
| Canonical application | `services/core/` |

Each module should execute in an isolated test process to reduce interference between historical experiments and canonical implementations.

The consolidated qualification must distinguish passed, failed, timed-out, skipped and environment-blocked tests.

A release must not silently count skipped or historical tests as fresh passing evidence.

---

## 09. Release Quality Gates

| Gate | Requirement | Current status |
|---|---|---|
| QG-001 | Source archive integrity | Baseline extracted |
| QG-002 | Canonical imports and startup | Partial evidence |
| QG-003 | Consolidated regression | Pending |
| QG-004 | Actual model inference | Pending |
| QG-005 | Physical audio interaction | Pending |
| QG-006 | Desktop integration | Pending |
| QG-007 | Specialist coordination | Pending |
| QG-008 | Memory isolation | Pending |
| QG-009 | Independent execution isolation | Blocked |
| QG-010 | Integrated MVP scenario | Pending |
| QG-011 | Workstation resource benchmark | Pending |
| QG-012 | Sustained operation | Pending |

No private alpha designation should be issued until the essential quality gates have been satisfied.

---

## 10. Definition of Done

Every future implementation work package must provide:

| Deliverable | Requirement |
|---|---|
| Source code | Actual implementation |
| Automated tests | Relevant success and failure scenarios |
| Execution evidence | Fresh test output |
| Security analysis | Explicit trust boundaries |
| Integration | Connected to canonical architecture where applicable |
| Documentation | Reproducible setup and operation |
| Limitations | Unimplemented and unqualified behavior |
| Release archive | Downloadable, integrity-checked package |

An architecture document alone does not satisfy implementation completion.

---

## 11. Revised Release Sequence

| Release | Engineering objective |
|---|---|
| R039 | Architecture freeze and repository recovery |
| R040 | Consolidated regression and runtime hardening |
| R041 | Workstation diagnostics and intelligence adapters |
| R042 | Physical voice implementation |
| R043 | Ambient desktop implementation |
| R044 | Specialist registry and delegation |
| R045 | Researcher and reviewer integration |
| R046 | Governed memory and retrieval |
| R047 | Context Broker integration |
| R048 | Execution isolation qualification |
| R049 | Integrated MVP qualification |
| R050 | Linux packaging and private alpha readiness |

Release numbering represents the planned engineering sequence, not a guarantee that each phase will require exactly one iteration.

---

## 12. Engineering Status & Blockers

The R034 archive was successfully extracted and seven conversation tests were freshly executed. However, the attempt to launch the consolidated regression runner encountered a tool invocation error before execution.

Consequently:

- No consolidated regression result is available yet.
- No new R039 release archive has been packaged.
- R035–R038 remain implementation specifications.
- Physical microphone, GPU and inference qualification remain outstanding.
- No external packages or model weights were downloaded.
- No GitHub repository was modified.

I selected the implementation recovery sequence and MVP scope freeze without requesting individual approval for each engineering decision.

---

# Next Phase — AMB-R040
## Consolidated Regression, Runtime Hardening & Implementation Baseline

R040 should finish the incomplete repository qualification, identify actual failures and establish a reproducible engineering baseline.

The immediate priorities are running the recovered test modules, resolving canonical runtime defects, producing a regression report and packaging a verified release.

**No additional architectural expansion is necessary at this stage. The next meaningful milestone is working software supported by fresh execution evidence.**
