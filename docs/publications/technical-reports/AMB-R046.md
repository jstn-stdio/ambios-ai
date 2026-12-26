---
source_id: "AMB-R046"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-027-bbb21fdd-23f5-4986-9b6c-4cbe35148fcd.md"
release_id: "R046"
---

# AMBIOS AI — AMB-R046
## Governed Memory Kernel & Persistent Organizational Knowledge

| Metadata | Status |
|---|---|
| Release ID | `AMB-R046` |
| Previous release | R045 |
| Work package | WP-010 |
| Previous extraction blocker | 🟢 Resolved |
| SQLite memory kernel | 🟢 Implemented |
| Versioned memory records | 🟢 Implemented |
| Scope-based retrieval | 🟢 Tested |
| Retention and expiration | 🟢 Tested |
| Human corrections | 🟢 Implemented |
| Fresh automated tests | **10/10 passed** |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

The previous R046 implementation blocker has been resolved. I recovered R045 into a clean directory, implemented the memory subsystem, executed its ten automated tests and packaged the updated project.

AMBIOS now has a persistent memory foundation upon which its workforce can eventually build organizational knowledge across assignments and application restarts.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R045 foundation alongside the new memory subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Memory kernel | :chatgpt-content-reference{index="2"} |
| Automated tests | :chatgpt-content-reference{index="3"} |
| Fresh execution evidence | :chatgpt-content-reference{index="4"} |
| Memory documentation | :chatgpt-content-reference{index="5"} |
| Updated project roadmap | :chatgpt-content-reference{index="6"} |
| Security boundaries | :chatgpt-content-reference{index="7"} |

---

## 02. Organizational Memory Mental Model

AMBIOS should eventually remember more than conversational history. It should retain useful, authorized knowledge that improves the continuity of its workforce.

| Human organization | AMBIOS equivalent |
|---|---|
| Employee handbook | Approved procedural memory |
| Project documentation | Project memory |
| Previous project reports | Assignment memory |
| Management preferences | Human memory |
| Lessons learned | Corrected organizational knowledge |
| Quality assurance records | Artifact provenance |
| Document revisions | Versioned memory |
| Confidentiality policies | Memory scope boundaries |
| Document retention policies | Memory expiration |

Unlike ordinary chatbot memory, organizational memory must account for provenance, access boundaries, revisions and retention.

**Memory is knowledge, not authority.**

A specialist remembering that it previously accessed a repository does not authorize it to access that repository again.

---

## 03. Memory Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    TASKS[Completed Assignments]
    ARTIFACTS[Accepted Artifacts]

    HUMAN --> INGEST[Governed Ingestion]
    TASKS -. Future Integration .-> INGEST
    ARTIFACTS -. Future Integration .-> INGEST

    INGEST --> AUTH{Retention Authorized?}
    AUTH -->|No| REJECT[Reject]
    AUTH -->|Yes| VALIDATE[Record Validation]

    VALIDATE --> MEMORY[(SQLite Memory Kernel)]

    MEMORY --> SCOPE[Scope Filtering]
    MEMORY --> PROV[Provenance]
    MEMORY --> VERSION[Revision History]
    MEMORY --> TTL[Retention Policy]

    SCOPE --> RETRIEVAL[Scoped Retrieval]
    RETRIEVAL -. R047 .-> CONTEXT[Context Broker]

    CONTEXT --> COS[Chief of Staff]
    CONTEXT --> RES[Research Specialist]
    CONTEXT --> REV[Quality Reviewer]

    style MEMORY fill:#166534,color:#fff
    style VALIDATE fill:#166534,color:#fff
    style RETRIEVAL fill:#166534,color:#fff
