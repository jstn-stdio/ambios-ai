---
source_id: "AMB-R045"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-029-bbb21bce-4e87-463f-8593-6620bc4e05cf.md"
release_id: "R045"
---

# AMBIOS AI — AMB-R045
## Operational Workforce Orchestration & Deterministic Review

| Metadata | Status |
|---|---|
| Release ID | `AMB-R045` |
| Previous release | R044 |
| Work package | WP-009 |
| Canonical workforce integration | 🟢 Implemented |
| Durable delegation plans | 🟢 Implemented |
| Specialist lifecycle events | 🟢 Implemented |
| Execution-time model budget | 🟢 Implemented |
| Deterministic review | 🟢 Tested |
| Independent semantic review | 🟡 Pending |
| Fresh automated tests | **8/8 passed** |
| Initial test errors | 1 — resolved |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

R045 connects the specialist registry introduced in R044 to the canonical AMBIOS daemon.

Previously, AMBIOS could generate a workforce delegation plan but could not operationally integrate that plan into its execution lifecycle. This release establishes the first integrated, deterministic research-and-review workforce.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R044 foundation, updated canonical runtime, workforce integration and fresh test evidence.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Updated canonical daemon | :chatgpt-content-reference{index="2"} |
| Workforce integration tests | :chatgpt-content-reference{index="3"} |
| Fresh workforce test results | :chatgpt-content-reference{index="4"} |
| Canonical regression results | :chatgpt-content-reference{index="5"} |
| Initial test failure | :chatgpt-content-reference{index="6"} |
| Integration documentation | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

## 02. Architectural Evolution

| Release | Workforce capability |
|---|---|
| R020 | Individual agent execution harness |
| R021 | Simulated researcher-reviewer coordination |
| R031 | Canonical managed execution |
| R032 | Optional intelligence-assisted analysis |
| R033 | Conversational delegation |
| R042 | Voice-based assignment proposals |
| R043 | Desktop authorization interface |
| R044 | Specialist registry and advisory plans |
| **R045** | **Persisted workforce plans integrated into canonical execution** |

AMBIOS is progressively establishing the infrastructure required for a coordinated AI workforce rather than simply adding multiple chatbot personalities.

---

## 03. Operational Workforce Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    HUD[Ambient Desktop / Voice / CLI]
    CIG[Conversational Gateway]
    GOV[Capability Gateway]
    DAEMON[Canonical Daemon]
    DB[(SQLite Durable State)]

    HUMAN --> HUD
    HUD --> CIG
    CIG --> GOV
    GOV --> DAEMON

    DAEMON --> CAPTURE[Sealed Evidence Capture]
    CAPTURE --> COS[Deterministic Coordinator]

    REGISTRY[Specialist Registry] --> COS

    COS --> PLAN[Workforce Delegation Plan]
    PLAN --> DB
    PLAN --> RESEARCHER[Research Specialist]

    RESEARCHER --> CANDIDATE[Candidate Inventory]
    CANDIDATE --> REVIEWER[Review Specialist]

    REVIEWER --> ACCEPT{Deterministic Acceptance}

    ACCEPT -->|Mismatch| FAIL[Failed Assignment]
    ACCEPT -->|Match| OPTIONAL{Authorized Model Analysis?}

    OPTIONAL -->|Yes| BUDGET[Reserve Model Call]
    BUDGET --> MODEL[Local Intelligence Provider]
    MODEL --> ARTIFACT[Final Artifact]

    OPTIONAL -->|No| ARTIFACT

    ARTIFACT --> DB
    DB --> HUD

    style COS fill:#166534,color:#fff
    style PLAN fill:#166534,color:#fff
    style BUDGET fill:#166534,color:#fff
