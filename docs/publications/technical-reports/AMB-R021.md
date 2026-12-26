---
source_id: "AMB-R021"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-053-bbb21f9c-7a86-44bc-b8c0-1d201fa3c0c8.md"
release_id: "R021"
---

# AMBIOS AI — AMB-R021
## Specialist Workforce, Chief of Staff & Multi-Agent Coordination

| Metadata | Status |
|---|---|
| Research ID | `AMB-R021` |
| Previous phase | Native Agent Harness |
| Current phase | Workforce Orchestration |
| Project version | Foundation v0.8 |
| Experiment | FE-008 |
| New automated tests | **10/10 passed** |
| Evidence level | E3 — Executed deterministic prototype |
| Workforce roles | Chief of Staff, Researcher, Reviewer |
| External dependencies | Zero |
| API expenditure | $0 |
| Real multi-agent intelligence | Pending |
| Production qualification | Pending |

---

## 01. Architectural Significance

This phase begins transforming AMBIOS from a single-agent execution system into a coordinated personal AI workforce.

The intended experience is that you delegate an objective through your microphone or phone, continue your own activities, and allow AMBIOS to determine which specialists are needed, coordinate their work and return a verified deliverable.

You should not need to manually manage every agent, prompt, tool call or intermediate operation.

### Workforce operating model

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]
    RESEARCHER[Researcher]
    ENGINEER[Engineer]
    REVIEWER[Reviewer]
    SECURITY[Security Specialist]
    VERIFY[Verification Gate]

    HUMAN --> COS
    COS --> RESEARCHER
    COS -.-> ENGINEER
    COS -.-> SECURITY

    RESEARCHER --> REVIEWER
    ENGINEER -.-> REVIEWER
    SECURITY -.-> REVIEWER

    REVIEWER --> VERIFY
    VERIFY --> COS
    COS --> HUMAN
```

Solid connections represent the initial experimental workflow. Dashed connections represent future workforce capabilities.

---

## 02. Workforce Design Philosophy

AMBIOS should not create a large collection of agents merely because multi-agent orchestration is technically possible.

It should employ the **minimum sufficient workforce** for each assignment.

| Assignment complexity | Intended orchestration |
|---|---|
| Simple question | Conversational intelligence |
| Deterministic operation | Direct governed tool |
| Straightforward investigation | Single specialist |
| Evidence-sensitive investigation | Specialist and reviewer |
| Complex implementation | Multiple coordinated specialists |
| Independent subtasks | Bounded parallel workforce |
| Long-running objective | Durable workflow with checkpoints |
| High-risk operation | Specialist with human authorization |

This avoids unnecessary model calls, resource consumption, coordination overhead and conflicting agent decisions.

---

## 03. Workforce Hierarchy

| Level | Role | Authority |
|---|---|---|
| L0 | Human Director | Defines objectives and grants permissions |
| L1 | Chief of Staff | Coordinates assignments within granted authority |
| L2 | Specialist | Performs delegated responsibilities |
| L3 | Reviewer | Evaluates evidence and requests revisions |
| System | Governance Kernel | Enforces permissions independently |
| System | Verification Engine | Enforces acceptance requirements |

The Governance Kernel and Verification Engine are not subordinate to the Chief of Staff.

A model-generated decision cannot override deterministic security restrictions or acceptance requirements.

---

## 04. Implemented Workforce Components

| Component | Status |
|---|---|
| Chief of Staff coordination | Implemented — deterministic |
| Researcher execution | Integrated with R020 harness |
| Reviewer | Implemented — deterministic |
| Assignment contract | Implemented |
| Delegation scope attenuation | Implemented |
| Required evidence coverage | Implemented |
| Structured inter-role artifacts | Implemented |
| Bounded revision mechanism | Implemented |
| Independent acceptance gate | Implemented |
| Reviewer override prevention | Tested |
| Workforce execution trace | Implemented |
| Single-agent comparison fixture | Tested |
| Parallel specialist execution | Pending |
| Durable workforce state | Pending |
| Model-driven task decomposition | Pending |
| Real specialist intelligence | Pending |

---

## 05. Chief of Staff

The Chief of Staff becomes the primary operational coordinator between the human and the workforce.

### Intended responsibilities

| Responsibility | Description |
|---|---|
| Objective interpretation | Determine what the human wants accomplished |
| Assignment decomposition | Identify necessary subtasks |
| Workforce selection | Select appropriate specialists |
| Delegation | Assign bounded responsibilities |
| Dependency management | Coordinate execution order |
| Progress aggregation | Maintain a coherent assignment overview |
| Review coordination | Request independent evaluation |
| Escalation | Identify when human intervention is necessary |
| Final delivery | Present verified results |

### Current implementation

The prototype performs deterministic delegation and review coordination. It does not yet interpret arbitrary natural-language objectives or autonomously construct execution plans.

```mermaid
flowchart TD
    OBJECTIVE[Human Assignment]
    SCOPE[Validate Assignment Scope]
    DELEGATE[Delegate to Researcher]
    RESULT[Collect Findings]
    REVIEW[Request Review]
    GATE{Acceptance Requirements Met?}
    BUDGET{Revision Budget Remaining?}
    COMPLETE[Return Verified Fixture]
    FAIL[Reject Completion]

    OBJECTIVE --> SCOPE
    SCOPE --> DELEGATE
    DELEGATE --> RESULT
    RESULT --> REVIEW
    REVIEW --> GATE
    GATE -->|Yes| COMPLETE
    GATE -->|No| BUDGET
    BUDGET -->|Yes| DELEGATE
    BUDGET -->|No| FAIL