```

The memory kernel is currently a standalone executable subsystem. Automatic ingestion from the canonical daemon and retrieval by specialists remain pending.

---

## 04. Implementation Coverage

| ID | Component | R046 status |
|---|---|---|
| MEM-001 | SQLite memory kernel | 🟢 Implemented |
| MEM-002 | Versioned record schema | 🟢 Implemented |
| MEM-003 | Explicit retention authorization | 🟢 Trusted API boundary |
| MEM-004 | Project and assignment scope | 🟢 Implemented |
| MEM-005 | Source provenance | 🟢 Implemented |
| MEM-006 | Assurance classification | 🟢 Basic implementation |
| MEM-007 | Human correction mechanism | 🟢 Implemented |
| MEM-008 | Retention and expiration | 🟢 Implemented |
| MEM-009 | Logical deletion | 🟢 Implemented |
| MEM-010 | Cross-scope access rejection | 🟢 Tested |
| MEM-011 | Persistent memory tests | 🟢 Passed |
| MEM-012 | FTS5 retrieval | 🔵 R047 |
| MEM-013 | Context assembly | 🔵 R047 |
| MEM-014 | Vector retrieval | ⚪ Deferred |
| MEM-015 | Canonical authorization integration | ⚪ Pending |

---

# 05. Canonical Memory Record Schema

The initial memory subsystem uses SQLite without introducing a separate database server or external dependency.

```sql
CREATE TABLE IF NOT EXISTS memory_v1 (
    id TEXT NOT NULL,
    revision INTEGER NOT NULL,
    scope TEXT NOT NULL,
    content TEXT NOT NULL,
    source TEXT NOT NULL,
    assurance TEXT NOT NULL,
    created REAL NOT NULL,
    expires REAL NOT NULL,
    state TEXT NOT NULL,

    PRIMARY KEY(id, revision)
);
```

### Record properties

| Property | Responsibility |
|---|---|
| `id` | Persistent memory identity |
| `revision` | Record version |
| `scope` | Logical knowledge boundary |
| `content` | Retained knowledge |
| `source` | Claimed provenance reference |
| `assurance` | Knowledge classification |
| `created` | Creation timestamp |
| `expires` | Retention deadline |
| `state` | Record lifecycle state |

### Database indexes

| Index | Purpose |
|---|---|
| `memory_current` | Prevent multiple active revisions for one identity |
| `memory_scope` | Support scope, state and expiration filtering |

The implementation uses parameterized SQL queries for memory operations.

---

## 06. Memory Scope Architecture

R046 implements three initial scope namespaces.

| Scope | Example | Intended responsibility |
|---|---|---|
| Human | `human:director` | Human preferences and decisions |
| Project | `project:ambios` | Project-specific knowledge |
| Assignment | `assignment:task-001` | Assignment-specific knowledge |
| Specialist | Future | Specialist-specific experience |
| Workspace | Future | Shared workspace knowledge |
| System | Future | Approved system knowledge |

### Scope isolation example

```mermaid
flowchart TB
    MEMORY[(Memory Database)]

    MEMORY --> A[project:ambios]
    MEMORY --> B[project:hyperkit]
    MEMORY --> C[human:director]
    MEMORY --> D[assignment:task-001]

    RESEARCH[Research Specialist]

    RESEARCH --> REQUEST{Requested Scope}

    REQUEST -->|Matching supplied scope| A
    REQUEST -->|Different scope| DENY[Record unavailable]
```

The current implementation enforces exact scope matching.

It does not yet independently determine whether a caller is entitled to supply a particular scope. That must be resolved through canonical authorization before exposing memory to agents.

---

## 07. Governed Memory Ingestion

Memory retention requires explicit authorization at the API boundary.

```python
from memory_kernel import Memory

memory = Memory("memory.db")

