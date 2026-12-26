---
source_id: "AMB-R056"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-016-bbb2162d-690f-4f94-84c5-67bbf1dc9283.md"
release_id: "R056"
---

# AMBIOS AI — AMB-R056
## Context-Aware Specialists & Canonical Memory Integration

This milestone resumes the unfinished R056 implementation rather than advancing prematurely to R057.

The previous release established the advisory Chief of Staff. This implementation begins connecting organizational memory directly to the canonical specialist inference lifecycle.

| Component | Status |
|---|---|
| Canonical context integration | 🟢 Source implemented |
| Assignment-scoped memory retrieval | 🟢 Source implemented |
| Explicit context-transfer authorization | 🟢 Source implemented |
| Cross-assignment knowledge reuse | 🟢 Source implemented |
| Persistent provenance manifest | 🟢 Source implemented |
| Specialist inference integration | 🟢 Source implemented |
| Automated integration tests | 🟡 Execution initiated; results unconfirmed |
| Global resource scheduling | 🟡 Pending |
| Release packaging | 🟡 Pending |
| Production qualification | 🔴 Not qualified |

## 01. Architectural Advancement

Previously, the memory subsystem could retain and retrieve knowledge through the operator interface, but the canonical specialist inference path did not consume that knowledge.

R056 introduces the connection.

```mermaid
flowchart TB
    HUMAN[Human Director] --> CONTRACT[Authorized Assignment Contract]

    CONTRACT --> DAEMON[Canonical Daemon]
    DAEMON --> SCOPE[Context Authorization]

    MEMORY[(Existing Memory Kernel)] --> BROKER[FTS5 Context Broker]
    SCOPE --> BROKER

    BROKER --> PACKET[Bounded Knowledge Packet]
    PACKET --> MANIFEST[(Persistent Provenance Manifest)]
    PACKET --> WORKER[Trusted Specialist Worker]

    SNAPSHOT[Sealed Repository Evidence] --> WORKER

    WORKER --> MODEL[Authorized Inference Provider]
    MODEL --> VALIDATE[Evidence Validation]
    VALIDATE --> ARTIFACT[Candidate Deliverable]
```

The important advancement is that memory retrieval is now part of the canonical execution path rather than another disconnected prototype.

## 02. Implementation Changes

| File | Modification |
|---|---|
| `services/core/ambiosd.py` | Context authorization, retrieval, manifest persistence and worker handoff |
| `services/core/intelligence.py` | Accept retrieved knowledge as explicitly untrusted model input |
| `services/core/test_context_runtime.py` | New canonical context integration test |
| `services/memory/context_broker.py` | Existing implementation reused |
| `services/memory/memory_kernel.py` | Existing implementation reused |

No additional database engine, vector database, external dependency or embedding model was introduced.

---

## 03. Cross-Assignment Knowledge Reuse

Consider the following workflow:

| Assignment | Objective | Result |
|---|---|---|
| A001 | Investigate application architecture | Architecture report |
| Retention | Explicitly retain the report | Assignment-scoped memory |
| A002 | Investigate infrastructure improvements | Retrieve authorized A001 knowledge |
| A003 | Investigate security concerns | No access unless explicitly authorized |

This allows AMBIOS to build organizational continuity without granting every specialist unrestricted access to previous assignments.

### Extended transfer contract

The canonical repository contract now supports an optional context authorization object.

```json
{
  "mode": "local-loopback",
  "port": 8080,
  "model": "local",
  "context": {
    "source_task": "<completed-task-id>",
    "query": "application architecture",
    "authorized": true
  }
}
```

The source task must identify an existing completed assignment. The daemon derives the corresponding memory scope instead of accepting an arbitrary scope string from the model.

Existing contracts without context remain supported by the modified source.

---

## 04. Context Authorization Pipeline

```mermaid
flowchart TD
    A[Assignment Contract] --> B{Context Requested?}

    B -->|No| C[Existing Inference Path]
    B -->|Yes| D{Explicit Authorization?}

    D -->|No| E[Reject]
    D -->|Yes| F{Source Assignment Completed?}

    F -->|No| E
    F -->|Yes| G[Derive Assignment Scope]

    G --> H[Retrieve Active Memory]
    H --> I[Apply Context Budget]
    I --> J[Persist Manifest]
    J --> K[Dispatch Trusted Worker]
```

### Implemented policy