```

---

## 06. Assignment Contract

The experiment introduces an immutable assignment representation.

```python
@dataclass(frozen=True)
class Assignment:
    task: str
    objective: str
    scope: frozenset[str]
    required: frozenset[str]
```

| Field | Responsibility |
|---|---|
| `task` | Canonical assignment identifier |
| `objective` | Human-defined objective |
| `scope` | Maximum authorized fixture resources |
| `required` | Mandatory evidence coverage |

The distinction between authorized resources and required evidence is important.

An agent may be permitted to access several resources without being required to use all of them. Conversely, an assignment cannot be considered complete when mandatory evidence is missing.

---

## 07. Delegation Authority

Workforce delegation must never expand the authority granted by the human.

```text
Delegated Authority
    ⊆ Assignment Authority
    ⊆ Human-Granted Authority
    ⊆ System Security Boundary
```

### Experimental example

| Resource | Assignment | Researcher |
|---|---|---|
| `repository.source` | Allowed | Allowed |
| `repository.metadata` | Not granted | Denied |
| `host.credentials` | Not granted | Denied |
| `host.personal-files` | Not granted | Denied |

The implementation rejects delegation when the delegated scope exceeds the assignment scope, excludes mandatory resources or contains unknown fixture resources.

These restrictions remain application-level controls. Independent OS enforcement is still pending.

---

## 08. Researcher

The Researcher reuses the R020 native intelligence harness rather than introducing another execution framework.

```mermaid
flowchart LR
    COS[Chief of Staff]
    CONTEXT[Scoped Context]
    RESEARCHER[Researcher]
    HARNESS[Native Harness]
    PROVIDER[Mock Provider]
    TOOL[Synthetic Resource Reader]
    ARTIFACT[Structured Findings]

    COS --> CONTEXT
    CONTEXT --> RESEARCHER
    RESEARCHER --> HARNESS
    HARNESS --> PROVIDER
    HARNESS --> TOOL
    TOOL --> HARNESS
    HARNESS --> ARTIFACT
```

| Researcher capability | Status |
|---|---|
| Scoped resource access | Implemented |
| Provider abstraction | Implemented |
| Structured findings | Implemented |
| Evidence-reference validation | Implemented |
| Model-call limits | Implemented |
| Real repository investigation | Pending |
| External web research | Pending |
| Browser operation | Pending |
| Terminal operation | Disabled |

---

## 09. Reviewer

The Reviewer provides a second acceptance stage after the researcher's initial evidence validation.

The current reviewer evaluates mandatory resource coverage and exact fixture text.

| Verification | Researcher harness | Reviewer |
|---|---|---|
| Resource was observed | Yes | Relies on harness |
| Quotation exists | Yes | Yes |
| Mandatory resource coverage | No | Yes |
| Complete fixture quotation | No | Yes |
| Semantic correctness | No | No |
| Real-world factual correctness | No | No |
| Security assessment | No | No |

This deliberately separates **producing an apparently valid finding** from **satisfying the assignment's acceptance contract**.

### Reviewer authority

The Reviewer may recommend acceptance or revision, but cannot independently grant permissions or bypass the final acceptance gate.

---

## 10. Independent Acceptance Gate

A reviewer is not inherently trustworthy simply because it has been assigned a reviewing role.

AMBIOS therefore maintains a separate deterministic acceptance check.

```mermaid
flowchart TD
    FINDINGS[Research Findings]
    REVIEWER[Reviewer Decision]
    VALIDATOR[Deterministic Acceptance Gate]
    ACCEPT{Both Accept?}
    COMPLETE[Verified Fixture]
    REJECT[Revision or Failure]

    FINDINGS --> REVIEWER
    FINDINGS --> VALIDATOR
    REVIEWER --> ACCEPT
    VALIDATOR --> ACCEPT
    ACCEPT -->|Yes| COMPLETE
    ACCEPT -->|No| REJECT