record_id = memory.add(
    scope="project:ambios",
    content="SQLite is the current database baseline.",
    source="human:decision-001",
    ttl=86400,
    authorized=True
)
```

### Ingestion constraints

| Property | Implemented limit |
|---|---|
| Maximum content length | 8,000 characters |
| Maximum source reference length | 500 characters |
| Minimum retention | 1 second |
| Maximum retention | 365 days |
| Retention authorization | Explicit |
| Automatic ingestion | Disabled |
| Default assurance | Provisional |
| External transmission | None |
| Additional dependencies | None |

### Ingestion decision flow

```mermaid
flowchart TD
    INPUT[Candidate Knowledge]
    AUTH{Explicit Authorization?}
    SCOPE{Valid Scope?}
    CONTENT{Valid Content?}
    TTL{Valid Retention?}
    STORE[(Persist Record)]
    REJECT[Reject]

    INPUT --> AUTH
    AUTH -->|No| REJECT
    AUTH -->|Yes| SCOPE
    SCOPE -->|No| REJECT
    SCOPE -->|Yes| CONTENT
    CONTENT -->|No| REJECT
    CONTENT -->|Yes| TTL
    TTL -->|No| REJECT
    TTL -->|Yes| STORE
```

No conversation, microphone recording, repository artifact or model response is automatically retained by R046.

---

# 08. Knowledge Provenance & Assurance

A personal AI workforce must distinguish information from verified facts.

### Implemented assurance classifications

| Classification | Meaning |
|---|---|
| `provisional` | Retained information without independent verification |
| `human-asserted` | Information supplied through the correction interface |

### Future classifications

| Classification | Intended meaning |
|---|---|
| Evidence-backed | Supported by traceable source evidence |
| Deterministically verified | Passed reproducible validation |
| Independently reviewed | Evaluated by a separate review method |
| Human-verified | Confirmed through authenticated human review |
| Disputed | Conflicting evidence exists |
| Superseded | Replaced by a newer record |

Only the first two classifications are implemented.

A `human-asserted` label does not currently prove that an authenticated human supplied the information. It represents the trusted caller's assertion.

### Example memory record

```json
{
  "id": "memory-record-id",
  "revision": 1,
  "scope": "project:ambios",
  "content": "SQLite is the current database baseline.",
  "source": "human:decision-001",
  "assurance": "provisional",
  "created": 100,
  "expires": 86500,
  "state": "active"
}
```

Source references are stored but are not independently resolved or validated against canonical artifacts.

---

## 09. Human Corrections & Version History

The memory subsystem supports corrections without immediately destroying previous versions.

```mermaid
flowchart LR
    V1[Revision 1: Active]
    CORRECT[Authorized Correction]
    V2[Revision 2: Active]
    OLD[Revision 1: Superseded]

    V1 --> CORRECT
    CORRECT --> V2
    CORRECT --> OLD
```

### Example

```python
updated = memory.correct(
    key=record_id,
    scope="project:ambios",
    content="SQLite with FTS5 is the selected baseline.",
    source="human:decision-002",
    ttl=86400,
    authorized=True
)
```

### Resulting revision history

| Revision | Content | State |
|---|---|---|
| 1 | SQLite is the current baseline | Superseded |
| 2 | SQLite with FTS5 is the selected baseline | Active |

The correction operation executes within a SQLite transaction.

Normal retrieval returns only the active, unexpired revision.

Superseded records remain stored until their retention expires or an authorized deletion removes their content.

---

# 10. Memory Lifecycle & Retention

```mermaid
stateDiagram-v2
    [*] --> Active: Authorized ingestion

    Active --> Superseded: Correction
    Active --> Expired: Expiry cleanup
    Active --> Deleted: Authorized deletion

    Superseded --> Expired: Expiry cleanup
    Superseded --> Deleted: Record deletion

    Expired --> [*]
    Deleted --> [*]
