---
source_id: "AMB-R037"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-037-bbb215c5-8d82-4ad6-8e58-2d660ec765ac.md"
release_id: "R037"
---

# AMBIOS AI — AMB-R037
## Intelligent Workforce, Specialist Registry & Dynamic Delegation

| Metadata | Status |
|---|---|
| Research ID | `AMB-R037` |
| Project stage | Personal Workforce MVP |
| Previous phase | Ambient Desktop Presence |
| Current phase | Workforce Intelligence |
| Latest implemented foundation | R034 — v0.21 |
| Current phase status | Architecture specification |
| Implementation priority | P0 |

The previous phases established how AMBIOS receives instructions, governs permissions and executes background assignments.

R037 defines how AMBIOS should **organize, coordinate and operate its own workforce**.

The goal is not simply to run multiple AI agents simultaneously. It is to create a coordinated workforce that understands responsibilities, delegates appropriately, exchanges evidence, respects authority boundaries and produces meaningful deliverables.

---

## 01. Workforce Mental Model

AMBIOS should operate as a miniature organization inside your workstation.

| Organization equivalent | AMBIOS equivalent |
|---|---|
| Business owner | Human Director |
| Chief of Staff | Primary coordination agent |
| Department manager | Optional domain coordinator |
| Employee | Specialist agent |
| Employee handbook | Agent profile |
| Standard operating procedure | Skill |
| Work authorization | Capability contract |
| Department resources | Scoped context |
| Work assignment | Durable task |
| Shared workspace | Artifact Blackboard |
| Quality assurance | Reviewer |
| Compliance department | Governance Kernel |
| Operating budget | Execution budget |
| Performance evaluation | Workforce Evaluator |

The Human Director remains the highest operational authority.

The Chief of Staff coordinates the workforce but cannot independently expand its permissions.

---

## 02. Workforce Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CIG[Conversational Gateway]
    COS[Chief of Staff]

    HUMAN --> CIG
    CIG --> COS

    COS --> PLAN[Assignment Planner]
    PLAN --> ROUTER[Delegation Router]

    REGISTRY[Specialist Registry] --> ROUTER
    SKILLS[Skill Registry] --> ROUTER
    POLICY[Capability Gateway] --> ROUTER
    BUDGET[Execution Budget] --> ROUTER

    ROUTER --> R[Researcher]
    ROUTER --> E[Engineer]
    ROUTER --> A[Analyst]
    ROUTER --> P[Planner]

    R --> BOARD[Artifact Blackboard]
    E --> BOARD
    A --> BOARD
    P --> BOARD

    BOARD --> REVIEW[Reviewer]
    REVIEW --> ACCEPT[Acceptance Engine]

    ACCEPT -->|Accepted| DELIVER[Final Deliverable]
    ACCEPT -->|Revision required| COS

    DELIVER --> NOTIFY[Attention Gateway]
    NOTIFY --> HUMAN