```

The workforce now operates within the canonical daemon's existing task lifecycle.

However, the coordinator and reviewer are currently deterministic implementations, not autonomous language-model-driven specialists.

---

## 04. Workforce Implementation Coverage

| ID | Component | R045 status |
|---|---|---|
| WF-001 | Canonical workforce coordination | Implemented |
| WF-002 | Persisted delegation plan | Implemented |
| WF-003 | Canonical parent-scope resolution | Implemented |
| WF-004 | Researcher execution adapter | Existing worker integrated |
| WF-005 | Reviewer execution adapter | Existing verifier integrated |
| WF-006 | Structured artifact handoff | In-memory implementation |
| WF-007 | Execution-time model-call budget | Implemented |
| WF-008 | Bounded revisions | Disabled — zero revisions |
| WF-009 | Acceptance criteria validation | Deterministic |
| WF-010 | Specialist lifecycle events | Implemented |
| WF-011 | Cancellation propagation | Tested |
| WF-012 | Failure and recovery qualification | Partial |
| WF-013 | Independent semantic review | Pending |

The most significant change is that workforce planning is now bound to canonical authorization and durable task state.

---

# 05. Durable Workforce Plans

R045 introduces a new SQLite table for workforce execution records.

```sql
CREATE TABLE IF NOT EXISTS workforce_runs (
    task TEXT PRIMARY KEY REFERENCES tasks(id),
    plan TEXT NOT NULL,
    calls INTEGER NOT NULL DEFAULT 0
);
```

| Field | Responsibility |
|---|---|
| `task` | Canonical assignment identity |
| `plan` | Persisted specialist delegation plan |
| `calls` | Reserved model-call count |

### Persistence lifecycle

```mermaid
flowchart LR
    TASK[Authorized Task]
    CAPTURE[Sealed Capture]
    PLAN[Generate Plan]
    STORE[(Persist Plan)]
    RESEARCH[Research Execution]
    REVIEW[Review Execution]
    ACCEPT[Acceptance]

    TASK --> CAPTURE
    CAPTURE --> PLAN
    PLAN --> STORE
    STORE --> RESEARCH
    RESEARCH --> REVIEW
    REVIEW --> ACCEPT
```

The plan is persisted before specialist research begins.

If a subsequent attempt produces a different delegation plan, the runtime rejects the mismatch instead of silently replacing the original plan.

### Current persistence guarantees

| Property | Status |
|---|---|
| Plan survives database closure | Stored durably |
| Plan associated with canonical task | Implemented |
| Model reservations persisted | Implemented |
| Changed plan rejected on retry | Implemented |
| Intermediate research artifact persisted | Not implemented |
| Sealed evidence survives daemon restart | Not implemented |
| Full workflow checkpoint recovery | Pending |

---

## 06. Canonical Authority Resolution

The R044 planner accepted parent capabilities supplied by its caller. That was appropriate for an isolated planning experiment but insufficient for operational execution.

R045 derives the planning scope from the canonical authorization mechanism.

```python
authorized = self.authorize(
    task,
    attempt,
    CAP,
    c["files"]
)

plan = self.registry.plan(
    [authorized["capability"]],
    max_calls=2,
    max_revisions=0
)
```

### Authority chain

```mermaid
flowchart TD
    HUMAN[Human Authorization]
    CONTRACT[Persisted Repository Contract]
    ACTIVE[Active Attempt Validation]
    SCOPE[Canonical Capability Resolution]
    REGISTRY[Specialist Eligibility]
    PLAN[Attenuated Delegation Plan]
    EXECUTE[Managed Execution]

    HUMAN --> CONTRACT
    CONTRACT --> ACTIVE
    ACTIVE --> SCOPE
    SCOPE --> REGISTRY
    REGISTRY --> PLAN
    PLAN --> EXECUTE