```

### Lifecycle semantics

| State | Available through normal retrieval? | Content retained? |
|---|---|---|
| Active and unexpired | Yes | Yes |
| Active but expired | No | Until cleanup |
| Superseded | No | Until cleanup or deletion |
| Expired after cleanup | No | Logically redacted |
| Deleted | No | Logically redacted |

### Expiration cleanup

```python
removed = memory.purge_expired()
```

This operation redacts the content and source fields of expired active and superseded records.

Expiration filtering occurs during retrieval even when cleanup has not yet been executed.

Automatic background cleanup is not implemented.

---

## 11. Memory Deletion

R046 implements logical deletion across revisions of an active memory record.

```python
memory.delete(
    key=record_id,
    scope="project:ambios",
    authorized=True
)
```

### Deletion coverage

| Storage location | R046 behavior |
|---|---|
| Active record content | Redacted |
| Superseded revision content | Redacted |
| Source reference | Redacted |
| Record identity | Retained |
| Revision metadata | Retained |
| Search indexes | FTS index not yet implemented |
| Context caches | Not yet implemented |
| Database backups | Not handled |
| Physical database pages | Secure erasure not guaranteed |

Deletion currently requires an active, unexpired record. Expired records must be processed through expiration cleanup.

AMBIOS must not claim permanent or forensic deletion based on this implementation.

---

# 12. Memory and Operational Authority

The original AMBIOS permission architecture remains independent of the memory subsystem.

```mermaid
flowchart TB
    MEMORY[(Organizational Memory)]
    MODEL[Specialist Intelligence]
    PROPOSAL[Proposed Action]
    GOV[Canonical Governance]
    HUMAN[Human Authorization]
    EXECUTE[Managed Execution]

    MEMORY --> MODEL
    MODEL --> PROPOSAL
    PROPOSAL --> GOV
    HUMAN --> GOV
    GOV -->|Authorized| EXECUTE
    GOV -->|Denied| REJECT[Reject]
```

### Authority matrix

| Information source | Grants operational authority? |
|---|---|
| Memory record | No |
| Previous successful assignment | No |
| Remembered human preference | No |
| Specialist profile | No |
| Model-generated procedure | No |
| Retrieved artifact | No |
| Current canonical authorization | Within enforced scope |

A remembered procedure may help a specialist determine what to propose. It cannot independently authorize the proposed operation.

This principle will become particularly important when AMBIOS eventually supports reusable procedures and adaptive specialist behavior.

---

## 13. Intended Workforce Experience

The following scenarios describe the intended future behavior enabled by the memory architecture. They are not yet integrated end-to-end features.

### Scenario A — Project continuity

**You:**

> Ambios, continue investigating the architecture we reviewed yesterday.

The future Context Broker retrieves relevant project decisions, previous assignment references and retained findings instead of requiring you to explain the entire project again.

### Scenario B — Human correction

**You:**

> We are using Vulkan first, not ROCm. Update that decision.

AMBIOS proposes a correction to the relevant project memory. After authorization, a new revision supersedes the previous record.

### Scenario C — Specialist collaboration

The research specialist produces an accepted report. A future engineering specialist receives only the relevant, authorized knowledge from that report.

### Scenario D — Retention boundary

A temporary assignment contains information that should not remain permanently available.

AMBIOS retains it only if authorized and excludes it from future retrieval once its retention period expires.

---

# 14. Actual Automated Test Results

The memory subsystem was executed against real temporary SQLite databases.

```text
test_correction .............. ok
test_delete .................. ok
test_delete_denied ........... ok
test_denied .................. ok
test_expiry .................. ok
test_invalid ................. ok
test_persistence ............. ok
test_provenance .............. ok
test_scope ................... ok
test_wrong_scope_mutation .... ok

----------------------------------------------------------------------
Ran 10 tests in 0.085s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| MEM-T001 | Unauthorized retention rejected | PASS |
| MEM-T002 | Memory survives database closure and reopening | PASS |
| MEM-T003 | Different scope cannot retrieve record | PASS |
| MEM-T004 | Expired records excluded and cleaned | PASS |
| MEM-T005 | Corrections produce new revisions | PASS |
| MEM-T006 | Deletion redacts multiple revisions | PASS |
| MEM-T007 | Invalid scope, size and retention rejected | PASS |
| MEM-T008 | Provenance and assurance retained | PASS |
| MEM-T009 | Cross-scope mutation rejected | PASS |
| MEM-T010 | Unauthorized deletion rejected | PASS |
| **Total** | | **10/10 PASS** |

### Qualification boundaries

