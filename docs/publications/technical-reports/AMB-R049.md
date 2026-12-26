---
source_id: "AMB-R049"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-024-bbb213f6-c393-4e73-853a-ce8691cba9e8.md"
release_id: "R049"
---

# AMBIOS AI — AMB-R049
## Integrated Ambient Workforce MVP

| Metadata | Status |
|---|---|
| Release ID | `AMB-R049` |
| Previous release | R048 |
| Work packages | WP-014 / WP-015 |
| Canonical memory integration | 🟢 Implemented |
| Assignment-scoped context retrieval | 🟢 Implemented |
| Explicit artifact retention | 🟢 Tested |
| Actual desktop-to-daemon integration | 🟢 Tested |
| Background assignment independence | 🟢 Tested |
| Consolidated regression | **204 passing tests recorded** |
| Test modules | **31/31 recorded passing** |
| Independent OS isolation | 🔴 Blocked |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

R049 marks the transition from developing individual subsystems to integrating them into a functioning AMBIOS prototype.

We now have a reproducible desktop-to-daemon workflow that supports authorized repository investigation, background execution, specialist coordination, deterministic review, persistent artifacts and explicitly retained organizational knowledge.

**This is a trusted-worker MVP, not yet a fully autonomous or production-ready AI workforce.**

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the accumulated implementation through R048, the new integration components and consolidated regression evidence.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Updated canonical daemon | :chatgpt-content-reference{index="2"} |
| Memory integration tests | :chatgpt-content-reference{index="3"} |
| Desktop integration tests | :chatgpt-content-reference{index="4"} |
| Consolidated regression results | :chatgpt-content-reference{index="5"} |
| Regression execution log | :chatgpt-content-reference{index="6"} |
| MVP documentation | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

## 02. AMBIOS Integrated System Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph INTERACTION[Ambient Interaction Layer]
        MIC[Microphone Gateway]
        HUD[Desktop HUD]
        CLI[Command Line]
        CONV[Conversational Gateway]
    end

    subgraph CONTROL[Canonical Control Plane]
        IPC[Local IPC]
        GOV[Capability Gateway]
        DAEMON[AMBIOS Daemon]
        KERNEL[Durable Task Kernel]
        REGISTRY[Specialist Registry]
        BUDGET[Execution Budget]
    end

    subgraph WORKFORCE[Logical Workforce]
        COS[Chief of Staff]
        RES[Research Specialist]
        REV[Quality Reviewer]
    end

    subgraph KNOWLEDGE[Organizational Knowledge]
        ARTIFACT[Accepted Artifacts]
        MEMORY[Memory Kernel]
        FTS[FTS5 Retrieval]
        CONTEXT[Context Broker]
    end

    subgraph EXECUTION[Trusted Execution]
        SNAPSHOT[Sealed Evidence]
        WORKER[Managed Subprocess]
        MODEL[Optional Local Model]
    end

    HUMAN --> MIC
    HUMAN --> HUD
    HUMAN --> CLI
    MIC --> CONV
    HUD --> CONV
    CONV --> IPC
    CLI --> IPC

    IPC --> GOV
    GOV --> DAEMON
    DAEMON --> KERNEL
    DAEMON --> REGISTRY
    DAEMON --> BUDGET

    REGISTRY --> COS
    COS --> RES
    RES --> REV

    RES --> WORKER
    REV --> WORKER
    SNAPSHOT --> WORKER
    WORKER -. Optional .-> MODEL

    REV --> ARTIFACT
    ARTIFACT -->|Explicit retention| MEMORY
    MEMORY --> FTS
    FTS --> CONTEXT
    CONTEXT -->|Local operator retrieval| IPC
    CONTEXT -. Future integration .-> COS

    KERNEL --> HUD