```

The experiment includes a deliberately permissive reviewer that always returns approval.

Unsupported or incomplete findings are still rejected by the deterministic gate.

This is a useful foundation for preventing colluding agents or overly permissive reviewers from declaring invalid work complete.

---

## 11. Bounded Revision Mechanism

The workforce can repeat a research attempt when the review stage rejects its findings.

| Parameter | Experimental setting |
|---|---:|
| Default revisions | 1 |
| Maximum revisions | 2 |
| Maximum research attempts | 3 |
| Provider calls per attempt | 3 |
| Maximum provider calls per assignment | 9 |
| Delegation depth | One specialist level |
| Concurrent specialists | 1 |

### Revision lifecycle

```mermaid
stateDiagram-v2
    [*] --> Delegated
    Delegated --> Researching
    Researching --> Reviewing
    Reviewing --> Accepted
    Reviewing --> RevisionRequired
    RevisionRequired --> Researching: Budget remaining
    RevisionRequired --> Rejected: Budget exhausted
    Accepted --> [*]
    Rejected --> [*]
```

The current revision mechanism repeats the research attempt with a new provider instance. Detailed reviewer feedback is not yet incorporated into the next model context.

---

## 12. Inter-Agent Communication

AMBIOS should favor structured artifact exchange over unrestricted agent-to-agent conversations.

| Communication approach | Intended usage |
|---|---|
| Structured findings | Research evidence |
| Artifact references | Large deliverables |
| Acceptance results | Review decisions |
| Context envelopes | Scoped information |
| Domain events | Lifecycle changes |
| Human notifications | Important progress and interventions |
| Unrestricted shared conversations | Not the default |

The current experiment serializes findings before transferring them between roles. This prevents ordinary shared mutable-object changes between the researcher and reviewer.

It is not equivalent to process-level or security-level context isolation.

---

## 13. Actual Automated Test Results

All ten new workforce tests were executed successfully.

| Test | Verification | Result |
|---|---|---|
| `test_success` | Successful coordinated execution | PASS |
| `test_expansion` | Reject expanded delegation scope | PASS |
| `test_missing_scope` | Reject missing mandatory scope | PASS |
| `test_partial` | Reject incomplete fixture evidence | PASS |
| `test_override` | Reviewer cannot bypass acceptance gate | PASS |
| `test_revision_bound` | Enforce revision limits | PASS |
| `test_invalid_budget` | Reject invalid revision configuration | PASS |
| `test_revision_success` | Accept corrected findings on subsequent attempt | PASS |
| `test_missing_coverage` | Reject missing mandatory resource coverage | PASS |
| `test_comparison` | Compare single-agent and reviewed acceptance | PASS |

Actual execution output:

```text
Ran 10 tests in 0.013s