| Component | Test method |
|---|---|
| SQLite storage | Actual execution |
| Database reopening | Actual execution |
| Revision transactions | Actual execution |
| Scope filtering | Actual execution |
| Logical deletion | Actual execution |
| Expiration | Controlled clock |
| Human authentication | Not tested |
| Concurrent writers | Not tested |
| Daemon integration | Not implemented |
| Model integration | Not implemented |

---

## 15. Reproducing the Implementation

### Step 1 — Extract the release

```bash
unzip ambios-r046.zip
cd ambios-r046
```

### Step 2 — Execute the memory tests

```bash
cd services/memory

python3 -m unittest -v test_memory_kernel
```

### Step 3 — Create a private memory directory

```bash
mkdir -p ~/.local/share/ambios/memory
chmod 700 ~/.local/share/ambios/memory
umask 077
```

### Step 4 — Demonstrate persistent memory

From `services/memory`:

```python
from pathlib import Path
from memory_kernel import Memory

path = (
    Path.home()
    / ".local/share/ambios/memory/knowledge.db"
)

memory = Memory(path)

record = memory.add(
    scope="project:ambios",
    content="AMBIOS owns canonical assignment state.",
    source="human:architecture-decision",
    ttl=86400,
    authorized=True
)

print(memory.get(record, "project:ambios"))

memory.close()
```

### Step 5 — Retrieve retained project knowledge

```python
memory = Memory(path)

for record in memory.list("project:ambios"):
    print(record["content"])

memory.close()
```

No model weights, API credentials or additional Python packages are required.

---

## 16. Updated Repository Structure

```text
ambios-r046/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── services/
│   ├── core/
│   │   ├── ambiosd.py
│   │   ├── ambiosctl.py
│   │   ├── conversation.py
│   │   └── intelligence.py
│   │
│   ├── voice/
│   │   └── voice_gateway.py
│   │
│   ├── desktop/
│   │   └── ambient_hud.py
│   │
│   ├── workforce/
│   │   ├── registry.py
│   │   ├── profiles.json
│   │   └── INTEGRATION.md
│   │
│   └── memory/                     # NEW
│       ├── memory_kernel.py
│       ├── test_memory_kernel.py
│       ├── results.txt
│       └── README.md
│
├── qualification/
├── experiments/
└── docs/
```

The canonical daemon, workforce, desktop and voice implementations remain unchanged in R046.

---

# 17. Product Readiness Dashboard

| Subsystem | Status |
|---|---|
| Durable Task Kernel | 🟢 Tested |
| Capability Gateway | 🟢 Tested |
| Execution Supervisor | 🟢 Tested |
| Canonical daemon | 🟢 Tested |
| Evidence Broker | 🟢 Tested |
| Conversational Gateway | 🟢 Fixture tested |
| Actual model inference | 🟡 Qualification pending |
| Physical Voice Gateway | 🟡 Hardware pending |
| Ambient Desktop HUD | 🟢 Prototype tested |
| Native Specialist Registry | 🟢 Tested |
| Workforce orchestration | 🟢 Deterministic baseline |
| Durable delegation plans | 🟢 Tested |
| Execution-time model budget | 🟢 Tested |
| Independent semantic review | 🟡 Pending |
| Governed Memory Kernel | 🟢 Standalone tested |
| Memory persistence | 🟢 Tested |
| Memory revision history | 🟢 Tested |
| Memory authorization integration | 🟡 Pending |
| FTS5 retrieval | 🔵 Next |
| Context Broker | 🔵 Next |
| Independent OS isolation | 🔴 Blocked |
| Private alpha | ⚪ Pending |

---

## 18. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Standalone memory module | Establish storage behavior before daemon integration |
| SQLite | Avoid unnecessary infrastructure |
| Separate memory database | Provisional storage separation |
| Exact scope matching | Avoid premature hierarchical access rules |
| Maximum 8,000 characters | Provisional record-size constraint |
| Maximum one-year retention | Provisional retention constraint |
| Default provisional assurance | Avoid treating stored information as verified fact |
| Trusted authorization flags | Not independent authenti
