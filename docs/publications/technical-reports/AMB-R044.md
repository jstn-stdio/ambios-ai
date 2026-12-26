---
source_id: "AMB-R044"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-030-bbb214b6-b7f2-4d19-9022-13e474319541.md"
release_id: "R044"
---

# AMBIOS AI — AMB-R044
## Specialist Registry & Governed Dynamic Delegation

| Metadata | Status |
|---|---|
| Release ID | `AMB-R044` |
| Previous release | R043 |
| Work packages | WP-007 / WP-008 |
| Native Specialist Registry | 🟢 Implemented |
| Deterministic specialist selection | 🟢 Implemented |
| Capability attenuation | 🟢 Planning-level implementation |
| Delegation planning | 🟢 Implemented |
| Operational workforce integration | 🟡 Pending R045 |
| Fresh automated tests | **10/10 passed** |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

This release begins implementing the organizational intelligence behind AMBIOS: a personal AI workforce composed of specialized identities, selected according to their responsibilities, skills and permitted capabilities.

Until R043, we primarily established how humans interact with AMBIOS. R044 begins establishing how AMBIOS organizes its workforce.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R043 foundation and the newly implemented workforce registry.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Specialist registry implementation | :chatgpt-content-reference{index="2"} |
| Native specialist profiles | :chatgpt-content-reference{index="3"} |
| Automated tests | :chatgpt-content-reference{index="4"} |
| Fresh execution evidence | :chatgpt-content-reference{index="5"} |
| Workforce documentation | :chatgpt-content-reference{index="6"} |
| Updated roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

---

## 02. Workforce Mental Model

AMBIOS should operate more like an organization than a collection of independent chatbots.

| Organizational concept | AMBIOS equivalent |
|---|---|
| Business owner | Human Director |
| Chief of Staff | Primary coordinating intelligence |
| Employees | Specialist agents |
| Qualifications | Skill declarations |
| Job descriptions | Specialist profiles |
| Company policies | Capability contracts |
| Project assignments | Durable tasks |
| Department coordination | Delegation router |
| Operational budget | Assignment budget |
| Quality assurance | Reviewer |
| Company knowledge | Governed memory |
| Work deliverables | Artifacts |
| Company resources | Tools, models and execution environments |

A specialist is not necessarily a separate process or a separately loaded language model. It is a logical identity with defined responsibilities, context and capability requirements.

This distinction is important for operating AMBIOS efficiently on a personal workstation.

---

## 03. Workforce Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]
    GOV[Capability Gateway]
    ROUTER[Delegation Router]
    REGISTRY[Specialist Registry]
    BUDGET[Assignment Budget]

    HUMAN --> COS
    COS --> GOV
    GOV --> ROUTER

    REGISTRY --> ROUTER
    BUDGET --> ROUTER

    ROUTER --> ELIGIBILITY[Deterministic Eligibility]
    ELIGIBILITY --> PLAN[Delegation Plan]

    PLAN --> RESEARCHER[Research Specialist]
    PLAN --> REVIEWER[Quality Reviewer]

    RESEARCHER --> ARTIFACT[Candidate Artifact]
    ARTIFACT --> REVIEWER
    REVIEWER --> ACCEPT[Acceptance Engine]
    ACCEPT --> HUMAN

    style REGISTRY fill:#166534,color:#fff
    style ELIGIBILITY fill:#166534,color:#fff
    style PLAN fill:#166534,color:#fff