```

### Architectural responsibilities

| Component | Responsibility |
|---|---|
| Chief of Staff | Coordinate objectives and assignments |
| Assignment Planner | Decompose complex objectives |
| Delegation Router | Select eligible specialists |
| Specialist Registry | Discover available workforce profiles |
| Skill Registry | Provide reusable procedures |
| Context Broker | Distribute authorized information |
| Artifact Blackboard | Exchange intermediate deliverables |
| Reviewer | Challenge candidate results |
| Acceptance Engine | Enforce completion requirements |
| Execution Budget | Bound resource consumption |
| Workforce Evaluator | Measure actual performance |

---

## 03. Research Candidate Integration

AMBIOS should reuse valuable architectural patterns from the previously investigated projects rather than reproduce their entire systems.

| Candidate | Architectural contribution | Proposed decision |
|---|---|---|
| [Ruflo](https://github.com/ruvnet/ruflo?utm_source=chatgpt.com) | Multi-agent coordination and delegation | Adapt |
| [Agency Agents](https://github.com/msitarzewski/agency-agents?utm_source=chatgpt.com) | Specialist profiles and domain expertise | Extract |
| [OpenJarvis](https://github.com/open-jarvis/OpenJarvis?utm_source=chatgpt.com) | Local-first intelligence architecture | Adapt |
| [Freefall](https://github.com/walidboulanouar/freefall?utm_source=chatgpt.com) | Ambient human-agent interaction | Reference |
| [NVIDIA NOCA](https://github.com/NVIDIA/NOCA?utm_source=chatgpt.com) | Independent computer interaction environments | Evaluate |
| [OpenUltron](https://github.com/codeWithNitish01/OpenUltron?utm_source=chatgpt.com) | Personal assistant interaction patterns | Reference |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai?utm_source=chatgpt.com) | Typed agent interfaces and structured outputs | Evaluate |
| [OpenCode](https://github.com/anomalyco/opencode?utm_source=chatgpt.com) | External software engineering workforce | Integrate conditionally |

These are architectural adoption decisions based on earlier research, not new source audits or production qualification.

---

# 04. AMBIOS Workforce Taxonomy

AMBIOS should distinguish five concepts that many agent frameworks combine.

| Concept | Definition | Example |
|---|---|---|
| Agent | A logical operational identity | Researcher |
| Skill | Knowledge of how to perform a procedure | Repository architecture analysis |
| Capability | An authorized operation | Read selected repository files |
| Runtime | Environment responsible for execution | Native AMBIOS or OpenCode |
| Intelligence | Model responsible for reasoning | Local or authorized cloud LLM |

```mermaid
flowchart LR
    AGENT[Agent Profile]
    SKILL[Skill]
    CAP[Capability]
    RUNTIME[Runtime]
    MODEL[Intelligence Provider]

    AGENT --> SKILL
    AGENT --> CAP
    AGENT --> RUNTIME
    AGENT --> MODEL
```

A specialist does not inherently own its tools, permissions or model.

Those resources are assigned according to the current task and governance policy.

For example, a software engineer profile may know how to deploy an application without being authorized to access production infrastructure.

---

## 05. Workforce Organizational Structure

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]

    HUMAN --> COS

    COS --> ENG[Engineering]
    COS --> RES[Research]
    COS --> OPS[Operations]
    COS --> BUS[Business]
    COS --> PERSONAL[Personal Assistance]

    ENG --> BACKEND[Backend Engineer]
    ENG --> FRONTEND[Frontend Engineer]
    ENG --> CLOUD[Cloud Engineer]
    ENG --> SECURITY[Security Reviewer]

    RES --> RESEARCHER[Researcher]
    RES --> ANALYST[Analyst]

    OPS --> AUTOMATION[Automation Engineer]
    OPS --> DEVOPS[DevOps Specialist]

    BUS --> PRODUCT[Product Strategist]
    BUS --> MARKET[Market Researcher]

    PERSONAL --> PLANNER[Personal Planner]
    PERSONAL --> ASSISTANT[General Assistant]
```

This is a target organizational structure. Departments do not necessarily require separate running manager agents.

For straightforward assignments, the Chief of Staff should delegate directly to a specialist.

---

## 06. Initial Specialist Registry

The MVP should begin with a small qualified workforce rather than hundreds of untested agent profiles.

| Specialist | Identifier | Priority |
|---|---|---|
| Chief of Staff | `core.chief-of-staff` | P0 |
| Researcher | `research.general` | P0 |
| Reviewer | `quality.reviewer` | P0 |
| Planner | `planning.general` | P1 |
| Software Engineer | `engineering.software` | P1 |
| Cloud Engineer | `engineering.cloud` | P1 |
| Security Analyst | `security.analyst` | P1 |
| Automation Engineer | `engineering.automation` | P2 |
| Market Researcher | `business.research` | P2 |
| Personal Assistant | `personal.assistant` | P2 |

### Specialist lifecycle

```mermaid
stateDiagram-v2
    [*] --> Imported
    Imported --> Quarantined
    Quarantined --> Validated
    Validated --> Evaluated
    Evaluated --> Available

    Available --> Assigned
    Assigned --> Working
    Working --> Reviewing
    Reviewing --> Available

    Working --> Failed
    Failed --> Available

    Available --> Disabled
    Disabled --> Available
```

