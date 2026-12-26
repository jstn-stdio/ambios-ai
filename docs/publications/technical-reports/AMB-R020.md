---
source_id: "AMB-R020"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-054-bbb2153e-1bbe-456c-aa20-6a60a2ebb354.md"
release_id: "R020"
---

# AMBIOS AI — AMB-R020
## Native Agent Harness, Intelligence Gateway & Structured Reasoning

| Metadata | Status |
|---|---|
| Research ID | `AMB-R020` |
| Previous phase | Unified Execution Gateway |
| Current phase | Native Intelligence Layer |
| Project version | Foundation v0.7 |
| Experiment | FE-003 |
| New automated tests | **10/10 passed** |
| Evidence level | E3 — Executed mock-provider prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Real model integration | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="7"}**

This release preserves the previous engineering foundation while introducing the first experimental intelligence layer.

| Deliverable | File |
|---|---|
| Native Agent Harness | :chatgpt-content-reference{index="8"} |
| Automated Test Suite | :chatgpt-content-reference{index="9"} |
| Actual Test Results | :chatgpt-content-reference{index="10"} |
| Structured Output Demonstration | :chatgpt-content-reference{index="11"} |
| Experiment Documentation | :chatgpt-content-reference{index="12"} |
| Updated Project Roadmap | :chatgpt-content-reference{index="13"} |

The ZIP archive has been checked for integrity.

---

## 02. Architectural Significance

Until R019, AMBIOS could accept assignments, maintain their state, schedule trusted workers and supervise their execution.

R020 begins introducing the layer responsible for deciding **how an assignment should be performed**.

The intelligence layer must remain subordinate to the deterministic control plane.

| Subsystem | Responsibility |
|---|---|
| Durable Task Kernel | Owns assignments and their lifecycle |
| Intelligence Gateway | Provides access to replaceable intelligence providers |
| Native Agent Harness | Coordinates model responses and permitted tools |
| Context Broker | Determines what information an agent receives |
| Governance Kernel | Determines what an agent may do |
| Execution Supervisor | Manages physical execution |
| Verification Engine | Determines whether acceptance requirements are satisfied |

The architectural principle remains:

> Models provide intelligence. AMBIOS owns authority, execution state and accountability.

---

## 03. Target Intelligence Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    DTK[Durable Task Kernel]
    COS[Chief of Staff]

    HUMAN --> DTK
    DTK --> COS

    subgraph INTELLIGENCE[Intelligence Layer]
        HARNESS[Native Agent Harness]
        CONTEXT[Context Broker]
        PROFILE[Agent Profile]
        GATEWAY[Intelligence Gateway]
        MOCK[Mock Provider]
        LOCAL[Local Model Provider]
        CLOUD[Cloud Model Provider]
    end

    COS --> HARNESS
    PROFILE --> HARNESS
    CONTEXT --> HARNESS
    HARNESS --> GATEWAY

    GATEWAY --> MOCK
    GATEWAY -.-> LOCAL
    GATEWAY -.-> CLOUD

    HARNESS --> TOOLS[Scoped Tool Registry]
    TOOLS --> GOV[Governance Boundary]
    GOV --> EXEC[Execution Providers]
    EXEC --> VERIFY[Verification Engine]
    VERIFY --> DTK