```

The registry cannot independently grant operational authority.

| Authority source | Can grant execution permissions? |
|---|---|
| Language model | No |
| Specialist profile | No |
| Retrieved memory | No |
| Delegation plan | No |
| Recognized speech | No |
| Canonical authorized contract | Yes, within enforced scope |

The inherited same-user IPC trust model remains a limitation. Independent human authentication has not yet been implemented.

---

# 07. Operational Specialist Identities

| Specialist | Operational responsibility | Execution mechanism |
|---|---|---|
| `core.chief-of-staff` | Coordinate the workflow | Deterministic registry planner |
| `research.general` | Produce source inventory | Managed research subprocess |
| `quality.reviewer` | Recompute and compare inventory | Separate verification subprocess |

### Execution sequence

```mermaid
sequenceDiagram
    participant D as Canonical Daemon
    participant C as Coordinator
    participant DB as Durable Store
    participant R as Researcher
    participant Q as Reviewer

    D->>D: Validate active assignment
    D->>D: Capture sealed evidence

    D->>C: Resolve authorized capabilities
    C-->>D: Delegation plan

    D->>DB: Persist plan
    D->>R: Execute research
    R-->>D: Candidate inventory

    D->>Q: Execute verification
    Q-->>D: Recomputed inventory

    alt Inventories match
        D->>DB: Persist accepted artifact
    else Inventories differ
        D->>DB: Mark assignment failed
    end
```

Research and verification operate against the same sealed evidence snapshot.

This avoids reviewing a different repository state if the human modifies source files while the assignment is running.

---

## 08. Specialist Lifecycle Events

R045 adds workforce-specific events to the existing canonical event system.

| Event | Meaning |
|---|---|
| `workforce.planned` | Delegation plan persisted |
| `specialist.started` | Specialist stage dispatched or about to dispatch |
| `specialist.completed` | Specialist stage accepted |
| `workforce.model_reserved` | Model-call reservation persisted |
| `task.completed` | Final artifact accepted |
| `action.failed` | Execution or validation failure |
| `action.outcome_unknown` | Interrupted action requiring conservative treatment |

### Example specialist event

```json
{
  "type": "specialist.started",
  "data": {
    "profile": "research.general",
    "attempt": "attempt-id"
  }
}
```

These events provide the foundation for a future workforce activity interface.

```text
AMBIOS WORKFORCE
──────────────────────────────────────

Chief of Staff
  ✓ Delegation plan established

Research Specialist
  ✓ Repository inventory produced

Quality Reviewer
  ✓ Deterministic verification passed

Assignment
  ✓ Artifact available
```

This is an illustrative representation of how the existing events could be displayed. The R043 desktop interface has not yet been updated with dedicated specialist activity cards.

---

# 09. Execution-Time Intelligence Budget

R044 validated declared budgets. R045 introduces actual durable model-call reservations.

### Operational budget

| Resource | R045 limit |
|---|---:|
| Logical specialist identities | 3 |
| Model-call reservations per task | 2 |
| Normal deterministic execution | 0 model calls |
| Normal intelligence-assisted execution | 1 model call |
| Review revisions | 0 |
| Parallel workforce workers | 1 |
| Delegation depth | 1 |
| Default external API budget | $0 |

The operational limits are intentionally more conservative than the general R044 planning defaults.

### Budget enforcement

```mermaid
flowchart TD
    REQUEST[Optional Model Request]
    AUTH{Assignment Still Authorized?}
    BUDGET{Reservation Available?}
    RESERVE[Persist Reservation]
    CALL[Dispatch Model Worker]

    REQUEST --> AUTH
    AUTH -->|No| DENY[Reject]
    AUTH -->|Yes| BUDGET

    BUDGET -->|No| DENY
    BUDGET -->|Yes| RESERVE
    RESERVE --> CALL
```

The reservation occurs before dispatching the model worker.

```python
if row["calls"] >= plan["budget"]["model_calls"]:
    raise PermissionError("model budget exhausted")
