---
source_id: "AMB-R032"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-042-bbb21338-b7bf-43a1-828e-1502b4750d15.md"
release_id: "R032"
---

# AMBIOS AI — AMB-R032
## Intelligence Activation & Governed Model Integration

| Metadata | Status |
|---|---|
| Research ID | `AMB-R032` |
| Project version | Foundation v0.19 |
| Previous phase | Canonical Runtime Consolidation |
| Current phase | Intelligence Activation |
| Primary experiments | FE-003 / FE-008 / FE-012 / FE-017 |
| New automated tests | **2/2 passed** |
| Intelligence transport integration | Implemented |
| Explicit inference authorization | Implemented |
| Evidence citation validation | Implemented |
| Actual language model inference | Pending |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="5"}**

This release connects the canonical AMBIOS runtime to an OpenAI-compatible local inference endpoint while preserving deterministic governance and completion authority.

| Deliverable | File |
|---|---|
| Intelligence Gateway | :chatgpt-content-reference{index="6"} |
| Updated canonical daemon | :chatgpt-content-reference{index="7"} |
| Intelligence integration tests | :chatgpt-content-reference{index="8"} |
| Passing test results | :chatgpt-content-reference{index="9"} |
| Initial failure evidence | :chatgpt-content-reference{index="10"} |
| Implementation documentation | :chatgpt-content-reference{index="11"} |
| Updated roadmap | :chatgpt-content-reference{index="12"} |
| Security boundaries | :chatgpt-content-reference{index="13"} |

The ZIP archive passed its integrity check.

---

## 02. Architectural Significance

Until R031, AMBIOS could execute governed assignments, acquire evidence, verify deterministic findings and persist deliverables.

However, its repository investigation followed predetermined inspection rules rather than understanding the human's objective.

R032 introduces the first integrated model-analysis stage.

The fundamental architectural principle is:

> **Intelligence proposes. Governance authorizes. Verification validates. The durable kernel commits.**

A language model should provide reasoning capabilities without becoming the authority responsible for permissions, execution boundaries or assignment completion.

| Responsibility | Owner |
|---|---|
| Define objective | Human Director |
| Grant permissions | Human-controlled governance |
| Acquire evidence | Evidence Broker |
| Interpret evidence | Intelligence provider |
| Generate candidate findings | Researcher |
| Validate source references | Deterministic Acceptance Engine |
| Assess semantic correctness | Future reviewer |
| Persist accepted deliverable | Durable Task Kernel |
| Cancel execution | Human-controlled runtime |

---

## 03. Updated Intelligence Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CORE[Canonical AMBIOS Runtime]
    GOV[Capability Gateway]
    DTK[Durable Task Kernel]

    HUMAN --> CORE
    CORE --> GOV
    CORE --> DTK

    GOV --> CAPTURE[Evidence Acquisition]
    CAPTURE --> SNAPSHOT[Sealed Evidence]

    SNAPSHOT --> RESEARCH[Deterministic Research]
    SNAPSHOT --> VERIFY[Deterministic Verification]

    RESEARCH --> GATE[Evidence Acceptance]
    VERIFY --> GATE

    GATE --> TRANSFER{Inference Authorized?}

    TRANSFER -->|No| ARTIFACT[Deterministic Artifact]
    TRANSFER -->|Yes| AIG[Intelligence Gateway]

    SNAPSHOT --> AIG
    AIG --> LOCAL[Local Inference Endpoint]
    LOCAL --> ANALYSIS[Candidate Model Analysis]

    ANALYSIS --> CITATION[Citation Validator]
    CITATION --> ARTIFACT

    ARTIFACT --> DTK
    DTK --> DB[(SQLite)]

    AIG -.-> CLOUD[Future Cloud Providers]
    ANALYSIS -.-> REVIEWER[Future Semantic Reviewer]
