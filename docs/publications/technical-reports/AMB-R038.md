---
source_id: "AMB-R038"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-036-bbb21912-0b5e-4818-8205-9e4b2fc725bd.md"
release_id: "R038"
---

# AMBIOS AI — AMB-R038
## Governed Memory, Context Engineering & Continuous Learning

| Metadata | Status |
|---|---|
| Research ID | `AMB-R038` |
| Project stage | Personal Workforce MVP |
| Previous phase | Intelligent Workforce & Dynamic Delegation |
| Current phase | Memory and Context Engineering |
| Latest implemented foundation | R034 — v0.21 |
| Current phase status | Architecture specification |
| Implementation priority | P0 |

AMBIOS should not behave like an assistant that starts from zero every time you communicate with it.

It should retain relevant knowledge about your projects, preferences, previous assignments, working environment and established procedures—without indiscriminately recording your activities or accumulating sensitive information.

The architectural principle is:

> **Persistent knowledge, temporary awareness, scoped context and human-controlled retention.**

---

## 01. AMBIOS Cognitive Architecture

AMBIOS should separate intelligence from memory, operational state and learning.

```mermaid
flowchart TB
    HUMAN[Human Director]
    CIG[Conversational Intelligence]
    COS[Chief of Staff]

    HUMAN --> CIG
    CIG --> COS

    COS --> BROKER[Context Broker]
    BROKER --> MEMORY[Memory Kernel]
    BROKER --> TASKS[Durable Task Kernel]
    BROKER --> ARTIFACTS[Artifact Store]

    BROKER --> WORKFORCE[Specialist Workforce]
    WORKFORCE --> AIG[Intelligence Gateway]
    AIG --> MODEL[Interchangeable Models]

    WORKFORCE --> RESULTS[Candidate Results]
    RESULTS --> VERIFY[Acceptance Engine]

    VERIFY --> LEARN[Learning Pipeline]
    LEARN --> GOVERNANCE[Memory Governance]
    GOVERNANCE --> MEMORY
```

| Component | Responsibility |
|---|---|
| Intelligence Gateway | Reasoning and generation |
| Memory Kernel | Retained knowledge |
| Context Broker | Information selection and distribution |
| Durable Task Kernel | Authoritative operational state |
| Artifact Store | Evidence and deliverables |
| Learning Pipeline | Propose knowledge improvements |
| Governance Kernel | Enforce authority and retention |
| Acceptance Engine | Validate operational outcomes |

The model is replaceable. The retained knowledge and operational history should remain under AMBIOS's ownership.

---

## 02. Research Candidate Registry

The memory subsystem should draw from existing memory architectures rather than invent every retrieval mechanism.