```

The green components represent the primary implementation delivered in R044.

Operational execution of the resulting delegation plan remains the responsibility of R045.

---

## 04. Native Specialist Registry

The initial registry contains three P0 specialists.

| Specialist ID | Responsibility | Status |
|---|---|---|
| `core.chief-of-staff` | Assignment coordination | Implemented profile |
| `research.general` | Evidence-backed investigation | Implemented profile |
| `quality.reviewer` | Deliverable review | Implemented profile |
| `engineering.software` | Software engineering | Planned |
| `engineering.cloud` | Cloud and infrastructure | Planned |
| `security.reviewer` | Security assessment | Planned |
| `planning.general` | Structured planning | Planned |
| `automation.workflow` | Workflow engineering | Planned |
| `research.market` | Market intelligence | Planned |
| `personal.assistant` | Personal productivity | Planned |

Only the first three identities are registered in the executable R044 implementation.

### Specialist profile schema

```json
{
  "id": "research.general",
  "version": 1,
  "skills": [
    "research"
  ],
  "capabilities": [
    "repository.inspect"
  ]
}
```

| Property | Purpose |
|---|---|
| `id` | Unique specialist identity |
| `version` | Profile revision |
| `skills` | Declared responsibilities |
| `capabilities` | Requested operational capabilities |

A capability declaration is not an authorization grant.

For example, a specialist may declare `repository.inspect`, but it cannot inspect a repository unless the canonical runtime has separately authorized the operation.

---

## 05. Registry Validation

The registry validates profiles before they become eligible for selection.

| Validation rule | Enforcement |
|---|---|
| Maximum registry size | 64 KiB |
| Maximum registered profiles | 64 |
| Maximum skills per profile | 32 |
| Maximum capabilities per profile | 32 |
| Duplicate JSON keys | Rejected |
| Duplicate specialist identities | Rejected |
| Duplicate skill declarations | Rejected |
| Unknown profile fields | Rejected |
| Unsupported schema version | Rejected |
| Boolean substituted for integer version | Rejected |
| Invalid identity characters | Rejected |
| Empty skill declarations | Rejected |
| Empty capability declarations | Rejected |

### Profile lifecycle

```mermaid
stateDiagram-v2
    [*] --> Declared
    Declared --> Validating
    Validating --> Rejected: Invalid schema
    Validating --> Registered: Valid schema
    Registered --> Eligible: Assignment requirements satisfied
    Registered --> Ineligible: Requirements not satisfied
    Eligible --> Selected
    Selected --> Planned
```

The current registry loads trusted bundled configuration. Third-party profile ingestion, quarantine and activation are not implemented yet.

---

## 06. Deterministic Specialist Selection

A language model should not be the final authority deciding which specialists receive operational capabilities.

The R044 registry performs deterministic selection based on:

| Selection stage | Requirement |
|---|---|
| Parent authorization | Requested capabilities must exist in parent scope |
| Skill eligibility | Specialist must declare the required skill |
| Capability eligibility | Specialist must declare the required capabilities |
| Identity exclusion | Previously selected identities may be excluded |
| Least surplus capability | Prefer profiles declaring fewer unnecessary capabilities |
| Tie-breaking | Stable lexical specialist identity |

```mermaid
flowchart TD
    REQUEST[Assignment Requirements]
    PARENT[Supplied Parent Scope]
    CHECK{Requested Capabilities Within Scope?}

    REQUEST --> CHECK
    PARENT --> CHECK

    CHECK -->|No| DENY[Reject]
    CHECK -->|Yes| SKILL[Filter Required Skills]

    SKILL --> CAP[Filter Required Capabilities]
    CAP --> EXCLUDE[Exclude Ineligible Identities]
    EXCLUDE --> EXISTS{Eligible Specialist Exists?}

    EXISTS -->|No| DENY
    EXISTS -->|Yes| RANK[Rank Least Surplus Capability]
    RANK --> TIE[Deterministic Tie-break]
    TIE --> SELECT[Selected Specialist]
```

### Implemented selection logic

```python
def select(self, skill, required, parent, exclude=()):
    required = tokens(required)
    parent = tokens(parent)

    if not required <= parent:
        raise PermissionError("parent scope")

    eligible = [
        p for p in self._profiles.values()
        if skill in p.skills
        and required <= p.capabilities
        and p.id not in exclude
    ]

    if not eligible:
        raise PermissionError("no eligible specialist")

    return min(
        eligible,
        key=lambda p: (
            len(p.capabilities - required),
            p.id
        )
    )
```

This is deliberately simpler than the weighted specialist-ranking architecture proposed in R037.

Historical performance, domain expertise, reliability and execution cost should influence ranking only after AMBIOS has collected trustworthy operational evidence.

---

## 07. Capability Attenuation

The workforce must never expand its own authority through delegation.

### Effective authority principle

```text
Effective Specialist Authority
    ⊆ Parent Assignment Authority
    ∩ Specialist Declared Capabilities
    ∩ Assignment Requirements
    ∩ System Policy
```

R044 implements the planning-level checks involving the first three elements. Full system-policy enforcement remains with the canonical capability gateway.

### Example

Suppose the parent assignment possesses:

```json
[
  "repository.inspect",
  "filesystem.write"
]
```

The research assignment requires only:

```json
[
  "repository.inspect"
]
```

The generated research plan contains:

```json
{
  "profile": "research.general",
  "capabilities": [
    "repository.inspect"
  ]
}
```

The unnecessary `filesystem.write` capability is not propagated.

### Authorization scenarios

| Parent scope | Required capability | Result |
|---|---|---|
| Repository inspection | Repository inspection | Eligible |
| Repository inspection + filesystem write | Repository inspection | Attenuated |
| Filesystem write only | Repository inspection | Denied |
| Filesystem write | Unsupported specialist write capability | Denied |
| Valid capability | Unknown specialist skill | Denied |

These behaviors are covered by the fresh automated tests.

---

## 08. Governed Delegation Planning

The initial workforce plan consists of a coordinator and two sequential specialist assignments.

```mermaid
flowchart LR
    COS[Chief of Staff]
    R[Researcher]
    A[Candidate Artifact]
    Q[Reviewer]
    F[Final Acceptance]

    COS --> R
    R --> A
    A --> Q
    Q --> F