```

The local inference transport is implemented and tested against an HTTP fixture. Cloud inference and semantic reviewer integration remain pending.

---

## 04. Implementation Progress

| Capability | R031 | R032 |
|---|---|---|
| Canonical runtime | Implemented | Retained |
| Sealed evidence | Integrated | Retained |
| Deterministic verification | Integrated | Retained |
| Intelligence provider | Separate prototype | Integrated transport |
| Natural-language objective | Stored | Included in inference request |
| Explicit inference authorization | Transfer denied | Local transfer opt-in |
| Model-generated findings | Pending | Supported |
| Structured output validation | Pending | Implemented |
| Exact source citation validation | Pending | Implemented |
| Duplicate JSON key rejection | Pending | Implemented |
| Invalid source reference rejection | Pending | Implemented |
| Durable model-analysis artifact | Pending | Implemented |
| Automatic cloud fallback | Disabled | Disabled |
| Actual model reasoning | Pending | Pending |
| Semantic reviewer | Pending | Pending |
| Model-driven delegation | Pending | Pending |

---

## 05. AMBIOS Intelligence Gateway — AIG

The Intelligence Gateway should eventually become the canonical interface between the AMBIOS workforce and all supported intelligence providers.

```mermaid
flowchart TB
    COS[Chief of Staff]
    R[Researcher]
    V[Reviewer]
    P[Planner]

    COS --> AIG
    R --> AIG
    V --> AIG
    P --> AIG

    subgraph GATEWAY[Intelligence Gateway]
        AUTH[Transfer Authorization]
        ROUTER[Provider Router]
        BUDGET[Resource Budget]
        VALIDATE[Structured Output Validator]
    end

    AIG --> AUTH
    AUTH --> ROUTER
    ROUTER --> BUDGET

    BUDGET --> LOCAL[Local Inference]
    BUDGET -.-> CLOUD[Cloud Inference]
    BUDGET -.-> REMOTE[Remote Workstation]

    LOCAL --> VALIDATE
    CLOUD -.-> VALIDATE
    REMOTE -.-> VALIDATE
```

### Gateway component maturity

| Component | Responsibility | Status |
|---|---|---|
| Transfer authorization | Determine whether evidence may be transmitted | Implemented |
| Local transport | Communicate with loopback endpoint | Implemented |
| Structured output validation | Reject malformed findings | Implemented |
| Citation validation | Check references against sealed evidence | Implemented |
| Provider registry | Discover available intelligence providers | Pending |
| Model router | Select suitable intelligence | Pending |
| Resource scheduler | Coordinate inference with workstation activity | Pending |
| Cost controller | Reserve and reconcile expenditure | Pending |
| Streaming interface | Support conversational generation | Pending |
| Provider cancellation | Stop remote inference computation | Pending |
| Cloud adapters | Support authorized cloud inference | Pending |

R032 establishes the initial transport and validation components rather than the complete Intelligence Gateway.

---

## 06. Governed Intelligence Contracts

One of the most important distinctions in AMBIOS is that permission to read information does not automatically grant permission to transmit it.

### Contract A — Deterministic processing only

```json
{
  "version": 1,
  "capability": "repository.inspect",
  "root": "/home/user/projects/example",
  "files": [
    "README.md",
    "src/main.py"
  ],
  "authorize_read": true,
  "transfer": "none"
}
```

This contract does not permit model inference.

### Contract B — Explicit local inference

```json
{
  "version": 1,
  "capability": "repository.inspect",
  "root": "/home/user/projects/example",
  "files": [
    "README.md",
    "src/main.py"
  ],
  "authorize_read": true,
  "transfer": {
    "mode": "local-loopback",
    "port": 8080,
    "model": "YOUR_MODEL_ID"
  }
}
```

This contract permits transmitting captured evidence and the assignment objective to the explicitly selected local endpoint.

### Authorization matrix

| Operation | Contract A | Contract B |
|---|---:|---:|
| Read authorized files | Yes | Yes |
| Capture sealed evidence | Yes | Yes |
| Deterministic inspection | Yes | Yes |
| Local model inference | No | Yes |
| Direct cloud inference | No | No |
| Repository modification | No | No |
| Arbitrary terminal execution | No | No |
| Model tool execution | No | No |
| Resource scope expansion | No | No |

**Security limitation:** A loopback endpoint is not necessarily a genuinely local model. The endpoint could act as a proxy to an external service. AMBIOS currently trusts the authorized server and cannot independently prevent its onward data transfer.

---

## 07. Integrated Four-Stage Execution Pipeline

R032 extends the canonical execution pipeline.

```mermaid
sequenceDiagram
    participant H as Human Director
    participant C as AMBIOS Core
    participant E as Evidence Broker
    participant R as Research Worker
    participant V as Verification Worker
    participant M as Model Provider
    participant D as Durable Kernel

    H->>C: Submit objective and contract
    C->>D: Persist assignment
    C->>E: Capture authorized evidence
    E-->>C: Sealed descriptor and digest

    C->>R: Inspect captured evidence
    R-->>C: Deterministic findings

    C->>V: Recompute findings
    V-->>C: Verification result

    C->>C: Compare results

    alt Explicit inference authorization
        C->>M: Objective and captured evidence
        M-->>C: Structured candidate analysis
        C->>C: Validate exact source citations
    else Transfer denied
        C->>C: Retain deterministic findings only
    end

    C->>D: Persist accepted artifact
    C->>C: Release evidence descriptor