```

Reservations are not automatically refunded when a request fails. This conservative approach prevents repeated failures from silently expanding the assignment's inference budget.

| Scenario | Result |
|---|---|
| First reservation | Accepted |
| Second reservation | Accepted |
| Third reservation | Rejected |
| Reservation after cancellation | Rejected |
| Failed model dispatch | Reservation remains consumed |
| Retried assignment | Existing reservation count retained |

The budget limits reserved requests, not tokens, GPU time or actual provider billing.

---

## 10. Deterministic Review & Acceptance

The reviewer independently executes the inventory computation in a separate managed subprocess.

However, it uses the same deterministic algorithm as the researcher.

| Verification dimension | Status |
|---|---|
| Separate worker execution | Implemented |
| Shared immutable evidence | Implemented |
| Exact inventory comparison | Implemented |
| Authorized file coverage | Implemented |
| Active-attempt validation | Implemented |
| Fabricated model quotation rejection | Existing implementation |
| Independent review algorithm | Not implemented |
| Semantic correctness | Not verified |
| Adversarial reasoning review | Not implemented |

### Assurance distinction

| Assurance level | Meaning | R045 |
|---|---|---|
| Structural | Output conforms to expected format | Supported |
| Deterministic | Recomputed result matches | Supported |
| Evidence-grounded | Citation matches captured evidence | Supported |
| Semantic | Conclusions correctly interpret evidence | Pending |
| Independent | Different reviewer method validates conclusions | Pending |
| Human acceptance | Human evaluates the final deliverable | External to runtime |

A matching inventory is useful evidence of execution consistency, but it does not establish that the system has identified every architectural or security issue.

---

## 11. Workforce-Enriched Artifacts

Accepted artifacts now include workforce execution metadata.

### Illustrative artifact structure

```json
{
  "snapshot_sha256": "<snapshot-digest>",
  "evidence": {
    "kind": "deterministic-source-inventory",
    "files": [],
    "findings": []
  },
  "report": "<generated-report>",
  "model_analysis_unverified": null,
  "workforce": {
    "plan": {
      "version": 1,
      "kind": "advisory-plan",
      "coordinator": "core.chief-of-staff",
      "assignments": [
        {
          "id": "research",
          "profile": "research.general",
          "profile_version": 1,
          "capabilities": [
            "repository.inspect"
          ],
          "depends_on": []
        },
        {
          "id": "review",
          "profile": "quality.reviewer",
          "profile_version": 1,
          "capabilities": [
            "repository.inspect"
          ],
          "depends_on": [
            "research"
          ]
        }
      ],
      "budget": {
        "specialists": 3,
        "model_calls": 2,
        "revisions": 0,
        "parallel_workers": 1,
        "depth": 1
      }
    },
    "reserved_model_calls": 0,
    "review": "deterministic-inventory-match"
  }
}
```

The artifact records not only the result but also the specialist plan and the type of verification applied.

This metadata will become useful when implementing governed memory, provenance and future specialist performance evaluation.

---

# 12. Cancellation & Operational Independence

```mermaid
stateDiagram-v2
    [*] --> Queued

    Queued --> Capturing
    Capturing --> Planning
    Planning --> Researching
    Researching --> Reviewing
    Reviewing --> Accepted
    Reviewing --> ModelAnalysis
    ModelAnalysis --> Accepted

    Capturing --> Cancelled
    Planning --> Cancelled
    Researching --> Cancelled
    Reviewing --> Cancelled
    ModelAnalysis --> Cancelled

    Reviewing --> Failed
    ModelAnalysis --> Failed

    Accepted --> [*]
    Cancelled --> [*]
    Failed --> [*]
```

These are conceptual execution stages; the underlying canonical task database continues to use its existing task-state representation.

### Cancellation qualification

| Behavior | Status |
|---|---|
| Cancel active repository assignment | Tested |
| Reject model reservation after cancellation | Tested |
| Prevent cancelled assignment artifact acceptance | Tested |
| Release sealed evidence descriptor | Regression passed |
| Terminate managed worker | Existing implementation |
| Cancel provider-side inference computation | Not guaranteed |
| Recover specialist execution after daemon crash | Not newly tested |

The existing principle remains unchanged:

**Interrupting a conversation is not equivalent to cancelling an assignment.**

---

# 13. Actual Automated Test Results

## New workforce integration tests

```text
test_budget ................. ok
test_cancel_fence ........... ok
test_plan_and_acceptance .... ok