```

### Example generated delegation plan

```json
{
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
    "model_calls": 12,
    "revisions": 2,
    "parallel_workers": 1,
    "depth": 1
  }
}
```

The `advisory-plan` classification is intentional.

This object describes a proposed workflow. It is not a capability lease, execution token or permission contract.

---

## 09. Assignment Budget

Autonomous workforce systems can become inefficient when agents repeatedly delegate, generate unnecessary responses or enter recursive review loops.

R044 introduces validated planning budgets.

| Budget dimension | Default | Accepted range |
|---|---:|---|
| Specialist identities | 3 | Exactly 3 for MVP |
| Model calls | 12 | 2–12 |
| Review revisions | 2 | 0–2 |
| Parallel workers | 1 | Fixed |
| Delegation depth | 1 | Fixed |

The planner also rejects a model-call budget that cannot accommodate its requested revision allowance under the initial budgeting formula.

### Budget rejection examples

| Requested configuration | Result |
|---|---|
| 12 model calls, 2 revisions | Accepted |
| 2 model calls, 0 revisions | Accepted |
| 3 model calls, 2 revisions | Rejected |
| 4 specialist identities | Rejected |
| 3 revisions | Rejected |
| Boolean value as model-call budget | Rejected |

**Important:** R044 validates budget declarations. It does not yet count actual inference calls or enforce execution-time resource consumption.

That enforcement belongs in the operational workforce supervisor.

---

## 10. Shared Intelligence Architecture

The workforce does not require a dedicated model instance for every specialist.

```mermaid
flowchart TB
    subgraph WORKFORCE[Logical Workforce]
        COS[Chief of Staff]
        RES[Researcher]
        REV[Reviewer]
        ENG[Future Engineer]
        PLAN[Future Planner]
    end

    COS --> QUEUE[Shared Inference Queue]
    RES --> QUEUE
    REV --> QUEUE
    ENG --> QUEUE
    PLAN --> QUEUE

    QUEUE --> MODEL[Resident Language Model]
    MODEL --> GPU[AMD RX 6700 XT]
```

For your workstation, this remains the preferred architecture over loading multiple independent models simultaneously.

| Resource | Initial target |
|---|---|
| Resident language models | 1 |
| Logical specialist identities | 3 |
| Concurrent inference requests | 1 |
| Concurrent workforce workers | 1 initially |
| Background model-call budget | 12 per assignment |
| External inference budget | $0 by default |
| GPU memory | Shared with human applications |

The inference queue and scheduler shown above remain planned components.

---

## 11. Relationship to Existing Agent Frameworks

The original AMBIOS research considered existing workforce systems such as Ruflo, Agency Agents, Freefall, NOCA and OpenUltron.

R044 establishes a native representation into which compatible external capabilities could eventually be integrated.

| Candidate | Potential integration role | R044 status |
|---|---|---|
| Ruflo | External swarm orchestration adapter | Deferred |
| Agency Agents | Specialist profile source | Deferred |
| OpenJarvis | Local intelligence infrastructure | Candidate |
| OpenUltron | Ambient interaction reference | Reference |
| Freefall | Voice and interaction reference | Reference |
| NVIDIA NOCA | Independent execution environment | Qualification pending |
| OpenCode | External coding specialist runtime | Deferred |
| Pydantic AI | Typed agent execution harness | Candidate |
| AMBIOS native registry | Canonical specialist identities | Implemented |

The intention is not to rebuild every existing framework.

AMBIOS should retain ownership of canonical assignments, permissions, specialist identities, memory, acceptance criteria and lifecycle management while integrating qualified external implementations where useful.

No new external repository audits or third-party integrations were performed during R044.

---

## 12. Actual Automated Test Results

The new workforce registry test suite was executed successfully.

```text
test_attenuation ...... ok
test_budget ........... ok
test_denied ........... ok
test_deterministic .... ok
test_duplicate ........ ok
test_exclusion ........ ok
test_no_grant ......... ok
test_plan ............. ok
test_profile_schema ... ok
test_unknown .......... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| WF-T001 | Unnecessary capabilities are not propagated | PASS |
| WF-T002 | Invalid assignment budgets rejected | PASS |
| WF-T003 | Parent authority cannot be exceeded | PASS |
| WF-T004 | Identical input produces identical plan | PASS |
| WF-T005 | Duplicate JSON keys rejected | PASS |
| WF-T006 | Excluded specialist cannot be selected | PASS |
| WF-T007 | Unsupported specialist capability rejected | PASS |
| WF-T008 | Researcher and reviewer dependency established | PASS |
| WF-T009 | Invalid profile schema rejected | PASS |
| WF-T010 | Unknown specialist skill rejected | PASS |
| **Total** | | **10/10 PASS** |