```

The architecture now contains working implementations of the major foundational layers.

The remaining challenge is completing the connections between these layers, qualifying real intelligence providers and establishing independently enforced execution isolation.

---

## 03. Implementation Coverage

| ID | Component | R049 status |
|---|---|---|
| MVP-001 | Consolidated runtime configuration | Partial |
| MVP-002 | Unified launch entry point | Pending |
| MVP-003 | Canonical memory access | Implemented — operator boundary |
| MVP-004 | Context Broker IPC integration | Implemented |
| MVP-005 | Explicit memory retention | Tested |
| MVP-006 | Persisted context provenance | Pending |
| MVP-007 | Workforce activity visibility | Existing lifecycle events |
| MVP-008 | Trusted-worker execution policy | Existing restricted dispatcher |
| MVP-009 | Completion notifications | Existing HUD implementation |
| MVP-010 | Consolidated regression | 204 passing tests recorded |
| MVP-011 | Actual daemon and HUD integration | Tested |
| MVP-012 | End-to-end repository investigation | Deterministic baseline tested |
| MVP-013 | Cancellation and failure qualification | Regression coverage |
| MVP-014 | Actual workstation inference | Hardware dependent |
| MVP-015 | Physical voice qualification | Hardware dependent |
| MVP-016 | Independent isolation | Blocked |

---

# 04. Canonical Memory Integration

Previously, the Memory Kernel and Context Broker were standalone subsystems.

R049 exposes controlled memory operations through the canonical daemon.

```mermaid
flowchart TD
    OPERATOR[Local Operator]
    IPC[Canonical IPC]
    TASK[Resolve Existing Assignment]
    SCOPE[Derive Assignment Scope]
    AUTH{Explicit Authorization}
    OP{Memory Operation}

    OPERATOR --> IPC
    IPC --> TASK
    TASK --> SCOPE
    SCOPE --> AUTH

    AUTH -->|Denied| REJECT[Reject]
    AUTH -->|Accepted| OP

    OP --> RETAIN[Retain Accepted Report]
    OP --> SEARCH[Retrieve Context]
    OP --> DELETE[Delete Memory]

    RETAIN --> MEMORY[(SQLite Memory)]
    SEARCH --> MEMORY
    DELETE --> MEMORY
```

### New canonical operations

| Operation | Responsibility |
|---|---|
| `memory_retain` | Explicitly retain an accepted assignment report |
| `memory_context` | Retrieve relevant assignment-scoped knowledge |
| `memory_delete` | Logically delete a retained memory record |

The daemon derives the memory scope from the canonical task identity.

Unlike the standalone Context Broker, the IPC caller cannot directly supply arbitrary memory scope strings.

However, the existing same-user IPC trust model remains. This is not independent specialist authentication or per-task human access control.

---

## 05. Explicit Organizational Learning

AMBIOS must not automatically remember everything it observes.

R049 introduces an explicit artifact-retention workflow.

```mermaid
stateDiagram-v2
    [*] --> Assignment
    Assignment --> Research
    Research --> Review
    Review --> AcceptedArtifact
    AcceptedArtifact --> RetentionRequested
    RetentionRequested --> RetainedMemory: Authorized
    RetentionRequested --> ArtifactOnly: Declined
    RetainedMemory --> SearchableKnowledge
    SearchableKnowledge --> Deleted
    SearchableKnowledge --> Expired
```

### Retention requirements

| Requirement | Enforcement |
|---|---|
| Assignment exists | Required |
| Assignment completed | Required |
| Artifact exists | Required |
| Artifact belongs to assignment | Required |
| Explicit retention authorization | Required |
| Valid retention duration | Required |
| Memory content within size limit | Required |
| Automatic retention | Disabled |

### Example retention request

```json
{
  "op": "memory_retain",
  "task": "<task-id>",
  "artifact": "<artifact-id>",
  "ttl": 3600,
  "authorized": true
}
```

The runtime retains the accepted report with an artifact provenance reference.

The resulting knowledge remains classified as provisional rather than automatically becoming verified organizational fact.

---

## 06. Assignment-Scoped Context Retrieval

Once an accepted report has been retained, it becomes searchable through the Context Broker.

```json
{
  "op": "memory_context",
  "task": "<task-id>",
  "query": "SQLite architecture",
  "authorized": true
}
```

### Retrieval pipeline

```mermaid
flowchart LR
    REQUEST[Context Request]
    TASK[Resolve Task]
    SCOPE[Assignment Scope]
    FTS[FTS5 Search]
    FILTER[Lifecycle Filtering]
    RANK[Relevance Ranking]
    BUDGET[Byte Budget]
    PACKET[Context and Manifest]

    REQUEST --> TASK
    TASK --> SCOPE
    SCOPE --> FTS
    FTS --> FILTER
    FILTER --> RANK
    RANK --> BUDGET
    BUDGET --> PACKET