Third-party profiles should be treated as untrusted configuration until validated and evaluated.

---

# 07. Agent Profile Specification

An AMBIOS agent profile should be declarative, versioned and independent of a specific model provider.

### Example: Researcher

```yaml
apiVersion: ambios.ai/v1alpha1
kind: AgentProfile

metadata:
  id: research.general
  name: Researcher
  version: 0.1.0
  department: research

spec:
  description: >
    Investigates authorized information and produces
    evidence-backed findings.

  responsibilities:
    - investigate
    - collect-evidence
    - analyze-information
    - produce-findings

  skills:
    - research.repository-analysis
    - research.source-evaluation
    - research.technical-documentation

  requestedCapabilities:
    - repository.inspect
    - artifact.create

  intelligence:
    class: specialist
    preferredMode: local
    minimumContextTokens: 4096

  execution:
    maxModelCalls: 4
    maxDelegationDepth: 0
    maxRevisions: 1

  acceptance:
    requireEvidence: true
    requireReview: true

  restrictions:
    - no-permission-expansion
    - no-credential-access
    - no-unapproved-external-transfer
```

This is a proposed schema example, not a validated runtime configuration.

### Profile field ownership

| Field | Controlled by |
|---|---|
| Responsibilities | Profile author |
| Skills | Skill Registry |
| Requested capabilities | Profile author |
| Effective permissions | Capability Gateway |
| Model selection | Intelligence Gateway |
| Execution budget | Assignment policy |
| Review requirements | Acceptance Engine |
| Activation | Human-controlled administration |

**Requested capabilities are not granted capabilities.**

---

## 08. Skill Registry

Skills should describe repeatable procedures rather than unrestricted executable instructions.

### Example skill structure

```text
skills/
└── research/
    └── repository-analysis/
        ├── SKILL.md
        ├── skill.yaml
        ├── input.schema.json
        ├── output.schema.json
        ├── procedures/
        │   └── investigation.md
        ├── evaluations/
        │   └── cases.json
        └── tests/
```

### Example skill manifest

```yaml
apiVersion: ambios.ai/v1alpha1
kind: Skill

metadata:
  id: research.repository-analysis
  version: 0.1.0

spec:
  description: Analyze authorized repository evidence.

  inputs:
    - objective
    - authorized-source-evidence

  outputs:
    - architecture-findings
    - evidence-references
    - limitations

  requiredCapabilities:
    - repository.inspect

  verification:
    - validate-source-references
    - reject-unsupported-claims
    - report-missing-evidence
```

### Skill categories

| Category | Example |
|---|---|
| Research | Repository analysis |
| Engineering | Code review |
| Infrastructure | Deployment planning |
| Security | Threat modeling |
| Automation | Workflow design |
| Business | Market validation |
| Communication | Technical documentation |
| Personal | Schedule planning |

Skills provide procedural knowledge. They cannot override governance policies.

---

# 09. Chief of Staff Architecture

The Chief of Staff is the primary coordination identity of AMBIOS.

It should understand your objectives, determine whether delegation is necessary and coordinate the resulting work.

```mermaid
flowchart TD
    INPUT[Human Objective]
    CLASSIFY{Objective Classification}

    INPUT --> CLASSIFY

    CLASSIFY --> CHAT[Ordinary Conversation]
    CLASSIFY --> SIMPLE[Single Specialist Assignment]
    CLASSIFY --> COMPLEX[Multi-Specialist Assignment]
    CLASSIFY --> CLARIFY[Clarification Required]

    SIMPLE --> ROUTE[Select Eligible Specialist]

    COMPLEX --> PLAN[Decompose Objective]
    PLAN --> GRAPH[Assignment Dependency Graph]
    GRAPH --> ROUTE

    ROUTE --> AUTH[Governance Authorization]
    AUTH --> EXECUTE[Execute Assignment]

    EXECUTE --> REVIEW[Review]
    REVIEW --> ACCEPT{Acceptance Criteria Met?}

    ACCEPT -->|Yes| COMPLETE[Deliver Result]
    ACCEPT -->|No| REVISE[Bounded Revision]
    REVISE --> EXECUTE
```