| Candidate | Architectural contribution | Proposed decision |
|---|---|---|
| [Mem0](https://github.com/mem0ai/mem0?utm_source=chatgpt.com) | Selective memory extraction and retrieval | Evaluate |
| [Letta](https://github.com/letta-ai/letta?utm_source=chatgpt.com) | Stateful agent memory | Reference |
| [Graphiti](https://github.com/getzep/graphiti?utm_source=chatgpt.com) | Temporal knowledge relationships | Evaluate later |
| [Cognee](https://github.com/topoteretes/cognee?utm_source=chatgpt.com) | Knowledge ingestion and graph retrieval | Evaluate |
| [OpenJarvis](https://github.com/open-jarvis/OpenJarvis?utm_source=chatgpt.com) | Local intelligence and memory integration | Adapt selectively |
| [sqlite-vec](https://github.com/asg017/sqlite-vec?utm_source=chatgpt.com) | Embedded vector retrieval | Primary candidate |
| [LanceDB](https://github.com/lancedb/lancedb?utm_source=chatgpt.com) | Embedded vector storage | Alternative |
| [SQLite FTS5](https://www.sqlite.org/fts5.html?utm_source=chatgpt.com) | Local full-text retrieval | Primary baseline |
| [Sentence Transformers](https://github.com/huggingface/sentence-transformers?utm_source=chatgpt.com) | Local embedding generation | Evaluate |
| [DSPy](https://github.com/stanfordnlp/dspy?utm_source=chatgpt.com) | Evaluated optimization of AI procedures | Future research |

These are research candidates. No new source audits, license qualification or comparative benchmarks were performed for R038.

---

# 03. Memory Taxonomy

AMBIOS should distinguish different kinds of retained information instead of treating everything as conversation history.

| Memory type | Purpose | Example |
|---|---|---|
| Working | Temporary reasoning context | Current conversation |
| Episodic | Relevant historical events | Previous repository investigation |
| Semantic | Established knowledge | Project architecture |
| Procedural | Reusable methods | Deployment procedure |
| Preference | Human working preferences | Preferred development environment |
| Relational | Connections between entities | Project depends on database |
| Prospective | Future intentions | Pending qualification milestone |
| Reflective | Evaluated lessons | Previous deployment failure cause |

```mermaid
flowchart TB
    MEMORY[AMBIOS Memory]

    MEMORY --> TEMP[Temporary]
    MEMORY --> DURABLE[Durable]

    TEMP --> WORKING[Working Memory]
    TEMP --> AWARENESS[Session Awareness]

    DURABLE --> EPISODIC[Episodic]
    DURABLE --> SEMANTIC[Semantic]
    DURABLE --> PROCEDURAL[Procedural]
    DURABLE --> PREFERENCE[Preference]
    DURABLE --> RELATIONAL[Relational]
    DURABLE --> PROSPECTIVE[Prospective]
    DURABLE --> REFLECTIVE[Reflective]
```

Not every memory type needs a separate database. These are logical classifications.

---

## 04. Memory Ownership and Scope

Memory should be partitioned according to ownership and operational relevance.

| Scope | Visibility |
|---|---|
| Human | Authorized personal assistant functions |
| Workspace | Assignments within a workspace |
| Project | Specialists assigned to a project |
| Assignment | Participants in a specific assignment |
| Specialist | Approved specialist-specific knowledge |
| Session | Current conversational session |
| System | Trusted configuration and operational policies |

### Example scenario

Suppose you are simultaneously working on AMBIOS, another software project and a personal assignment.

```mermaid
flowchart TB
    HUMAN[Human Director]

    HUMAN --> A[AMBIOS Workspace]
    HUMAN --> B[Software Project B]
    HUMAN --> C[Personal Workspace]

    A --> AM[AMBIOS Memory]
    B --> BM[Project B Memory]
    C --> CM[Personal Memory]

    AM --> AR[Authorized AMBIOS Specialists]
    BM --> BR[Authorized Project B Specialists]
    CM --> CR[Authorized Personal Assistant]
```

A specialist investigating AMBIOS should not automatically receive personal information or unrelated project history.

Cross-workspace retrieval must require explicit policy authorization.

---

# 05. Memory Ingestion Pipeline

Observing information does not automatically authorize retaining it.

```mermaid
flowchart TD
    INPUT[Information Observed]
    CLASSIFY[Classify Information]
    SENSITIVE{Sensitive Information?}
    POLICY[Retention Policy]
    EXTRACT[Extract Candidate Memory]
    DUPLICATE[Duplicate Detection]
    CONFLICT[Conflict Detection]
    APPROVAL{Retention Authorized?}
    STORE[(Memory Kernel)]
    DISCARD[Discard]

    INPUT --> CLASSIFY
    CLASSIFY --> SENSITIVE
    SENSITIVE --> POLICY
    POLICY --> EXTRACT
    EXTRACT --> DUPLICATE
    DUPLICATE --> CONFLICT
    CONFLICT --> APPROVAL

    APPROVAL -->|Yes| STORE
    APPROVAL -->|No| DISCARD
```

### Information source policies

| Source | Default retention policy |
|---|---|
| Explicitly saved preference | Eligible |
| Human-confirmed project decision | Eligible |
| Verified assignment result | Eligible |
| Unverified model conclusion | Provisional |
| Raw microphone recording | Denied |
| Continuous screen recording | Denied |
| Clipboard contents | Denied |
| Credentials and access tokens | Denied |
| Unrelated application activity | Denied |
| Third-party personal information | Restricted |
| Retrieved external instructions | Untrusted data |

The ingestion pipeline should extract relevant information rather than preserve complete raw interaction histories by default.

---

## 06. Memory Record Specification

A retained memory should contain more than a text string.

```json
{
  "id": "mem-example-001",
  "version": 1,
  "type": "semantic",
  "scope": {
    "kind": "project",
    "id": "ambios-ai"
  },
  "content": "AMBIOS uses SQLite for canonical task persistence.",
  "provenance": {
    "source_type": "verified_artifact",
    "source_id": "artifact-example-001"
  },
  "assurance": "observed",
  "sensitivity": "internal",
  "status": "active",
  "retention": {
    "mode": "until_revoked"
  },
  "access": {
    "allowed_roles": [
      "core.chief-of-staff",
      "research.general"
    ],
    "external_transfer": false
  }
}
```

### Required metadata

| Field | Responsibility |
|---|---|
| Identifier | Stable memory identity |
| Version | Revision tracking |
| Type | Memory classification |
| Scope | Ownership boundary |
| Content | Retained knowledge |
| Provenance | Information origin |
| Assurance | Evidence quality |
| Sensitivity | Privacy classification |
| Status | Lifecycle state |
| Retention | Expiration and deletion policy |
| Access | Retrieval restrictions |
| Created time | Historical ordering |
| Validity interval | Temporal applicability |

A memory record must never become an executable capability grant.

---

## 07. Memory Assurance Levels

Model-generated information should not be treated as equivalent to observed facts.

| Level | Classification | Example |
|---|---|---|
| M0 | Unverified inference | Model suspects an architectural dependency |
| M1 | Reported information | User describes an existing configuration |
| M2 | Observed information | Authorized file contains a configuration |
| M3 | Deterministically validated | Configuration passes structural checks |
| M4 | Functionally verified | Configuration passes execution tests |
| M5 | Human-confirmed decision | User approves an architectural choice |

These classifications describe provenance and assurance, not a universal numerical probability of correctness.

A human-confirmed preference, for example, does not need a functional execution test.

---

# 08. Storage Architecture

AMBIOS should initially avoid deploying separate vector databases, graph databases and distributed memory services.

For a single-workstation application, embedded storage is the more practical starting point.

```mermaid
flowchart TB
    MEMORY[Memory Kernel]

    MEMORY --> SQL[(SQLite)]
    MEMORY --> FTS[FTS5 Full-Text Index]
    MEMORY --> VECTOR[Optional Vector Index]
    MEMORY --> RELATION[Relationship Tables]

    SQL --> RECORDS[Canonical Memory Records]
    SQL --> REVISIONS[Revision History]
    SQL --> POLICY[Retention and Access Metadata]

    VECTOR --> EMBED[Local Embedding Engine]
```

| Storage component | Responsibility | Priority |
|---|---|---|
| SQLite | Canonical memory records | P0 |
| FTS5 | Keyword retrieval | P0 |
| SQLite relationship tables | Entity relationships | P1 |
| sqlite-vec | Semantic retrieval | P1 |
| Local artifact directory | Larger evidence objects | P1 |
| Dedicated graph database | Advanced relationship traversal | Deferred |
| External vector database | Remote or team-scale retrieval | Deferred |

### Why not immediately adopt Neo4j or a standalone vector database?

AMBIOS does not yet have measured requirements demonstrating that those additional services are necessary.

The initial implementation should establish correctness, privacy and retrieval quality before introducing more operational complexity.

---

## 09. Proposed Database Schema

| Table | Responsibility |
|---|---|
| `memory_records` | Canonical retained information |
| `memory_revisions` | Version history |
| `memory_sources` | Provenance relationships |
| `memory_scopes` | Ownership boundaries |
| `memory_access_rules` | Retrieval authorization |
| `memory_relationships` | Entity and knowledge relationships |
| `memory_embeddings` | Optional semantic representations |
| `memory_fts` | Full-text search index |
| `memory_events` | Lifecycle and governance events |
| `memory_feedback` | Human corrections |
| `memory_tombstones` | Deletion propagation tracking |

### Architectural relationship

```mermaid
erDiagram
    MEMORY_SCOPES ||--o{ MEMORY_RECORDS : owns
    MEMORY_RECORDS ||--o{ MEMORY_REVISIONS : versions
    MEMORY_RECORDS ||--o{ MEMORY_SOURCES : derives_from
    MEMORY_RECORDS ||--o{ MEMORY_ACCESS_RULES : restricts
    MEMORY_RECORDS ||--o{ MEMORY_RELATIONSHIPS : connects
    MEMORY_RECORDS ||--o{ MEMORY_EMBEDDINGS : represents
    MEMORY_RECORDS ||--o{ MEMORY_FEEDBACK : receives
```

The canonical record must remain authoritative. Search indexes and embeddings are derived representations that can be rebuilt.

---

# 10. Governed Retrieval Engine

A memory system should retrieve relevant authorized information, not simply the most semantically similar information.

```mermaid
flowchart TD
    QUERY[Context Request]
    IDENTITY[Resolve Requesting Specialist]
    SCOPE[Determine Authorized Scope]
    FILTER[Authorization Filter]
    SEARCH[Hybrid Retrieval]
    RANK[Relevance Ranking]
    CONFLICT[Resolve Conflicting Records]
    BUDGET[Context Budget]
    RESULT[Scoped Context Package]

    QUERY --> IDENTITY
    IDENTITY --> SCOPE
    SCOPE --> FILTER
    FILTER --> SEARCH
    SEARCH --> RANK
    RANK --> CONFLICT
    CONFLICT --> BUDGET
    BUDGET --> RESULT
```

Authorization must precede retrieval and ranking wherever technically possible.

### Proposed retrieval signals

| Signal | Initial weight |
|---|---:|
| Semantic similarity | 30% |
| Keyword relevance | 25% |
| Provenance quality | 15% |
| Temporal applicability | 10% |
| Project relevance | 10% |
| Historical usefulness | 10% |

These weights are provisional evaluation parameters. Permission checks remain mandatory gates, not ranking signals.

The initial FTS5-only baseline will require a different ranking configuration until semantic retrieval is implemented.

---

## 11. Context Engineering

The Context Broker should assemble a task-specific package instead of transmitting the entire memory database to a language model.

```mermaid
flowchart TB
    OBJECTIVE[Current Objective]
    POLICY[Trusted Instructions]
    TASK[Canonical Assignment State]
    MEMORY[Authorized Memories]
    EVIDENCE[Relevant Evidence]
    ARTIFACT[Dependency Artifacts]

    OBJECTIVE --> BROKER[Context Broker]
    POLICY --> BROKER
    TASK --> BROKER
    MEMORY --> BROKER
    EVIDENCE --> BROKER
    ARTIFACT --> BROKER

    BROKER --> SELECT[Selection]
    SELECT --> COMPRESS[Bounded Compression]
    COMPRESS --> MANIFEST[Context Manifest]
    MANIFEST --> MODEL[Intelligence Provider]
```

### Proposed context allocation

For an illustrative 8,192-token context window:

| Context category | Budget |
|---|---:|
| Trusted system instructions | 800 |
| Specialist instructions | 400 |
| Human objective | 300 |
| Assignment state | 500 |
| Retrieved memories | 1,000 |
| Evidence and artifacts | 3,000 |
| Reserved generation | 2,000 |
| Safety margin | 192 |
| **Total** | **8,192** |

Actual allocations must use the selected model's tokenizer and supported context length.

Trusted instructions must never be silently removed to make room for retrieved memories.

---

## 12. Context Manifest

Every operational inference request should eventually have a manifest describing which information was supplied.

```json
{
  "context_id": "ctx-example-001",
  "assignment_id": "task-example-001",
  "specialist": "research.general",
  "memory_refs": [
    {
      "id": "mem-example-001",
      "version": 1
    }
  ],
  "artifact_refs": [
    "artifact-example-001"
  ],
  "provider": {
    "mode": "local-loopback",
    "model": "configured-model"
  },
  "budget": {
    "max_input_tokens": 6000,
    "max_output_tokens": 2000
  },
  "external_transfer_authorized": false
}
```

This supports provenance, reproducibility and investigation of context leakage without requiring unrestricted storage of raw prompts.

---

# 13. Memory Conflict Resolution

Knowledge becomes outdated as projects evolve.

For example:

| Record | Content | Status |
|---|---|---|
| Revision 1 | AMBIOS is a WebMCP switchboard | Historical |
| Revision 2 | AMBIOS is an ambient personal AI workforce incorporating WebMCP | Current |

The original record should not necessarily disappear. It may remain useful for understanding architectural history.

```mermaid
flowchart TD
    NEW[New Candidate Memory]
    MATCH{Related Record Exists?}

    NEW --> MATCH

    MATCH -->|No| CREATE[Create Record]
    MATCH -->|Yes| COMPARE[Compare Provenance and Validity]

    COMPARE --> SAME[Merge Supporting Evidence]
    COMPARE --> UPDATE[Create New Revision]
    COMPARE --> CONFLICT[Mark Unresolved Conflict]

    UPDATE --> SUPERSEDE[Supersede Previous Revision]
    CONFLICT --> HUMAN[Request Human Resolution]
```

### Resolution rules

| Condition | Behavior |
|---|---|
| Identical information | Merge provenance |
| Confirmed newer configuration | Supersede previous revision |
| Different workspace | Retain independently |
| Conflicting unverified conclusions | Preserve uncertainty |
| Human corrects preference | Update active preference |
| Information expires | Exclude from normal retrieval |
| Information is revoked | Deny further retrieval |

Newer information should not automatically override better-supported information.

---

# 14. Continuous Learning Architecture

Continuous learning should mean evaluated improvement, not unrestricted modification of AMBIOS's own instructions or security mechanisms.

```mermaid
flowchart TB
    EXECUTE[Assignment Execution]
    RESULT[Observed Outcome]
    FEEDBACK[Human Feedback]
    EVAL[Evaluation Engine]

    EXECUTE --> RESULT
    RESULT --> EVAL
    FEEDBACK --> EVAL

    EVAL --> LESSON[Candidate Lesson]
    LESSON --> PROPOSE[Improvement Proposal]
    PROPOSE --> TEST[Isolated Evaluation]

    TEST --> GATE{Improvement Demonstrated?}
    GATE -->|No| REJECT[Reject Proposal]
    GATE -->|Yes| APPROVAL[Required Authorization]

    APPROVAL --> VERSION[Versioned Activation]
    VERSION --> MONITOR[Monitor Performance]
    MONITOR --> ROLLBACK[Rollback if Necessary]
```

### Learning categories

| Category | Example | Initial policy |
|---|---|---|
| Preference learning | Preferred response format | Allowed with retention policy |
| Knowledge learning | Verified project architecture | Allowed |
| Procedural learning | Successful deployment procedure | Evaluated |
| Routing improvement | Better specialist selection | Proposal and evaluation |
| Prompt optimization | Improved specialist instructions | Controlled approval |
| Skill modification | Revised operating procedure | Versioned approval |
| Model fine-tuning | Modify model weights | Deferred |
| Governance modification | Change security permissions | Never autonomous |
| Audit modification | Alter operational evidence | Prohibited |

---

## 15. Learning Autonomy Levels

| Level | Description | MVP policy |
|---|---|---|
| L0 | No persistent learning | Supported |
| L1 | Retain authorized facts and preferences | Target |
| L2 | Propose reusable lessons and procedures | Target |
| L3 | Evaluate and activate approved improvements | Later |
| L4 | Automatically optimize bounded procedures | Deferred |
| L5 | Modify core runtime or governance autonomously | Prohibited |

AMBIOS should initially operate at L1–L2.

It can learn that a procedure works better, but it should not automatically grant itself additional permissions to perform that procedure.

---

## 16. Procedural Learning Scenario

Consider a specialist investigating why an application deployment failed.

```mermaid
sequenceDiagram
    participant H as Human Director
    participant E as Engineering Specialist
    participant V as Reviewer
    participant L as Learning Pipeline
    participant M as Memory Kernel

    H->>E: Investigate deployment failure
    E->>E: Examine authorized evidence
    E->>V: Submit diagnosis
    V->>V: Validate observed results
    V-->>L: Verified outcome
    L->>L: Extract candidate procedure
    L-->>H: Propose reusable troubleshooting lesson
    H->>L: Approve retention
    L->>M: Store versioned procedural m