OK
```

The duration reflects deterministic Python fixtures, not real multi-agent inference performance.

---

## 14. FE-008 — Single-Agent vs. Multi-Agent Evaluation

An initial comparison was executed using the same synthetic evidence environment.

| Evaluation | Single-agent harness | Coordinated workforce |
|---|---|---|
| Valid complete fixture | Accepted | Accepted |
| Partial but genuine quotation | Accepted | Rejected |
| Required evidence coverage | Not enforced | Enforced |
| Independent acceptance stage | No | Yes |
| Bounded revision | No | Yes |
| Real reasoning quality | Unmeasured | Unmeasured |
| Real model expenditure | $0 | $0 |

### Preliminary conclusion

The experiment demonstrates that adding an explicit acceptance contract can reject incomplete results that the previous single-agent harness accepts.

It does **not** establish that multiple intelligent agents outperform a single intelligent agent. The observed improvement comes from stronger deterministic acceptance requirements.

A fair future benchmark must compare:

| Configuration | Description |
|---|---|
| A | Single agent |
| B | Single agent with identical deterministic verification |
| C | Researcher and reviewer |
| D | Chief of Staff, researcher and reviewer |
| E | Multiple specialists with bounded parallel execution |

All configurations should receive equivalent objectives, permissions and evaluation criteria.

---

## 15. Future Workforce Registry

The initial three roles should eventually evolve into a declarative workforce registry.

| Department | Potential specialists |
|---|---|
| Engineering | Frontend, Backend, DevOps, Cloud, QA |
| Research | Technical Researcher, Market Researcher |
| Security | Security Reviewer, Dependency Auditor |
| Operations | Infrastructure Operator, Automation Engineer |
| Product | Product Strategist, Requirements Analyst |
| Creative | Content Strategist, Design Specialist |
| Administration | Scheduler, Documentation Specialist |
| Quality Assurance | Reviewer, Evidence Validator |

These should be treated as logical roles rather than permanently running processes.

AMBIOS should instantiate specialists on demand instead of keeping dozens of models or agents resident in memory.

---

## 16. Workstation-Aware Workforce Strategy

Given your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM and 16 GB system memory, the workforce should separate logical agent concurrency from actual model inference concurrency.

| Resource | Proposed initial allocation |
|---|---:|
| Active logical assignments | 3 |
| Local inference generations | 1 |
| Resident local LLMs | 1 |
| Managed execution workers | Up to 3 |
| Delegation depth | 2 |
| Review revisions | 2 |
| Reserved system RAM headroom | 4 GiB target |

These remain proposed resource targets, not measured workstation capacity.

A Chief of Staff, Researcher and Reviewer could all use the same underlying model sequentially while maintaining separate contexts and responsibilities.

This is substantially more practical than loading three independent large language models into memory.

---

## 17. Cumulative Experimental Evidence

| Release | Experiment | Recorded passing tests |
|---|---|---:|
| R014 | Initial Durable Kernel | 5 |
| R015 | Durable Kernel v2 | 10 |
| R016 | Governance Kernel | 13 |
| R017 | Local IPC | 7 |
| R018 | Execution Supervisor | 8 |
| R019 | Unified Controller | 6 |
| R020 | Native Intelligence Harness | 10 |
| R021 | Workforce Coordination | 10 |
| **Total historical test cases** | | **69** |

Only the ten new workforce tests were executed during this phase. The cumulative count includes historical prototype tests and is not a fresh combined regression result.

---

## 18. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Tauri tray and daemon | 🔵 Next |
| FE-003 | Native agent harness | 🟡 Mock baseline tested |
| FE-004 | Durable Task Kernel | 🟢 Prototype tested |
| FE-005 | Governance and isolation | 🟡 Partial integration |
| FE-006 | Voice pipeline | ⚪ Pending |
| FE-007 | Independent lifecycles | 🟡 Partial evidence |
| FE-008 | Workforce effectiveness | 🟡 Deterministic baseline tested |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial evidence |
| FE-015 | Emergency stop | 🟡 Trusted-worker prototype |
| FE-016 | Context isolation | 🟡 Application-level prototype |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 19. Limitations, Blockers & Provisional Decisions

| Limitation | Required resolution |
|---|---|
| Deterministic Chief of Staff | Model-driven objective decomposition |
| Mock researcher | Real intelligence provider |
| Deterministic reviewer | Semantic and functional review |
| Sequential coordination | Bounded parallel execution |
| In-memory workforce state | Durable Task Kernel integration |
| No persistent role artifacts | Artifact storage integration |
| No detailed revision feedback | Structured review-feedback contract |
| No real framework benchmark | Pydantic AI and alternative qualification |
| No independent OS containment | Complete FE-005 |
| No workstation measurements | Execute FE-001 |
| No desktop or voice interface | FE-002 and FE-006 |

I selected three initial roles, sequential coordination, immutable assignment contracts, serialized artifact exchange, exact fixture verification and a maximum of two revisions without individual confirmation.

These are provisional engineering decisions.

The new implementation and its tests exist in the working project directory. However, I have not yet packaged R021 into a verified downloadable ZIP archive. No existing GitHub repository was modified, and no real language model was called.

---

# 20. Next Phase — AMB-R022
## Desktop Presence, System Tray & Ambient Control Interface

The next phase should begin making AMBIOS accessible as an actual workstation application rather than exclusively through Python experiments and terminal commands.

### Target desktop architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph DESKTOP[AMBIOS Desktop]
        TRAY[System Tray]
        HOTKEY[Global Hotkey]
        HUD[Floating Ambient HUD]
        DASHBOARD[Workforce Dashboard]
        APPROVAL[Approval Card]
        STOP[Emergency Stop]
    end

    HUMAN --> TRAY
    HUMAN --> HOTKEY

    TRAY --> HUD
    HOTKEY --> HUD
    HUD --> DASHBOARD
    HUD --> APPROVAL
    HUD --> STOP

    HUD --> IPC[Local IPC]
    DASHBOARD --> IPC
    APPROVAL --> IPC
    STOP --> IPC

    IPC --> DAEMON[AMBIOS Daemon]
    DAEMON --> WORKFORCE[AI Workforce]
```

### Technology candidates

| Candidate | Technology | Proposed role |
|---|---|---|
| AMB-C046 | Tauri | Primary desktop shell |
| AMB-C047 | Electron | Alternative desktop shell |
| AMB-C048 | Wails | Alternative lightweight shell |
| AMB-C153 | tray-icon | Native tray integration |
| AMB-C154 | global-hotkey | Global activation |
| AMB-C072 | XDG Desktop Portal | Linux desktop permissions |
| AMB-C174 | zbus | Linux D-Bus integration |

### Planned deliverables

| Component | Deliverable |
|---|---|
| Desktop application | Tauri application foundation |
| System tray | Persistent AMBIOS presence |
| Floating HUD | Lightweight interaction surface |
| Global activation | Configurable keyboard shortcut |
| Text delegation | Submit assignments without