### Coordination policy

| Objective complexity | Strategy |
|---|---|
| Ordinary question | No delegation |
| Simple operational task | One specialist |
| Evidence-sensitive task | Specialist and reviewer |
| Complex technical task | Planner, specialists and reviewer |
| Independent subtasks | Parallel execution when resources permit |
| Sensitive operation | Human authorization |
| Ambiguous objective | Clarification |
| Unsupported objective | Report limitation |

AMBIOS should avoid spawning unnecessary agents merely to appear sophisticated.

---

## 10. Dynamic Delegation Router

Specialist selection should happen in two stages.

### Stage A — Deterministic eligibility

A specialist is eligible only when its runtime, capabilities, skills and resource requirements satisfy the assignment.

### Stage B — Candidate ranking

Eligible specialists may then be ranked using task relevance and historical evaluation results.

| Ranking criterion | Proposed weight |
|---|---:|
| Skill relevance | 30% |
| Historical task quality | 25% |
| Domain expertise | 15% |
| Resource efficiency | 10% |
| Availability | 10% |
| Reliability | 10% |

Governance is a mandatory eligibility gate, not a weighted score.

```mermaid
flowchart LR
    TASK[Assignment]
    REGISTRY[Specialist Registry]

    TASK --> FILTER[Eligibility Filter]
    REGISTRY --> FILTER

    FILTER --> ELIGIBLE[Eligible Specialists]
    ELIGIBLE --> RANK[Ranking]
    RANK --> SELECT[Selected Specialist]
    SELECT --> AUTH[Scoped Execution Authority]
```

The ranking weights are initial engineering assumptions requiring evaluation.

---

## 11. Assignment Dependency Graph

Complex objectives should be represented as explicit task dependencies rather than an unrestricted conversation between agents.

### Example objective

> Investigate my application's architecture, identify potential security concerns and prepare an improvement plan.

```mermaid
flowchart TD
    A[Parent Assignment]

    A --> B[Architecture Investigation]
    A --> C[Security Investigation]

    B --> D[Architecture Findings]
    C --> E[Security Findings]

    D --> F[Independent Review]
    E --> F

    F --> G[Improvement Plan]
    G --> H[Final Acceptance]
    H --> I[Deliverable]
```

| Subtask | Specialist | Dependency |
|---|---|---|
| Architecture investigation | Researcher | Authorized evidence |
| Security investigation | Security Analyst | Authorized evidence |
| Findings review | Reviewer | Both investigations |
| Improvement planning | Planner | Reviewed findings |
| Final acceptance | Acceptance Engine | Required deliverables |

The parent assignment remains the canonical owner of the overall objective.

---

# 12. Artifact Blackboard

Agents should communicate primarily through structured artifacts instead of continuously exchanging unrestricted conversation histories.

```mermaid
flowchart TB
    R[Researcher]
    E[Engineer]
    A[Analyst]
    P[Planner]

    R --> BOARD[(Artifact Blackboard)]
    E --> BOARD
    A --> BOARD
    P --> BOARD

    BOARD --> REVIEWER[Reviewer]
    BOARD --> COS[Chief of Staff]
    BOARD --> ACCEPT[Acceptance Engine]
```

### Artifact categories

| Artifact | Purpose |
|---|---|
| Evidence | Directly acquired observations |
| Findings | Candidate interpretations |
| Plan | Proposed execution sequence |
| Patch | Proposed source changes |
| Test result | Observed execution result |
| Review | Critique of candidate work |
| Decision | Authorized operational decision |
| Report | Human-facing deliverable |

### Example artifact metadata

```json
{
  "artifact_id": "artifact-example-001",
  "assignment_id": "assignment-example-001",
  "producer": "research.general",
  "kind": "research.findings",
  "version": 1,
  "assurance": "citation-validated",
  "dependencies": [
    "evidence-example-001"
  ],
  "review_status": "pending"
}
```

The existing SQLite artifact store should be extended incrementally to support these relationships.

---

## 13. Context Broker

Each specialist should receive only the information necessary for its assignment.