```

The current implementation exercises the harness, mock provider, profile, context envelope, synthetic tool registry and evidence validator independently.

The complete diagram represents the target integration architecture, not an already operational system.

---

## 04. Intelligence Layer Implementation

| Capability | Status |
|---|---|
| Provider-independent interface | Implemented |
| Deterministic mock provider | Implemented |
| Agent profile representation | Implemented |
| Assignment context envelope | Implemented |
| Immutable resource scopes | Implemented |
| Effective permission intersection | Implemented |
| Synthetic tool registry | Implemented |
| Structured model-response parsing | Implemented |
| Duplicate JSON key rejection | Implemented |
| Unknown tool rejection | Tested |
| Unauthorized resource rejection | Tested |
| Model-call budget | Implemented |
| Response-size restriction | Implemented |
| Evidence-reference validation | Implemented |
| Unsupported finding rejection | Tested |
| Pydantic AI integration | Pending |
| Real LLM inference | Pending |
| Streaming responses | Pending |
| Provider cancellation | Pending |
| Daemon integration | Pending |

---

## 05. AMBIOS Intelligence Gateway — AIG

The Intelligence Gateway should eventually allow AMBIOS to use different intelligence providers without changing its task-management architecture.

```mermaid
flowchart LR
    HARNESS[Agent Harness]
    AIG[Intelligence Gateway]

    HARNESS --> AIG

    AIG --> MOCK[Mock Provider]
    AIG -.-> LLAMA[llama.cpp]
    AIG -.-> OLLAMA[Ollama]
    AIG -.-> OPENAI[OpenAI]
    AIG -.-> ANTHROPIC[Anthropic]
    AIG -.-> GEMINI[Gemini]
    AIG -.-> CUSTOM[Custom Provider]
```

### Initial provider interface

```python
class Provider(Protocol):
    def generate(
        self,
        context: dict,
        history: tuple[str, ...]
    ) -> str:
        ...
```

The harness depends on this interface rather than a specific model SDK.

### Intended provider maturity

| Level | Capability | Status |
|---|---|---|
| I0 | Deterministic provider | Implemented |
| I1 | Local micro-model | Pending |
| I2 | Conversational intelligence | Pending |
| I3 | Operational reasoning | Pending |
| I4 | Specialist reasoning | Pending |
| I5 | Advanced planning | Pending |
| I6 | Verification intelligence | Pending |
| I7 | Multimodal perception | Pending |
| I8 | Embedding intelligence | Pending |

These intelligence levels describe workload categories, not a ranking of model intelligence.

---

## 06. Native Agent Harness

The native harness establishes a bounded model–tool–observation loop.

```mermaid
flowchart TD
    START[Assignment Context]
    PROVIDER[Request Model Response]
    PARSE[Parse Structured Response]
    TYPE{Response Type}
    POLICY[Validate Tool and Resource]
    TOOL[Execute Synthetic Tool]
    OBSERVE[Record Observation]
    VERIFY[Validate Findings]
    BUDGET{Budget Remaining?}
    COMPLETE[Return Evidence]
    REJECT[Reject Execution]

    START --> PROVIDER
    PROVIDER --> PARSE
    PARSE --> TYPE

    TYPE -->|Tool Request| POLICY
    TYPE -->|Final Findings| VERIFY
    TYPE -->|Invalid| REJECT

    POLICY -->|Allowed| TOOL
    POLICY -->|Denied| REJECT

    TOOL --> OBSERVE
    OBSERVE --> BUDGET
    BUDGET -->|Yes| PROVIDER
    BUDGET -->|No| REJECT

    VERIFY -->|Supported| COMPLETE
    VERIFY -->|Unsupported| REJECT
```

### Responsibilities

| Responsibility | Implementation |
|---|---|
| Receive assignment context | Typed context object |
| Receive agent role | Immutable profile |
| Request intelligence | Provider interface |
| Parse proposed operations | JSON parser |
| Validate operations | Strict response shape |
| Restrict available resources | Scope intersection |
| Execute permitted tools | Fixed synthetic resource reader |
| Track observations | In-process history |
| Validate final findings | Exact evidence matching |
| Bound execution | Maximum model-call count |

The current harness records observable tool operations and findings. It does not require access to a model's private reasoning.

---

## 07. Agent Profile Foundation

The agent profile establishes an initial representation of specialist identity and scope.

```python
@dataclass(frozen=True)
class Profile:
    role: str
    resources: frozenset[str]
