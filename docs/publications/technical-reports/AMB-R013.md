---
source_id: "AMB-R013"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-061-bbb2126e-170e-4b37-8f7b-9878b50f431a.md"
release_id: "R013"
---

# AMBIOS AI — AMB-R013
## Canonical Architecture, Technology Selection & Implementation Readiness Report

| Research metadata | Details |
|---|---|
| Research ID | `AMB-R013` |
| Phase | Research Consolidation → Technical Feasibility |
| Previous investigation | SA-014 — Cedar |
| Candidate registry | 250 provisional entries |
| Normalized registry | 229 records after known aliases |
| Initial candidate investigations | 14 |
| Production-qualified candidates | 0 |
| Document status | Proposed architecture baseline |
| Next phase | Executable feasibility experiments |

---

# 01. Executive Decision

AMBIOS has reached the point where further architectural expansion is more likely to delay development than improve the product.

We have investigated the major responsibilities necessary to realize the original vision:

- Ambient human–AI interaction.
- Persistent background assignments.
- Autonomous specialist workforces.
- Independent execution environments.
- Local and cloud intelligence.
- Durable memory and task state.
- Deterministic governance.
- Cross-device interaction.
- Evidence-backed deliverables.
- Workstation resource coexistence.

The next objective is to convert these responsibilities into **one coherent, executable system**.

AMBIOS should not become a collection of fourteen interconnected AI frameworks. It should own a relatively small control plane that selectively integrates qualified external components.

---

# 02. Canonical Product Identity

| Dimension | Definition |
|---|---|
| Product name | AMBIOS AI |
| Product category | Ambient Agentic Workspace |
| Technical category | Local-first Agentic Control Plane |
| User-facing metaphor | Personal AI workforce |
| Primary interface | Desktop tray and floating HUD |
| Interaction philosophy | Voice-native, text-capable, attention-efficient |
| Execution philosophy | Asynchronous and governed |
| Intelligence philosophy | Model-agnostic |
| Infrastructure philosophy | Local-first, not local-only |
| Workforce philosophy | Native and federated |
| Security philosophy | Explicit, bounded, revocable authority |
| Persistence philosophy | User-owned canonical state |
| Product positioning | Your AI workforce, under your control. |

### Core product thesis

AMBIOS enables humans to delegate meaningful work to an AI workforce without requiring them to remain inside a chat application, surrender control of their workstation or manually coordinate every step of an assignment.

This remains a product hypothesis requiring user validation.

---

# 03. The Fundamental Product Experience

Imagine you are developing software, playing a game, browsing the internet or doing something away from your workstation.

You speak through your microphone:

> “Ambios, investigate this repository, identify its architecture, assign someone to review the security concerns, and prepare an implementation plan.”

AMBIOS acknowledges the assignment.

Behind the scenes, it persists the objective, selects appropriate specialists, establishes restricted execution environments, performs research, reviews the results and prepares the deliverable.

You continue doing your own work.

Later, you ask:

> “How's the repository investigation going?”

AMBIOS responds using actual task state rather than inventing progress.

When the work is finished, AMBIOS notifies you and presents the verified deliverables.

This experience—not the number of agents, frameworks or integrations—is the primary architectural objective.

---

# 04. Research Consolidation

| Research ID | Subject | Consolidated responsibility |
|---|---|---|
| AMB-R001 | Ambient presence and realtime voice | Presence Engine |
| AMB-R002 | Agent harness and orchestration | Workforce Engine |
| AMB-R003 | Execution and isolation | Execution Gateway |
| AMB-R004 | Durable execution | Durable Task Kernel |
| AMB-R005 | Personal intelligence and memory | Context Broker and Memory |
| AMB-R006 | Governance and security | Governance Kernel |
| AMB-R007 | Desktop and mobile connectivity | Experience and Device Gateway |
| AMB-R008 | Model-agnostic intelligence | Intelligence Gateway |
| AMB-R009 | Assurance and reliability | Verification and Observability |
| AMB-R010 | Market validation | Product validation |
| AMB-R011 | Candidate rationalization | Feasibility planning |
| AMB-R012 | Engineering foundation | Project specifications |
| AMB-R013 | Architecture consolidation | Implementation baseline |