```

| Stage | Responsibility | Intelligence |
|---|---|---|
| Capture | Acquire authorized source evidence | Deterministic |
| Research | Produce source inventory | Deterministic |
| Verify | Recompute expected inventory | Deterministic |
| Model | Interpret evidence according to objective | Provider-dependent |
| Acceptance | Validate structure, citations and authority | Deterministic |

The model stage executes inside a managed subprocess rather than performing the HTTP request directly inside the controller.

---

## 08. Structured Model Output

AMBIOS does not accept unrestricted prose as an authoritative execution result.

The initial model-analysis interface expects structured findings.

```json
{
  "findings": [
    {
      "path": "src/database.py",
      "line": 1,
      "quote": "import sqlite3",
      "claim": "The module imports SQLite and may participate in local persistence."
    }
  ]
}
```

### Finding schema

| Field | Type | Validation |
|---|---|---|
| `path` | String | Must identify captured source |
| `line` | Integer | Must identify an existing source line |
| `quote` | String | Must exactly match captured source line |
| `claim` | String | Bounded nonempty interpretation |

### Experimental limits

| Parameter | Limit |
|---|---:|
| Findings per generation | 1–8 |
| Claim length | 1,000 characters |
| Quote length | 1,000 characters |
| Request size | 32 KiB |
| HTTP response size | 64 KiB |
| Requested output tokens | 768 |
| Tool calls | Disabled |
| Streaming | Disabled |

Assignments exceeding the inference input limit fail rather than silently truncating authorized evidence.

---

## 09. Deterministic Evidence Citation Validation

Language models can produce plausible but nonexistent references.

AMBIOS must distinguish model-generated conclusions from directly observable evidence.

```mermaid
flowchart TD
    MODEL[Model Findings]
    STRUCTURE{Valid Structure?}
    PATH{Authorized Source Path?}
    LINE{Existing Line Number?}
    QUOTE{Exact Source Match?}
    ACCEPT[Accept as Unverified Analysis]
    REJECT[Reject Output]

    MODEL --> STRUCTURE
    STRUCTURE -->|Yes| PATH
    PATH -->|Yes| LINE
    LINE -->|Yes| QUOTE
    QUOTE -->|Yes| ACCEPT

    STRUCTURE -->|No| REJECT
    PATH -->|No| REJECT
    LINE -->|No| REJECT
    QUOTE -->|No| REJECT