```

### Proposed initial workforce

| Agent | Responsibility | Implementation status |
|---|---|---|
| Chief of Staff | Assignment decomposition and coordination | Pending |
| Researcher | Evidence collection and investigation | Mock profile exercised |
| Reviewer | Independent assessment of findings | Pending |
| Engineer | Implementation and technical operations | Deferred |
| Security Specialist | Security-focused investigation | Deferred |

The eventual workforce may draw inspiration from Agency Agents, Ruflo and OpenJarvis, but AMBIOS should maintain its own canonical profile representation.

An agent profile must never independently grant operating-system permissions.

---

## 08. Context Envelope

The context envelope defines the information and resource scope associated with an assignment.

```python
@dataclass(frozen=True)
class Context:
    task: str
    objective: str
    resources: frozenset[str]
```

### Effective resource scope

```text
Effective resources =
    Agent profile scope
    ∩ Assignment context scope
    ∩ Registered fixture resources
```

The implementation exercises the principle that an agent cannot obtain additional resources simply by requesting them.

### Example

| Resource | Profile scope | Assignment scope | Effective access |
|---|---|---|---|
| `repository.source` | Allowed | Allowed | Allowed |
| `repository.metadata` | Allowed | Not granted | Denied |
| `host.credentials` | Not granted | Not granted | Denied |
| `host.personal-files` | Not granted | Not granted | Denied |

This is an application-level fixture restriction, not independent operating-system containment.

The production context broker will additionally need sensitivity classifications, provenance, token budgets, retention controls and authorized data-transfer policies.

---

## 09. Structured Model Responses

The current harness recognizes two response types.

### Type A — Tool request

```json
{
  "tool": "read_fixture",
  "resource": "repository.source"
}
```

The harness validates the tool name, resource identifier and effective scope before returning an observation.

### Type B — Final findings

```json
{
  "findings": [
    {
      "resource": "repository.source",
      "quote": "fixture uses SQLite"
    }
  ]
}
```

The harness verifies that the referenced resource was actually accessed and that the quoted text exists in the recorded observation.

### Rejected responses

| Response condition | Handling |
|---|---|
| Invalid JSON | Reject |
| Duplicate JSON keys | Reject |
| Unknown tool | Reject |
| Unauthorized resource | Reject |
| Unexpected response fields | Reject |
| Oversized response | Reject |
| Unobserved evidence | Reject |
| Fabricated quotation | Reject |
| Exhausted call budget | Reject |

This establishes a narrow baseline for future structured-output and tool-calling integrations.

---

## 10. Intelligence Resource Budgets

An autonomous agent should not be allowed to continue requesting intelligence indefinitely.

| Budget | Current implementation |
|---|---:|
| Default provider calls per run | 3 |
| Maximum configurable calls | 10 |
| Maximum response length | 8,192 characters |
| Maximum findings per response | 10 |
| Available tools | 1 synthetic reader |
| External network operations | Not exposed |
| Arbitrary shell execution | Not exposed |
| API expenditure | $0 |

### Future budget categories

| Budget | Intended enforcement |
|---|---|
| Model input tokens | Intelligence Gateway |
| Model output tokens | Intelligence Gateway |
| Monetary expenditure | Budget Manager |
| Execution duration | Execution Supervisor |
| Memory consumption | Resource Manager |
| GPU allocation | Inference Scheduler |
| Delegation depth | Workforce Orchestrator |
| Revision attempts | Verification Engine |
| External operations | Governance Kernel |

The implemented call budget does not guarantee a maximum execution duration. A provider that blocks indefinitely would require separate timeout and cancellation mechanisms.

---

## 11. Evidence-Based Verification

A central requirement of AMBIOS is preventing an agent from treating its own declaration of success as sufficient evidence.

```mermaid
flowchart LR
    CLAIM[Agent Finding]
    REFERENCE[Resource Reference]
    OBSERVATION[Recorded Observation]
    VALIDATOR[Evidence Validator]

    CLAIM --> VALIDATOR
    REFERENCE --> VALIDATOR
    OBSERVATION --> VALIDATOR

    VALIDATOR -->|Matching Evidence| ACCEPT[Accept Fixture Finding]
    VALIDATOR -->|Unsupported| REJECT[Reject Finding]