The previous research contains hundreds of provisional decisions and experiments.

Those records should remain available as research history, but they should not all become independent implementation requirements.

---

# 05. Architectural Principles

| ID | Principle | Architectural implication |
|---|---|---|
| INV-001 | Human authority | Agents operate under bounded authorization |
| INV-002 | Ambient accessibility | AMBIOS is available without opening a full application |
| INV-003 | Asynchronous execution | Conversations and assignments have independent lifecycles |
| INV-004 | Durable acceptance | Accepted assignments survive ordinary process failures |
| INV-005 | Model independence | Providers are replaceable |
| INV-006 | Runtime independence | External agent harnesses are replaceable |
| INV-007 | Canonical ownership | AMBIOS owns authoritative assignment state |
| INV-008 | Least privilege | Workers receive only necessary capabilities |
| INV-009 | Independent enforcement | Model reasoning cannot override security policy |
| INV-010 | Authority attenuation | Delegation cannot expand permissions |
| INV-011 | Physical desktop protection | Shared desktop interaction is exceptional |
| INV-012 | Resource coexistence | Human workloads retain priority |
| INV-013 | Local data ownership | Private state remains locally controlled by default |
| INV-014 | Verified completion | Completion requires acceptance evidence |
| INV-015 | Honest uncertainty | Unknown outcomes remain explicitly unknown |
| INV-016 | Minimal sufficient complexity | Add infrastructure only when justified |

These invariants should become the foundation of `CONTEXT.md`.

---

# 06. Canonical System Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph EXPERIENCE[Experience Layer]
        TRAY[System Tray]
        HUD[Floating HUD]
        VOICE[Voice Interface]
        CLI[CLI]
        MOBILE[Mobile Companion - Later]
    end

    HUMAN <--> EXPERIENCE

    subgraph CONTROL[AMBIOS Control Plane]
        CONV[Conversation Controller]
        COS[Chief of Staff]
        DTK[Durable Task Kernel]
        WF[Workforce Engine]
        CTX[Context Broker]
        GOV[Governance Kernel]
        AIG[Intelligence Gateway]
        VERIFY[Verification Engine]
        ATTENTION[Attention Manager]
    end

    EXPERIENCE <--> CONV
    CONV --> COS
    COS <--> DTK
    DTK --> WF
    WF --> CTX
    WF --> GOV
    WF --> AIG

    subgraph PROVIDERS[Replaceable Providers]
        NATIVE[Pydantic AI]
        EXTERNAL[External Agent Runtimes]
        LOCAL[llama.cpp]
        CLOUD[Cloud Intelligence]
        BROWSER[Playwright]
        TERMINAL[Restricted Terminal]
        WEBMCP[WebMCP]
    end

    AIG --> LOCAL
    AIG --> CLOUD

    GOV --> EXEC[Execution Gateway]
    EXEC --> NATIVE
    EXEC --> EXTERNAL
    EXEC --> BROWSER
    EXEC --> TERMINAL
    EXEC --> WEBMCP

    EXEC --> VERIFY
    VERIFY --> DTK
    DTK --> ATTENTION
    ATTENTION --> EXPERIENCE

    DTK <--> DB[(SQLite)]
    CTX <--> DB
    VERIFY --> ARTIFACTS[Local Artifact Store]
```

This diagram describes logical boundaries.

It does not prescribe a distributed microservice architecture.

---

# 07. Physical Deployment Architecture

The initial deployment should consist of a small number of independently managed processes.

```mermaid
flowchart TB
    subgraph WORKSTATION[Human Workstation]
        DESKTOP[ambios-desktop]
        DAEMON[ambiosd]
        VOICE[Voice Worker]
        WORKER[Restricted Execution Worker]
        INFERENCE[Optional Local Inference Server]

        DESKTOP <-->|Authenticated IPC| DAEMON
        VOICE <--> DAEMON
        DAEMON <--> WORKER
        DAEMON <--> INFERENCE

        DAEMON --> SQLITE[(SQLite)]
        DAEMON --> FILES[Artifact Storage]
        DAEMON --> KEYRING[OS Credential Store]
    end

    DAEMON --> CLOUD[Authorized External Providers]