----------------------------------------------------------------------
Ran 3 tests in 7.163s

OK
```

| Test | Verified behavior | Result |
|---|---|---|
| WF-IT001 | Persisted delegation plan and accepted artifact metadata | PASS |
| WF-IT002 | Durable model reservation limit | PASS |
| WF-IT003 | Cancelled attempt cannot reserve additional inference | PASS |

## Canonical runtime regression

```text
test_cancel ....... ok
test_ipc .......... ok
test_stable ....... ok
test_citations .... ok
test_runtime ...... ok

----------------------------------------------------------------------
Ran 5 tests in 16.982s

OK
```

| Test | Verified behavior | Result |
|---|---|---|
| Canonical cancellation | Active execution cancellation | PASS |
| IPC integration | Actual daemon subprocess | PASS |
| Snapshot stability | Source modification does not alter captured evidence | PASS |
| Citation validation | Invalid citations rejected | PASS |
| Intelligence integration | Actual HTTP fixture transport | PASS |

### Fresh qualification summary

| Test category | Passed |
|---|---:|
| New workforce integration | 3/3 |
| Canonical runtime regression | 5/5 |
| **Total freshly executed** | **8/8** |

These tests include actual SQLite operations, managed subprocess execution, local IPC and controlled HTTP integration.

No actual language model inference was performed.

---

## 14. Implementation Defect Investigation

### DEF-004 — Cancellation exception mismatch

The initial workforce integration test expected the canonical authorization mechanism to raise:

```python
PermissionError
```

However, the inherited task kernel rejects stale attempts using:

```text
ValueError: stale or invalid attempt
```

| Investigation | Finding |
|---|---|
| Affected test | `test_cancel_fence` |
| Authorization bypass | None observed |
| Cancelled attempt accepted | No |
| Classification | Test exception-contract mismatch |
| Runtime security defect demonstrated | No |

### Resolution

The test was corrected to accept either inherited rejection type.

```python
with self.assertRaises((PermissionError, ValueError)):
    self.r.reserve_model(task, attempt, contract)
```

The workforce integration suite was then rerun successfully.

| Metric | Initial run | Final run |
|---|---:|---:|
| Tests | 3 | 3 |
| Passed | 2 | 3 |
| Errors | 1 | 0 |

The initial failure evidence remains preserved.

A standardized authorization exception hierarchy should eventually replace these inconsistent inherited exception types.

---

# 15. Updated Repository Structure

```text
ambios-r045/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── services/
│   ├── core/
│   │   ├── ambiosd.py                    # UPDATED
│   │   ├── ambiosctl.py
│   │   ├── conversation.py
│   │   ├── intelligence.py
│   │   ├── test_ambiosd.py
│   │   ├── test_intelligence.py
│   │   ├── test_workforce_runtime.py     # NEW
│   │   ├── workforce-results.txt        # NEW
│   │   ├── workforce-regression.txt     # NEW
│   │   └── workforce-initial.txt        # NEW
│   │
│   ├── voice/
│   │   └── voice_gateway.py
│   │
│   ├── desktop/
│   │   └── ambient_hud.py
│   │
│   └── workforce/
│       ├── registry.py
│       ├── profiles.json
│       ├── test_registry.py
│       ├── README.md
│       └── INTEGRATION.md                # NEW
│
├── qualification/
├── experiments/
└── docs/
```

Unlike R044, this release modifies the canonical daemon rather than introducing only an independent subsystem.

---

## 16. Reproducing the Implementation

### Extract the release

```bash
unzip ambios-r045.zip
cd ambios-r045
```

### Execute workforce integration tests

```bash
cd services/core

python3 -m unittest -v test_workforce_ru