| Context | Chief of Staff | Researcher | Reviewer |
|---|---:|---:|---:|
| Human objective | Yes | Scoped | Scoped |
| Assignment dependencies | Yes | Relevant only | Relevant only |
| Authorized evidence | Conditional | Yes | Yes |
| Candidate findings | Yes | Own/relevant | Yes |
| Conversation history | Conditional | No by default | No by default |
| Unrelated project data | No | No | No |
| Host credentials | No | No | No |
| Permission administration | No | No | No |

```mermaid
flowchart LR
    MEMORY[Governed Memory]
    TASK[Assignment State]
    EVIDENCE[Authorized Evidence]
    ARTIFACT[Artifact Store]

    MEMORY --> BROKER[Context Broker]
    TASK --> BROKER
    EVIDENCE --> BROKER
    ARTIFACT --> BROKER

    POLICY[Capability Policy] --> BROKER

    BROKER --> R[Research Context]
    BROKER --> V[Reviewer Context]
    BROKER --> C[Coordination Context]
```

This reduces unnecessary context consumption and limits cross-assignment information exposure.

---

## 14. Delegated Authority

Authority must become narrower as it moves through the workforce.

```mermaid
flowchart TD
    HUMAN[Human Authorization]
    PARENT[Parent Assignment Contract]
    COS[Chief of Staff Scope]
    CHILD[Child Assignment Scope]
    AGENT[Specialist Lease]
    TOOL[Authorized Operation]

    HUMAN --> PARENT
    PARENT --> COS
    COS --> CHILD
    CHILD --> AGENT
    AGENT --> TOOL
```

The effective specialist authority should be calculated as the intersection of:

```text
System policy
∩ Human authorization
∩ Parent assignment contract
∩ Child assignment scope
∩ Specialist restrictions
∩ Runtime restrictions
∩ Active execution lease
```

A specialist may request additional authority, but only the appropriate human-controlled authorization mechanism may grant it.

---

# 15. Reviewer & Acceptance Pipeline

A reviewer must be able to challenge a specialist's output without modifying the original evidence.

```mermaid
flowchart TD
    OUTPUT[Candidate Deliverable]

    OUTPUT --> STRUCTURE[Structural Validation]
    STRUCTURE --> EVIDENCE[Evidence Validation]
    EVIDENCE --> REVIEW[Semantic Review]
    REVIEW --> ACCEPTANCE[Acceptance Contract]

    ACCEPTANCE --> RESULT{Requirements Met?}

    RESULT -->|Yes| ACCEPT[Accepted Deliverable]
    RESULT -->|No| REVISE[Revision Required]
    RESULT -->|Insufficient evidence| PARTIAL[Incomplete Result]
```

### Verification levels

| Level | Verification |
|---|---|
| V0 | Structural correctness |
| V1 | Deterministic validation |
| V2 | Functional tests |
| V3 | Environment-specific tests |
| V4 | Evidence validation |
| V5 | Independent review |
| V6 | Human acceptance |

A second model agreeing with the first model does not establish factual correctness.

Where possible, acceptance should depend on independently observable evidence and functional tests.

---

## 16. Execution Budgets

Every assignment should have a finite execution budget.

```yaml
budget:
  maxSpecialists: 3
  maxDelegationDepth: 2
  maxModelCalls: 12
  maxRevisions: 2
  maxParallelWorkers: 2
  maxConcurrentLocalInference: 1
  maxExternalCostUsd: 0
```

### Budget exhaustion behavior

| Exhausted resource | Expected behavior |
|---|---|
| Model calls | Stop additional inference |
| Revisions | Return incomplete or failed result |
| Delegation depth | Reject further delegation |
| Worker capacity | Queue or defer |
| Time allowance | Stop or safely checkpoint |
| Financial budget | Deny additional paid requests |
| Capability lease | Revoke further operations |

These limits are provisional. They must be adjusted through measured workload qualification rather than arbitrary increases.

---

## 17. Workforce Resource Strategy

Considering your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM and 16 GB system memory, the initial workforce should use logical specialists sharing one resident model.

```mermaid
flowchart TB
    COS[Chief of Staff]
    R[Researcher]