```

| Process | Responsibility | MVP |
|---|---|---|
| `ambiosd` | Persistent control plane | Required |
| `ambios-desktop` | Tray, HUD and user interaction | Required |
| `ambiosctl` | Development and administrative CLI | Required |
| `ambios-worker` | Restricted execution | Required |
| Voice worker | Audio pipeline | Required for voice milestone |
| `llama-server` | Local inference | Optional provider |
| `ambios-companion` | Mobile interaction | Deferred |
| Remote relay | Cross-network connectivity | Deferred |

The desktop interface must be replaceable and independently restartable without destroying accepted assignments.

---

# 08. Architectural Style Selection

| Architecture | Decision | Reason |
|---|---|---|
| Modular monolith | Adopt | Low initial operational complexity |
| Hexagonal architecture | Selectively adopt | Replaceable external providers |
| Event-driven architecture | Adopt internally | Task lifecycle and notifications |
| Process isolation | Adopt | Failure and security boundaries |
| Plugin architecture | Adopt at defined interfaces | Runtime extensibility |
| Microservices | Defer | Unnecessary initial overhead |
| Kubernetes | Reject for MVP | Workstation deployment does not require it |
| Distributed consensus | Defer | No initial distributed ownership requirement |
| Full event sourcing | Defer | Current state plus durable events is sufficient |
| Multi-database architecture | Defer | SQLite is the initial baseline |

**Canonical architecture:** a modular local daemon with isolated workers, durable state and replaceable adapters.

---

# 09. Candidate Selection Matrix

## Primary and alternative technologies

| Responsibility | Primary candidate | Alternative | Status |
|---|---|---|---|
| Desktop framework | Tauri | Electron | Experiment |
| Desktop UI | React + TypeScript | Svelte | Proposed |
| Native desktop integration | Rust | Platform-specific implementation | Proposed |
| Core application | Python | Rust | Proposed |
| Native agent harness | Pydantic AI | OpenAI Agents SDK | Benchmark |
| Realtime voice | Pipecat | LiveKit Agents | Benchmark |
| Voice activity detection | Silero VAD | Transport-provided VAD | Experiment |
| Speech recognition | whisper.cpp | sherpa-onnx | Benchmark |
| Speech synthesis | Kokoro | Piper | Benchmark |
| Wake-word detection | openWakeWord | Push-to-talk only | Deferred |
| Local inference | llama.cpp | Ollama | Benchmark |
| GPU acceleration | Vulkan | HIP / ROCm | Hardware qualification |
| Browser execution | Playwright | Browser Use | Experiment |
| Engineering runtime | OpenCode | Goose | Experiment |
| Linux isolation | Bubblewrap | Rootless Podman | Security qualification |
| Durable persistence | SQLite | External durable runtime | Experiment |
| Text retrieval | SQLite FTS5 | Tantivy | Proposed |
| Vector retrieval | sqlite-vec | LanceDB | Deferred |
| Authorization | Minimal typed evaluator | Cedar | Comparative experiment |
| Credential storage | OS keyring | OpenBao | Proposed |
| Local IPC | Unix domain sockets | Authenticated loopback | Experiment |
| Observability | Structured events | OpenTelemetry | Incremental adoption |
| Remote connectivity | Private overlay network | Iroh / WebRTC | Deferred |

The primary column represents the leading experiment configuration, not a finalized production dependency list.

---

# 10. Original Five Repositories — Final Architectural Roles

These were the original references that inspired the expanded AMBIOS concept.

| Candidate | What AMBIOS should learn or reuse | What AMBIOS should avoid |
|---|---|---|
| Ruflo | Multi-agent coordination and federated orchestration | Mandatory dependency on its complete ecosystem |
| Agency Agents | Specialist profiles and reusable agent methodologies | Treating prompt-defined roles as security principals |
| Freefall | Ambient desktop interaction and human interruption patterns | Directly porting a macOS-specific application |
| NVIDIA NOCA | Independent computer execution environments | Assuming NVIDIA-oriented infrastructure is qualified on AMD |
| OpenUltron | Persistent presence and cross-device assistant experience | Forking an entire assistant without clear ownership boundaries |

These candidates are not five mandatory dependencies.

They are sources of architectural inspiration, reusable components and optional integrations.

---

# 11. Build vs. Adopt Strategy

AMBIOS should build the infrastructure that defines its unique product behavior and adopt infrastructure that already solves established technical problems.

| Component | Strategy | Reason |
|---|---|---|
| Chief of Staff | Build | Product-specific coordination |
| Durable Task Kernel | Build | Canonical assignment ownership |
| Workforce Registry | Build | Provider-independent specialist management |
| Agent execution loop | Adopt | Existing harnesses provide this |
| Model inference engine | Adopt | Foundation infrastructure already exists |
| Speech processing | Adopt | Avoid rebuilding STT and TTS |
| Presence experience | Build + Adapt | Product-specific interaction |
| Desktop shell infrastructure | Adopt | Existing cross-platform framework |
| Capability contracts | Build | Original AMBIOS governance identity |
| Authorization evaluation | Adopt or narrow custom implementation | Requires comparative qualification |
| Approval management | Build | Assignment-specific authority |
| OS isolation | Adopt | Existing operating-system mechanisms |
| Browser automation | Adopt | Existing mature browser tooling |
| Execution Gateway | Build | Universal enforcement boundary |
| Context Broker | Build | Cross-runtime context ownership |
| Personal memory | Build incrementally | Product-specific retention and access |
| Database engine | Adopt | SQLite |
| Verification Engine | Build | Product-specific completion semantics |
| Attention Manager | Build | Ambient interaction requirements |
| Device Gateway | Build + Adopt | Product-specific sessions over established transports |

AMBIOS should own the coordination and governance of intelligence—not rebuild intelligence infrastructure from scratch.

---

# 12. Dependency Admission Policy

Every new dependency must justify its existence.

```mermaid
flowchart TD
    NEED[Identified Product Requirement]
    EXISTING[Can Existing Components Satisfy It?]
    CANDIDATE[Evaluate Candidate]
    LICENSE[License Qualification]
    SECURITY[Security Qualification]
    TEST[Functional Experiment]
    COST[Complexity and Resource Assessment]
    ADOPT[Approve Dependency]
    REJECT[Reject or Defer]

    NEED --> EXISTING
    EXISTING -->|No| CANDIDATE
    EXISTING -->|Yes| REJECT
    CANDIDATE --> LICENSE
    LICENSE --> SECURITY
    SECURITY --> TEST
    TEST --> COST
    COST -->|Pass| ADOPT
    COST -->|Fail| REJECT