```

### Example

Captured source:

```python
import sqlite3
```

| Model output | Result |
|---|---|
| Line 1, quote `import sqlite3` | Accepted reference |
| Line 999 | Rejected |
| Nonexistent file | Rejected |
| Quote `import socket` | Rejected |
| Boolean used as line number | Rejected |
| Unexpected finding fields | Rejected |
| Duplicate JSON keys | Rejected |

The validator establishes that a citation exists. It does not establish that the model's interpretation of that citation is correct.

---

## 10. Evidence Validity vs. Semantic Correctness

Consider the following captured source:

```python
import sqlite3
```

Two models might produce different conclusions.

| Model claim | Citation valid? | Claim established? |
|---|---:|---:|
| The module imports SQLite | Yes | Yes |
| The application may use local database storage | Yes | Requires further evidence |
| The application encrypts all stored information | Yes | No |
| The application is completely secure | Yes | No |

All four claims could reference the same legitimate source line.

This demonstrates why citation validation alone cannot replace semantic verification.

R032 deliberately stores model-generated analysis under:

```json
"model_analysis_unverified"
```

AMBIOS does not represent these conclusions as independently verified facts.

---

## 11. Durable Intelligence Artifacts

The canonical runtime now supports an additional model-analysis field.

```json
{
  "snapshot_sha256": "<snapshot-digest>",
  "evidence": {
    "kind": "deterministic-source-inventory",
    "files": [],
    "findings": []
  },
  "report": "<deterministic-markdown-report>",
  "model_analysis_unverified": {
    "findings": [
      {
        "path": "src/main.py",
        "line": 1,
        "quote": "import sqlite3",
        "claim": "The module references SQLite."
      }
    ]
  }
}
```

| Artifact component | Assurance |
|---|---|
| Snapshot digest | Captured evidence identity |
| Source inventory | Deterministically verified |
| File hashes | Observed content identity |
| Markdown report | Deterministic report |
| Model citations | Structurally validated |
| Model claims | Semantically unverified |

This separation allows future reviewers to challenge model-generated claims without modifying the underlying evidence.

---

## 12. Model Provider Transport

The implemented transport supports an OpenAI-compatible HTTP interface.

| Configuration | Value |
|---|---|
| Host | `127.0.0.1` |
| Port | Explicit contract configuration |
| Endpoint | `/v1/chat/completions` |
| Request method | POST |
| Streaming | Disabled |
| Temperature | 0 |
| Socket inactivity timeout | 5 seconds |
| Automatic retries | Disabled |
| Redirect following | Disabled |
| Cloud fallback | Disabled |
| Provider authentication | Not implemented |

### Candidate provider compatibility

| Provider | Candidate ID | Qualification |
|---|---|---|
| llama.cpp | AMB-C058 | Pending actual inference |
| Ollama | AMB-C059 | Pending actual inference |
| LocalAI | AMB-C181 | Pending compatibility testing |
| vLLM | AMB-C177 | Deferred |
| SGLang | AMB-C178 | Deferred |

Candidate repositories:

| Technology | Reference |
|---|---|
| llama.cpp | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp?utm_source=chatgpt.com) |
| Ollama | [ollama/ollama](https://github.com/ollama/ollama?utm_source=chatgpt.com) |
| LocalAI | [mudler/LocalAI](https://github.com/mudler/LocalAI?utm_source=chatgpt.com) |
| vLLM | [vllm-project/vllm](https://github.com/vllm-project/vllm?utm_source=chatgpt.com) |
| SGLang | [sgl-project/sglang](https://github.com/sgl-project/sglang?utm_source=chatgpt.com) |

No new source audits or actual compatibility benchmarks were completed for these providers during R032.

---

## 13. Model-Driven Workforce Architecture

The intended AMBIOS workforce should initially use logical specialist roles rather than loading an independent model for every agent.

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]

    HUMAN --> COS

    COS --> RESEARCHER[Researcher]
    COS --> ENGINEER[Engineer]
    COS --> REVIEWER[Reviewer]
    COS --> PLANNER[Planner]

    RESEARCHER --> AIG[Intelligence Gateway]
    ENGINEER --> AIG
    REVIEWER --> AIG
    PLANNER --> AIG

    AIG --> SCHEDULER[Inference Scheduler]
    SCHEDULER --> MODEL[Single Resident Model]
```

### Proposed specialist responsibilities