```

| Property | R049 behavior |
|---|---|
| Scope derivation | Canonical task identity |
| Retrieval engine | SQLite FTS5 |
| Ranking | Deterministic matched-term relevance |
| Context budget | 8,192 bytes by default |
| Provenance | Included |
| Expired memory | Excluded |
| Deleted memory | Excluded |
| External transmission | None |
| Automatic model injection | Disabled |
| Cross-assignment knowledge sharing | Not implemented |

The context is returned locally to the operator. It is not yet automatically consumed by the Chief of Staff or other specialists.

---

# 07. Actual Desktop-to-Daemon Integration

One of the most important tests in R049 connects the actual Tkinter desktop interface to the actual AMBIOS daemon.

Earlier HUD tests primarily used mocked IPC responses.

The new integration test uses:

| Component | Execution method |
|---|---|
| Desktop interface | Actual Tkinter |
| Display environment | Xvfb |
| Canonical daemon | Actual subprocess |
| Communication | Actual Unix socket |
| Repository | Synthetic local source file |
| Authorization dialogs | Mocked confirmation responses |
| Task persistence | Actual SQLite |
| Evidence capture | Actual sealed snapshot |
| Research worker | Actual subprocess |
| Review worker | Actual subprocess |
| Artifact acceptance | Actual canonical runtime |

### Tested workflow

```mermaid
sequenceDiagram
    participant H as Desktop HUD
    participant D as Canonical Daemon
    participant K as Durable Kernel
    participant R as Researcher
    participant Q as Reviewer

    H->>D: Submit authorized repository inspection
    D->>K: Persist assignment
    D-->>H: Return task identity

    Note over H: Desktop interface closes

    D->>R: Execute research
    R-->>D: Candidate inventory
    D->>Q: Execute verification
    Q-->>D: Matching inventory

    D->>K: Persist accepted artifact

    Note over D,K: Daemon remains operational
```

### Actual result

```text
test_real_daemon_hud ... ok

----------------------------------------------------------------------
Ran 1 test in 4.850s