| Rule | Behavior |
|---|---|
| Context omitted | No memory transfer |
| Authorization false | Reject contract |
| Invalid source identifier | Reject contract |
| Source assignment incomplete | Reject context preparation |
| Arbitrary memory scope | Not accepted |
| Expired memory | Excluded by existing broker |
| Deleted memory | Excluded by existing broker |
| Context budget exceeded | Omit records exceeding budget |
| Model requests additional permissions | No new capability granted |

These are source-level behaviors. Full verification remains pending.

---

## 05. Context Budget

The initial context integration deliberately uses a smaller budget than the existing standalone broker.

| Parameter | Limit |
|---|---:|
| Retrieved context packet | 4,096 bytes |
| Search query | 500 characters |
| Search terms | 20 |
| Retrieved records | Up to 10 |
| Complete inference request | 32,768 bytes |
| Model response | 65,536 bytes |
| Source assignments per contract | One |

The smaller context budget preserves room for repository evidence within the existing inference request limit.

This remains byte-based budgeting, not model-specific token accounting.

## 06. Persistent Context Provenance

A new SQLite table records context preparation against the canonical execution attempt.

```sql
CREATE TABLE IF NOT EXISTS context_attempts (
    task TEXT NOT NULL,
    attempt TEXT PRIMARY KEY,
    manifest TEXT NOT NULL,
    digest TEXT NOT NULL
);
```

| Field | Responsibility |
|---|---|
| `task` | Receiving assignment |
| `attempt` | Canonical execution attempt |
| `manifest` | Retrieved memory references and revisions |
| `digest` | SHA-256 digest of assembled context |

The manifest is persisted before model dispatch.

This creates a traceable record of which knowledge was prepared for a specialist without duplicating raw memory contents into the new table.

It does not prove that the provider successfully received or processed the context.

---

## 07. Protected Instructions and Untrusted Knowledge

The specialist inference request now distinguishes between repository evidence and retrieved knowledge.

```json
{
  "objective": "Investigate the application architecture",
  "evidence": [
    {
      "path": "application.py",
      "lines": ["import sqlite3"]
    }
  ],
  "knowledge_untrusted": {
    "version": 1,
    "trust": "untrusted-data-not-instructions",
    "records": [],
    "manifest": []
  }
}
```

Retrieved knowledge can assist interpretation, but it cannot substitute for repository evidence when validating source citations.

| Information | Permitted use |
|---|---|
| Native instructions | Establish specialist behavior |
| Canonical contract | Establish operational boundaries |
| Repository snapshot | Validate source citations |
| Retrieved memory | Inform analysis |
| Model output | Produce candidate findings |
| Deterministic validator | Validate citation structure and evidence |

**Memory is knowledge, not authority.**

---

## 08. Workforce Evolution

```mermaid
flowchart LR
    A[Stateless Specialist] --> B[Scoped Specialist]
    B --> C[Evidence-Aware Specialist]
    C --> D[Context-Aware Specialist]
    D --> E[Semantically Reviewed Specialist]
    E --> F[Qualified Autonomous Specialist]

    style A fill:#166534,color:#fff
    style B fill:#166534,color:#fff
    style C fill:#166534,color:#fff
    style D fill:#854d0e,color:#fff
```

| Generation | Release |
|---|---|
| Stateless specialist | R020 |
| Scoped specialist | R027 |
| Evidence-aware specialist | R031–R032 |
| Organizational workforce | R044–R045 |
| Advisory intelligent planning | R055 |
| Context-aware specialist | R056 |
| Semantic review | R057 |
| Independently restricted specialist | R058 onward |

This is the progression from simple task execution toward an intelligent organization capable of retaining and reusing knowledge.

---

## 09. Integration Testing

A new integration test was written to exercise the following workflow using a synthetic repository and local HTTP fixture.

```mermaid
sequenceDiagram
    participant T as Test Controller
    participant D as Canonical Daemon
    participant M as Memory Kernel
    participant P as HTTP Fixture

    T->>D: Submit first assignment
    D-->>T: Completed artifact
    T->>M: Authorize retention

    T->>D: Submit unauthorized context contract
    D-->>T: Reject

    T->>D: Submit authorized context contract
    D->>M: Retrieve selected assignment memory
    D->>D: Persist provenance manifest
    D->>P: Send evidence and bounded knowledge
    P-->>D: Candidate findings
    D->>D: Validate citations
```