| Specialist | Responsibility | Current implementation |
|---|---|---|
| Chief of Staff | Understand and coordinate objectives | Synthetic prototype |
| Researcher | Interpret authorized evidence | Initial model interface |
| Reviewer | Challenge unsupported conclusions | Deterministic baseline |
| Planner | Generate actionable implementation plans | Pending |
| Engineer | Produce authorized implementations | Pending |
| Acceptance Engine | Enforce completion requirements | Deterministic prototype |

This architecture is intended to reduce unnecessary GPU memory consumption while retaining distinct specialist contexts.

Actual model-driven specialist delegation is not yet implemented.

---

## 14. Workstation Intelligence Strategy

For your existing workstation:

| Hardware | Specification |
|---|---|
| CPU | AMD Ryzen 7 5700X |
| CPU configuration | 8 cores / 16 threads |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| RAM | 16 GB DDR4 |
| Primary OS | Ubuntu 24.04 LTS |

The priority should be balancing intelligence quality with your ability to continue using the computer.

### Proposed inference configurations

| Configuration | Model class | Purpose | Priority |
|---|---|---|---|
| A | 1–3B quantized | Classification and routing | P1 |
| B | 4B quantized | Conversation and lightweight reasoning | P0 |
| C | 7–8B quantized | General specialist workforce | P0 |
| D | 9–14B quantized | Advanced reasoning when resources permit | P1 |
| E | 20B+ | Larger reasoning workloads | Deferred |

### Theoretical 4-bit weight memory

| Parameters | Approximate raw weight memory |
|---:|---:|
| 1B | 0.5 GB |
| 3B | 1.5 GB |
| 4B | 2 GB |
| 7B | 3.5 GB |
| 8B | 4 GB |
| 14B | 7 GB |
| 20B | 10 GB |

Actual memory requirements are higher because of quantization metadata, KV cache, compute buffers and runtime overhead.

These figures are theoretical estimates, not benchmarks on your RX 6700 XT.

### Proposed scheduling policy

```mermaid
flowchart TD
    REQUEST[Intelligence Request]
    PRIORITY[Priority Classification]

    REQUEST --> PRIORITY

    PRIORITY --> EMERGENCY[Emergency Control]
    PRIORITY --> CONVERSATION[Foreground Conversation]
    PRIORITY --> APPROVAL[Human Approval]
    PRIORITY --> BACKGROUND[Background Workforce]
    PRIORITY --> INDEX[Memory Indexing]

    EMERGENCY --> CONTROL[Immediate Control Path]
    CONVERSATION --> QUEUE[Inference Scheduler]
    APPROVAL --> QUEUE
    BACKGROUND --> QUEUE
    INDEX --> QUEUE

    QUEUE --> RESOURCE{Resources Available?}
    RESOURCE -->|Yes| EXECUTE[Run Inference]
    RESOURCE -->|No| DEFER[Defer or Reduce Workload]
```

This scheduler remains a planned component.

---

## 15. Actual Inference Environment Probe

The current execution environment was checked for available inference infrastructure.

| Component | Availability |
|---|---|
| `llama-server` | Not detected |
| `ollama` | Not detected |
| `/dev/dri` | Not detected |
| Actual local model execution | Not performed |
| GPU inference benchmark | Not performed |

Consequently, R032 uses a real loopback HTTP server returning deterministic fixture responses to exercise the complete model transport path.

This establishes transport integration, not actual AI reasoning capability.

---

## 16. Actual Implementation Failure

The initial integration test failed because no accepted artifact was available.

```text
IndexError: list index out of range
```

The execution ended near the previous shared ten-second worker deadline.

R032 introduces an additional managed inference stage, increasing the number of sequential subprocess operations.

### Experimental adjustment

| Parameter | Previous | Updated |
|---|---:|---:|
| Shared execution deadline | 10 seconds | 25 seconds |
| Test polling allowance | Approximately 10 seconds | Approximately 30 seconds |
| Worker address-space limit | 512 MiB | 512 MiB |
| Socket inactivity timeout | — | 5 seconds |

After