OK
```

This establishes that closing the desktop interface does not automatically terminate an accepted background assignment.

That is a foundational requirement for your original ambient workforce vision: interacting with AMBIOS while continuing other activities on your computer.

---

## 08. Runtime Security Transparency

The canonical daemon now explicitly reports its execution assurance.

Its health response includes:

```json
{
  "mode": "sealed-repository",
  "assurance": "A2-mediated-trusted-workers",
  "independent_isolation": false
}
```

### Execution policy

| Execution capability | R049 status |
|---|---|
| Trusted repository inspection | Enabled |
| Deterministic source inventory | Enabled |
| Deterministic review | Enabled |
| Authorized local model analysis | Existing optional capability |
| Local memory retrieval | Enabled |
| Arbitrary shell execution | Not exposed |
| Model-generated code execution | Not exposed |
| Unrestricted filesystem access | Not exposed through assignment API |
| Third-party autonomous agent execution | Not enabled |
| Independently isolated execution | Not qualified |

Application-level mediation does not mean the underlying worker process is independently prevented from accessing all unrelated host resources.

AMBIOS must continue using trusted built-in workers until R048's isolation blocker is resolved.

---

# 09. Flagship MVP Validation

## AMB-EVAL-AMBIENT-001

The original target scenario:

> Ambios, investigate this repository, identify its architecture and potential security concerns, assign a reviewer, and prepare a report. Let me know when it is finished.

### Current qualification

| Acceptance requirement | Result |
|---|---|
| Accept text-based assignment | PASS |
| Present repository authorization | PASS — simulated confirmation |
| Persist assignment before acknowledgement | PASS |
| Continue after interface closure | PASS |
| Capture explicitly selected source files | PASS |
| Generate specialist delegation plan | PASS |
| Execute research stage | PASS |
| Execute review stage | PASS |
| Produce persistent artifact | PASS |
| Retrieve artifact through IPC | PASS |
| Explicitly retain accepted report | PASS |
| Retrieve assignment-scoped memory | PASS |
| Prevent cross-assignment retrieval | PASS — scope filtering |
| Cancel active assignment | Existing regression passed |
| Actual microphone input | Pending |
| Actual language-model reasoning | Pending |
| Independent semantic review | Pending |
| Context-aware autonomous reasoning | Pending |
| Independent host isolation | Blocked |
| Workstation coexistence benchmark | Pending |

The deterministic repository investigation workflow is operational. A complete natural-language, voice-driven, context-aware investigation has not yet been demonstrated.

---

# 10. Consolidated Regression Qualification

Rather than simply adding historical test counts together, R049 reruns the discovered test modules across the accumulated project.

The regression runner was updated to support the additional Tkinter HUD integration tests under Xvfb.

## Recorded results

| Metric | Result |
|---|---:|
| Discovered test modules | 31 |
| Modules with recorded passing results | 31 |
| Modules with recorded failures | 0 |
| Total passing tests recorded | **204** |
| Archive integrity errors | 0 |

### Selected subsystem results

| Subsystem | Recorded passing tests |
|---|---:|
| Workforce registry | 10 |
| Workforce runtime | 3 |
| Memory Kernel | 10 |
| Context Broker | 12 |
| Voice Gateway | 8 |
| Ambient HUD | 6 |
| Isolation qualification | 6 |
| New MVP memory integration | 1 |
| New MVP desktop integration | 1 |
| Remaining historical and canonical modules | 147 |
| **Total** | **204** |

### New memory integration test

The new integration test verifies:

- Explicit authorization is required before retaining an artifact.
- An accepted report can be retained and retrieved.
- A different assignment cannot retrieve the retained report through its own scope.
- Invalid artifact-to-assignment retention is rejected.
- Logical deletion removes the record from subsequent retrieval.
- Runtime health does not claim independent isolation.

```text
test_retention_context ... ok

----------------------------------------------------------------------
Ran 1 test in 5.152s

OK
```

### Qualification caveat

The outer regression tool invocation reported a timeout despite the results file containing passing records for all 31 discovered modules.

I independently checked the results file and confirmed that all 31 modules were represented, totaling 204 tests with no recorded failures.

The final runner process exit status was not confirmed. Therefore, the evidence supports **204 recorded passing tests**, but not an unqualified claim of a clean regression command exit.

---

# 11. Running AMBIOS Locally

The current release can be demonstrated without downloading a language model or purchasing API credits.

## Step 1 — Extract the project

```bash
unzip ambios-r049.zip
cd ambios-r049
```

## Step 2 — Install basic desktop prerequisites

For Ubuntu, if these packages are not already installed:

```bash
sudo apt update
sudo apt install python3 python3-tk xvfb unzip
```

## Step 3 — Start the canonical daemon

```bash
python3 services/core/ambiosd.py \
  serve /tmp/ambios-private
```

The daemon remains active independently of the desktop interface.

## Step 4 — Launch the ambient HUD

In another terminal:

```bash
python3 services/desktop/ambient_hud.py \
  /tmp/ambios-private
```

## Step 5 — Submit an investigation

Enter an objective such as:

```text
Investigate this repository and identify architectural references.
```

Select **Inspect**, provide the absolute repository path and specify the files to inspect.

For example:

```json
[
  "main.py",
  "README.md"
]
```

Review the proposed contract and authorize the read-only operation.

## Step 6 — Continue your own work

After receiving the task identity, you can close the HUD without intentionally stopping the daemon.

The daemon continues processing the accepted assignment.

## Step 7 — Retrieve the result

Reopen the HUD and use the Artifact action with the task identity.

Alternatively, retrieve it through the canonical CLI:

```bash
python3 services/core/ambiosd.py \
  request /tmp/ambios-private \
  '{"op":"artifacts","task":"TASK_ID"}'