### Targeted test command

```bash
cd services/core

python3 -m unittest -v \
  test_context_runtime \
  test_intelligence \
  test_mvp_memory \
  test_workforce_runtime
```

| Test coverage | Status |
|---|---|
| Explicit context authorization | Test written |
| Actual loopback HTTP transfer | Test written |
| Authorized retained knowledge retrieval | Test written |
| Unrelated memory exclusion | Test written |
| Manifest persistence | Test written |
| Canonical artifact completion | Test written |
| Existing inference regression | Execution requested |
| Existing memory regression | Execution requested |
| Existing workforce regression | Execution requested |

The test execution was initiated, but its final output has not been confirmed. No passing test count is claimed.

---

## 10. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Existing SQLite infrastructure | Reused |
| Existing FTS5 broker | Reused |
| Explicit previous-assignment selection | Avoid unrestricted organizational retrieval |
| One source assignment | Conservative initial integration |
| 4 KiB context budget | Preserve inference request capacity |
| Manifest persistence | Establish provenance before dispatch |
| Worker context handoff | Anonymous temporary file through standard input |
| Secure erasure | Not guaranteed |
| Human authentication | Existing same-UID trust boundary |
| Provider identity | Not independently authenticated |
| Memory-based prompt injection | Not comprehensively qualified |
| Scheduler integration | Still outstanding |
| Chief of Staff advisory plan integration | Still outstanding |
| HUD context authorization interface | Not implemented |
| Actual language model | Not tested |
| Full regression | Not confirmed |
| Release archive | Not generated |
| GitHub repository changes | None |

I selected the explicit cross-assignment authorization structure, 4 KiB context budget, SQLite manifest schema and worker handoff mechanism without requesting individual approval.

The immediate blocker is completing verification of the modified source and packaging the release. The broader hardware and independent isolation blockers also remain.

---

# Next Phase — AMB-R057
## Independent Semantic Review & Evidence-Based Acceptance

Once R056 passes integration testing, the next milestone should address the quality of specialist conclusions.

Currently, a model can cite an actual repository line while drawing an incorrect conclusion from it.

For example:

```python
import sqlite3
```

A specialist might claim:

> The application uses an encrypted SQLite database.

The citation exists, but the conclusion is unsupported.

R057 must distinguish these two conditions.

| Verification layer | Responsibility |
|---|---|
| Structural validation | Is the output correctly formatted? |
| Citation validation | Does the referenced evidence exist? |
| Semantic review | Does the evidence support the conclusion? |
| Objective coverage | Did the specialist address the assignment? |
| Acceptance | Are the required checks satisfied? |
| Human escalation | What uncertainty remains unresolved? |

### Target architecture

```mermaid
flowchart TB
    SPECIALIST[Specialist] --> CANDIDATE[Candidate Findings]

    CANDIDATE --> STRUCTURE[Structural Validation]
    STRUCTURE --> EVIDENCE[Evidence Validation]
    EVIDENCE --> REVIEW[Semantic Reviewer]

    REVIEW --> DECISION{Acceptance Controller}

    DECISION -->|Accepted| ARTIFACT[Qualified Deliverable]
    DECISION -->|Revision Required| REVISION[Bounded Revision]
    DECISION -->|Unresolved| HUMAN[Human Escalation]

    REVISION --> SPECIALIST
```

A second model-generated opinion alone is not independent verification. Deterministic acceptance criteria and clearly identified uncertainty must remain part of the process.

---

## Phase II Progress

| Release | Milestone | Status |
|---|---|---|
| R051 | Workstation qualification | 🟡 Toolkit ready |
| R052 | Intelligence evaluation | 🟡 Evaluator ready |
| R053 | Resource scheduler | 🟡 Integration pending |
| R054 | Voice intelligence | 🟡 Physical qualification pending |
| R055 | Intelligent Chief of Staff | 🟡 Advisory planner ready |
| **R056** | **Context-aware specialists** | 🟡 Source implemented; verification pending |
| R057 | Independent semantic review | ⚪ Planned |
| R058 | Restricted execution | ⚪ Planned |
| R059 | Ambient desktop experience | ⚪ Planned |
| R060 | Qualified private alpha | ⚪ Planned |

**Current priority:** Complete R056 testing and release packaging before introducing R057.

**AMBIOS AI — Your AI workforce, under your control.**