```

Dependencies should be evaluated against the existing eight qualification gates.

| Gate | Requirement |
|---|---|
| QG-001 | License compatibility |
| QG-002 | Platform compatibility |
| QG-003 | Security and trust boundaries |
| QG-004 | Supported integration interfaces |
| QG-005 | Resource consumption |
| QG-006 | Functional demonstration |
| QG-007 | Failure and cancellation behavior |
| QG-008 | Canonical ownership compatibility |

A high weighted candidate score cannot override a failed mandatory security or licensing gate.

---

# 13. Canonical Ownership Matrix

This matrix prevents external frameworks from competing for control of the same product state.

| Domain | Authoritative owner |
|---|---|
| Human objectives | AMBIOS |
| Conversation identity | AMBIOS |
| Assignment state | AMBIOS |
| Assignment scheduling | AMBIOS |
| Agent profile registry | AMBIOS |
| Delegated authority | AMBIOS |
| Capability contracts | AMBIOS |
| Approval records | AMBIOS |
| Resource budgets | AMBIOS |
| Personal memory | AMBIOS |
| Artifact metadata | AMBIOS |
| Verification results | AMBIOS |
| Device registration | AMBIOS |
| Model eligibility | AMBIOS |
| Native agent execution loop | Selected harness |
| External runtime internal state | Respective runtime |
| Model decoding | Inference provider |
| Speech recognition | STT provider |
| Speech synthesis | TTS provider |
| Browser process state | Browser execution adapter |
| OS resource isolation | Operating system and supervisor |

External runtimes may retain their own operational state, but AMBIOS must not depend on that state as the sole authoritative record of a human assignment.

---

# 14. Canonical Domain Model

```mermaid
erDiagram
    HUMAN ||--o{ CONVERSATION : initiates
    HUMAN ||--o{ ASSIGNMENT : delegates
    CONVERSATION ||--o{ ASSIGNMENT : submits
    ASSIGNMENT ||--o{ TASK_ATTEMPT : attempts
    ASSIGNMENT ||--o{ AGENT_RUN : coordinates
    AGENT_PROFILE ||--o{ AGENT_RUN : defines
    AGENT_RUN ||--o{ ACTION : proposes
    ASSIGNMENT ||--o{ CAPABILITY_LEASE : receives
    ACTION ||--o{ APPROVAL : requires
    ACTION ||--o{ DOMAIN_EVENT : produces
    ASSIGNMENT ||--o{ ARTIFACT : produces
    ASSIGNMENT ||--o{ VERIFICATION_RESULT : receives
```

| Entity | Responsibility |
|---|---|
| Conversation | Human interaction context |
| Assignment | Durable human objective |
| TaskAttempt | Retry or recovery attempt |
| AgentProfile | Specialist definition |
| AgentRun | Active specialist execution |
| Action | Proposed or executed operation |
| CapabilityLease | Scoped execution authority |
| Approval | Human authorization record |
| DomainEvent | Durable lifecycle event |
| Artifact | Produced deliverable |
| VerificationResult | Acceptance evidence |
| ResourceBudget | Authorized resource consumption |

### Terminology decision

Use **assignment** in the product experience and **task** as the initial engineering-domain representation.

A separate assignment hierarchy should only be introduced when the implementation requires it.

---

# 15. Conversation and Assignment Independence

```mermaid
flowchart LR
    subgraph CONVERSATION[Conversation Lifecycle]
        C1[Listening]
        C2[Processing]
        C3[Responding]
        C4[Idle]

        C1 --> C2 --> C3 --> C4
    end

    subgraph TASK[Assignment Lifecycle]
        T1[Accepted]
        T2[Queued]
        T3[Running]
        T4[Verifying]
        T5[Completed]

        T1 --> T2 --> T3 --> T4 --> T5
    end

    C2 --> T1
    T5 --> NOTIFICATION[Completion Notification]
```

The following operations must remain distinct.

| Human command | Intended effect |
|---|---|
| Stop talking | Stop speech output |
| Stop listening | Disable active audio capture |
| End conversation | Close conversational session |
| Pause research | Pause the identified assignment where supported |
| Cancel research | Revoke assignment execution authority |
| Stop everything | Trigger global emergency control |

This distinction is essential to natural ambient interaction.

---

# 16. Canonical Task State Machine

The previous research proposed a relatively large task lifecycle.

For the MVP, simplify it.

```mermaid
stateDiagram-v2
    [*] --> Submitted
    Submitted --> Rejected
    Submitted --> Queued

    Queued --> Running
    Queued --> Cancelled

    Running --> AwaitingApproval
    AwaitingApproval --> Running

    Running --> Waiting
    Waiting --> Running

    Running --> Recovering
    Recovering --> Running
    Recovering --> AwaitingIntervention

    Running --> Verifying
    Verifying --> Running
    Verifying --> Completed
    Verifying --> Failed

    Running --> Cancelling
    AwaitingApproval --> Cancelling
    Waiting --> Cancelling
    Cancelling --> Cancelled

    Running --> Failed

    Completed --> [*]
    Failed --> [*]