```

### Verification examples

| Proposed finding | Recorded evidence | Result |
|---|---|---|
| Fixture uses SQLite | Matching source text | Accepted |
| Fixture uses Redis | No matching source text | Rejected |
| Claim from unread resource | No recorded observation | Rejected |
| Empty quotation | No meaningful evidence | Rejected |

This is a preliminary evidence-validation mechanism.

Exact quotation matching does not establish semantic correctness, completeness or the absence of security vulnerabilities. Independent review and objective-specific verification remain necessary.

---

## 12. Actual Execution Demonstration

The mock provider was executed against a synthetic repository fixture.

### Actual structured output

```json
{
  "task": "demo",
  "kind": "synthetic-evidence",
  "findings": [
    {
      "resource": "repository.source",
      "quote": "fixture uses SQLite"
    }
  ],
  "calls": 2
}
```

| Execution stage | Result |
|---|---|
| Initialize assignment context | PASS |
| Initialize researcher profile | PASS |
| Request mock intelligence | PASS |
| Receive structured tool request | PASS |
| Validate resource scope | PASS |
| Read synthetic resource | PASS |
| Return observation | PASS |
| Receive structured finding | PASS |
| Validate evidence | PASS |

**:chatgpt-content-reference{index="14"}**

No real repository was investigated. The provider returns predetermined responses to establish deterministic behavior.

---

## 13. Native Harness Candidate Comparison

The internal baseline provides a common experimental contract against which external frameworks can be evaluated.

| Candidate | Intended role | Preliminary decision |
|---|---|---|
| AMBIOS Native Baseline | Deterministic reference implementation | Retain for testing |
| Pydantic AI | Typed native agent harness | Leading candidate |
| OpenAI Agents SDK | Comparative native harness | Benchmark |
| OpenJarvis | Personal intelligence runtime | Reference / Adapt |
| LangGraph | Complex workflow execution | Optional adapter |
| LiteLLM | Model-provider abstraction | Evaluate |
| Ruflo | External multi-agent orchestration | Future adapter |
| Agency Agents | Specialist profile library | Adapt / Extract |

### Primary candidate repositories

| Candidate | Repository |
|---|---|
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai?utm_source=chatgpt.com) |
| OpenAI Agents SDK | [openai/openai-agents-python](https://github.com/openai/openai-agents-python?utm_source=chatgpt.com) |
| OpenJarvis | [open-jarvis/OpenJarvis](https://github.com/open-jarvis/OpenJarvis?utm_source=chatgpt.com) |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph?utm_source=chatgpt.com) |
| LiteLLM | [BerriAI/litellm](https://github.com/BerriAI/litellm?utm_source=chatgpt.com) |
| Ruflo | [ruvnet/ruflo](https://github.com/ruvnet/ruflo?utm_source=chatgpt.com) |
| Agency Agents | [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents?utm_source=chatgpt.com) |

These decisions remain provisional. No new comparative framework benchmark was executed during R020.

---

## 14. Actual Automated Test Results

All ten new tests were executed successfully.

| Test | Verification | Result |
|---|---|---|
| `test_success` | Complete mock-provider execution | PASS |
| `test_unknown_tool` | Reject unsupported tools | PASS |
| `test_private` | Reject unauthorized resources | PASS |
| `test_intersection` | Enforce effective resource scope | PASS |
| `test_duplicate` | Reject duplicate JSON keys | PASS |
| `test_budget` | Enforce provider-call limit | PASS |
| `test_unread_evidence` | Reject unobserved evidence | PASS |
| `test_fabrication` | Reject fabricated quotation | PASS |
| `test_invalid` | Reject malformed responses | PASS |
| `test_oversize` | Reject oversized responses | PASS |

Actual execution output:

```text
test_budget ... ok
test_duplicate ... ok
test_fabrication ... ok
test_intersection ... ok
test_invalid ... ok
test_oversize ... ok
test_private ... ok
test_success ... ok
test_unknown_tool ... ok
test_unread_evidence ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 10 |
| Tests passed | 10 |
| Tests failed | 0 |
| Execution duration | 0.001 seconds |
| External dependencies | 0 |
| API expenditure | $0 |