```

The artifact includes the deterministic source inventory, report, evidence digest and workforce metadata.

---

## 12. Retaining Assignment Knowledge

After retrieving the artifact, use its identifier to retain the report.

```bash
python3 services/core/ambiosd.py \
  request /tmp/ambios-private \
  '{
    "op":"memory_retain",
    "task":"TASK_ID",
    "artifact":"ARTIFACT_ID",
    "ttl":86400,
    "authorized":true
  }'
```

Search the retained knowledge:

```bash
python3 services/core/ambiosd.py \
  request /tmp/ambios-private \
  '{
    "op":"memory_context",
    "task":"TASK_ID",
    "query":"architecture",
    "authorized":true
  }'
```

Delete a retained record:

```bash
python3 services/core/ambiosd.py \
  request /tmp/ambios-private \
  '{
    "op":"memory_delete",
    "task":"TASK_ID",
    "record":"MEMORY_ID",
    "authorized":true
  }'
```

These operations are currently available through local IPC, not dedicated HUD memory-management controls.

---

# 13. Updated Repository Structure

```text
ambios-r049/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── services/
│   ├── core/
│   │   ├── ambiosd.py                 # UPDATED
│   │   ├── ambiosctl.py
│   │   ├── conversation.py
│   │   ├── intelligence.py
│   │   ├── test_mvp_memory.py          # NEW
│   │   ├── mvp-memory-results.txt      # NEW
│   │   └── MVP.md                      # NEW
│   │
│   ├── desktop/
│   │   ├── ambient_hud.py
│   │   └── test_mvp_hud.py             # NEW
│   │
│   ├── voice/
│   │   └── voice_gateway.py
│   │
│   ├── workforce/
│   │   ├── registry.py
│   │   └── profiles.json
│   │
│   ├── memory/
│   │   ├── memory_kernel.py
│   │   └── context_broker.py
│   │
│   └── isolation/
│       └── isolation_probe.py
│
├── qualification/
│   ├── regression.py                  # UPDATED
│   ├── results.json                   # UPDATED
│   ├── r040-results.json              # PRESERVED
│   ├── r049-run.txt                   # NEW
│   ├── logs/
│   └── inference/
│
├── experiments/
└── docs/
```

---

# 14. Product Readiness Dashboard

| Subsystem | Readiness |
|---|---|
| Durable Task Kernel | 🟢 Tested |
| Capability Gateway | 🟢 Tested |
| Execution Supervisor | 🟢 Trusted-worker baseline |
| Canonical daemon | 🟢 Integrated |
| Evidence Broker | 🟢 Tested |
| Conversational Gateway | 🟢 Fixture tested |
| Ambient Desktop HUD | 🟢 Integration tested |
| Background execution independence | 🟢 Tested |
| Native Specialist Registry | 🟢 Tested |
| Workforce coordination | 🟢 Deterministic baseline |
| Execution-time model budget | 🟢 Tested |
| Governed Memory Kernel | 🟢 Tested |
| Full-text retrieval | 🟢 Tested |
| Context Broker | 🟢 Integrated operator access |
| Explicit artifact retention | 🟢 Tested |
| Actual local model intelligence | 🟡 Pending |
| Physical voice interaction | 🟡 Pending |
| Autonomous specialist reasoning | 🟡 Pending |
| Independent semantic review | 🟡 Pending |
| Independent OS isolation | 🔴 Blocked |
| Tauri production desktop shell | ⚪ Pending |
| Mobile companion | ⚪ Pending |
| Linux packaging | 🔵 Next |
| Private alpha | ⚪ Not yet qualified |

---

## 15. What AMBIOS Can Actually Do Now

| Capability | Available now? |
|---|---|
| Accept manually