All ten tests are freshly executed unit tests. No model inference, daemon execution or actual multi-agent reasoning was involved.

---

## 13. Security & Governance

| Threat | R044 mitigation | Qualification |
|---|---|---|
| Specialist requests excessive permissions | Capability subset checks | Tested |
| Model invents unsupported capabilities | Registry eligibility filtering | Planning-level |
| Invalid profile configuration | Strict schema validation | Tested |
| Duplicate configuration keys | Strict JSON parsing | Tested |
| Researcher selects itself as reviewer | Identity exclusion | Tested |
| Unbounded revision configuration | Budget validation | Tested |
| Recursive delegation | Fixed planning depth | Implemented |
| Third-party malicious profiles | No external ingestion interface | Restricted |
| Runtime capability bypass | Canonical governance required | Pending integration |
| Fabricated specialist conclusions | Acceptance and review required | Pending |
| Compromised execution process | Independent isolation required | Pending |

Distinct specialist identities do not guarantee independent reasoning. If the researcher and reviewer use the same model, they may share the same biases and failure modes.

Deterministic verification must remain part of the acceptance process.

---

## 14. Reproducing the Implementation

### Step 1 — Extract the release

```bash
unzip ambios-r044.zip
cd ambios-r044
```

### Step 2 — Run workforce registry tests

```bash
cd services/workforce

python3 -m unittest -v test_registry
```

### Step 3 — Generate a native delegation plan

```bash
python3 -c '
from registry import Registry
import json

registry = Registry.native()

plan = registry.plan([
    "repository.inspect"
])

print(json.dumps(plan, indent=2))
'
```

### Step 4 — Test capability attenuation

```bash
python3 -c '
from registry import Registry
import json

registry = Registry.native()

plan = registry.plan([
    "repository.inspect",
    "filesystem.write"
])

print(json.dumps(plan, indent=2))
'
```

The generated specialist assignments should contain only `repository.inspect`.

No additional dependencies, model weights or API credentials are required to reproduce these tests.

---

## 15. Updated Repository Structure

```text
ambios-r044/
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
│   │   ├── voice_gateway.py
│   │   └── test_voice_gateway.py
│   │
│   ├── desktop/
│   │   ├── ambient_hud.py
│   │   └── test_ambient_hud.py
│   │
│   └── workforce/                 # NEW
│       ├── registry.py
│       ├── profiles.json
│       ├── test_registry.py
│       ├── results.txt
│       └── README.md
│
├── qualification/
│   ├── regression.py
│   └── inference/
│
├── experiments/
└── docs/
```

The canonical daemon, voice gateway and desktop HUD remain unchanged in this release.

---

## 16. Engineering Evidence Accounting

| Release | Recorded passing tests |
|---|---:|
| R040 — Consolidated regression | 141 |
| R041 — Intelligence qualification | 6 |
| R042 — Voice gateway | 8 |
| R043 — Ambient HUD | 6 |
| R044 — Specialist registry | 10 |
| **Combined recorded passing tests** | **171** |

Only the ten R044 tests were freshly executed in this phase.

The combined count must not be interpreted as a fresh consolidated regression result.

---

## 17. Product Readiness Dashboard

| Subsystem | Status |
|---|---|
| Durable Task Kernel | 🟢 Tested |
| Capability Gateway | 🟢 Tested |
| Execution Supervisor | 🟢 Tested |
| Canonical daemon | 🟢 Tested |
| Evidence Broker | 🟢 Tested |
| Conversational Gateway | 🟢 Fixture tested |
| Intelligence qualification harness | 🟢 Implemented |
| Actual model inference | 🟡 Qualification pending |
| Physical Voice Gateway | 🟡 Hardware pending |
| Ambient Desktop HUD | 🟢 Prototype tested |
| Native Specialist Registry | 🟢 Implemented |
| Specialist eligibility | 🟢 Tested |
| Capability attenuation | 🟢 Planning-level tested |
| Delegation planning | 🟢 Tested |
| Execution-time budget enforcement | ⚪ Pending |
| Operational workforce orchestration | 🔵 Next |
| Governed memory | ⚪ Pending |
| Contex