:chatgpt-content-reference{index="15"}

The execution duration reflects deterministic mock tests, not real LLM inference performance.

---

## 15. Cumulative Experimental Evidence

| Release | Experiment | Recorded passing tests |
|---|---|---:|
| R014 | Initial Durable Kernel | 5 |
| R015 | Durable Kernel v2 | 10 |
| R016 | Governance Kernel | 13 |
| R017 | Local IPC integration | 7 |
| R018 | Execution Supervisor | 8 |
| R019 | Unified Controller | 6 |
| R020 | Native Intelligence Baseline | 10 |
| **Total historical test cases** | | **59** |

Only the ten new harness tests were executed during R020. The cumulative figure includes previous prototype versions and is not a fresh combined regression result.

---

## 16. Updated Repository Structure

```text
ambios-r020/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── docs/
│   ├── architecture/
│   ├── product/
│   ├── research/
│   └── validation/
│
└── experiments/
    ├── EXPERIMENT-INDEX.md
    │
    ├── FE-001/
    │   └── Hardware diagnostics
    │
    ├── FE-003/
    │   ├── README.md
    │   ├── harness.py
    │   ├── test_harness.py
    │   ├── results.txt
    │   └── demo.json
    │
    ├── FE-004/
    │   └── Durable Task Kernel
    │
    └── FE-005/
        ├── Governance Kernel
        ├── v2/
        │   └── Local IPC
        ├── v3/
        │   └── Execution Supervisor
        └── v4/
            └── Unified Controller
```

Historical implementations remain preserved for traceability.

---

## 17. Running the Intelligence Experiment

Extract the updated foundation package.

```bash
cd ambios-r020/experiments/FE-003
```

### Run automated tests

```bash
python3 -m unittest -v
```

### Execute the mock intelligence pipeline

```bash
python3 harness.py
```

### Programmatic usage

```python
from harness import (
    Profile,
    Context,
    MockProvider,
    run
)

scope = frozenset({
    "repository.source"
})

profile = Profile(
    role="researcher",
    resources=scope
)

context = Context(
    task="research-001",
    objective="Inspect synthetic repository",
    resources=scope
)

result = run(
    MockProvider(),
    profile,
    context,
    max_calls=3
)

print(result)
```

No API keys, external Python packages or model downloads are required.

---

## 18. Future Local Intelligence Configuration

Considering your AMD workstation, the initial intelligence architecture should continue supporting hybrid inference rather than requiring every model to run locally.

| Workload | Proposed execution location |
|---|---|
| Wake-word detection | Local CPU |
| Voice activity detection | Local CPU |
| Speech recognition | Local CPU or GPU |
| Simple classification | Local small model |
| Conversational intelligence | Local or authorized cloud |
| Complex reasoning | Configurable cloud or local |
| Specialist research | Configurable provider |
| Embeddings | Local CPU initially |
| Speech synthesis | Local CPU or GPU |
| Governance | Deterministic local execution |
| Task persistence | Local SQLite |

### Proposed resource strategy

```mermaid
flowchart TD
    REQUEST[Intelligence Request]
    PRIVACY{Cloud Transfer Authorized?}
    LOCAL{Local Resources Available?}
    LOCALMODEL[Local Inference]
    CLOUDMODEL[Cloud Inference]
    DEFER[Defer or Request Intervention]

    REQUEST --> PRIVACY

    PRIVACY -->|No| LOCAL
    PRIVACY -->|Yes| LOCAL

    LOCAL -->|Available| LOCALMODEL
    LOCAL -->|Unavailable and cloud authorized| CLOUDMODEL
    LOCAL -->|Unavailable and cloud prohibited| DEFER
```

The actual AMD inference backend remains unqualified. Vulkan, CPU and ROCm performance must be measured bef
