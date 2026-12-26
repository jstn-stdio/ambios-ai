---
source_id: "AMB-R025"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-049-bbb21f7d-1ae1-4f16-ada0-8b68643bd960.md"
release_id: "R025"
---

# AMBIOS AI — AMB-R025
## Intelligence Provider Integration & Local Inference Qualification

| Metadata | Status |
|---|---|
| Research ID | `AMB-R025` |
| Previous phase | Integrated Workforce Runtime |
| Current phase | Intelligence Provider Integration |
| Project version | Foundation v0.12 |
| Primary experiment | FE-012 |
| New automated tests | **7/7 passed** |
| HTTP provider integration | Implemented and tested |
| Workforce integration | Standalone evaluation |
| Evidence level | E3 — Executed transport prototype |
| External API expenditure | $0 |
| Actual LLM inference | Blocked by environment |
| AMD GPU qualification | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="7"}**

This release introduces an HTTP-based intelligence provider adapter capable of connecting the existing AMBIOS workforce to a compatible local inference server.

All previous experimental implementations are preserved, and the ZIP archive has passed its integrity check.

| Deliverable | File |
|---|---|
| Local intelligence provider | :chatgpt-content-reference{index="8"} |
| Provider integration tests | :chatgpt-content-reference{index="9"} |
| Actual test results | :chatgpt-content-reference{index="10"} |
| Environment qualification | :chatgpt-content-reference{index="11"} |
| Experiment documentation | :chatgpt-content-reference{index="12"} |
| Updated roadmap | :chatgpt-content-reference{index="13"} |
| Security boundaries | :chatgpt-content-reference{index="14"} |

---

## 02. Architectural Significance

Previously, AMBIOS depended entirely on predetermined intelligence responses.

R025 introduces a transport boundary through which the workforce can request intelligence from an independently running inference server.

The important architectural distinction is that AMBIOS does not need to own or implement the underlying language model.

| Responsibility | Owner |
|---|---|
| Human objectives | AMBIOS |
| Assignment lifecycle | AMBIOS |
| Specialist coordination | AMBIOS |
| Resource authorization | AMBIOS |
| Model inference | Configured intelligence provider |
| Tool validation | AMBIOS |
| Artifact acceptance | AMBIOS |
| Emergency control | AMBIOS |

This preserves the original architectural principle:

> Intelligence providers are replaceable computational resources. AMBIOS remains the owner of the workforce, its authority and its execution lifecycle.

---

## 03. Intelligence Gateway Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    WORKFORCE[AMBIOS Workforce]
    HARNESS[Native Agent Harness]
    PROVIDER[Provider Interface]

    HUMAN --> WORKFORCE
    WORKFORCE --> HARNESS
    HARNESS --> PROVIDER

    PROVIDER --> MOCK[Deterministic Mock Provider]
    PROVIDER --> LOCAL[Local HTTP Provider]
    PROVIDER -.-> CLOUD[Future Cloud Provider]

    LOCAL --> TRANSFER[Explicit Transfer Authorization]
    TRANSFER --> HTTP[Loopback HTTP Transport]

    HTTP --> FIXTURE[Test Inference Server]
    HTTP -.-> LLAMA[llama.cpp]
    HTTP -.-> OLLAMA[Compatible Ollama Endpoint]

    HARNESS --> TOOLS[Scoped Fixture Tools]
    TOOLS --> EVIDENCE[Evidence Validation]
    EVIDENCE --> REVIEW[Reviewer]
    REVIEW --> ACCEPT[Acceptance Gate]
```

The solid connections represent the standalone experimental path exercised during R025. Dashed connections represent intended integrations that remain unqualified.

---

## 04. Implementation Progress

| Capability | Status |
|---|---|
| Provider-independent interface | Retained |
| Local HTTP intelligence adapter | Implemented |
| OpenAI-compatible request format | Implemented |
| Explicit local data-transfer authorization | Tested |
| Loopback-only endpoint | Implemented |
| HTTP redirect rejection | Tested |
| Request-size restriction | Implemented |
| Response-size restriction | Tested |
| Socket inactivity timeout | Implemented |
| Structured response extraction | Implemented |
| Incomplete generation rejection | Implemented |
| Workforce integration | Tested independently |
| Unauthorized tool rejection | Tested |
| Fabricated evidence rejection | Tested |
| Response latency recording | Implemented |
| Server-reported token usage | Recorded when available |
| Actual llama.cpp inference | Pending |
| Actual Ollama inference | Pending |
| Streaming generation | Pending |
| Provider cancellation | Pending |
| Cloud provider integration | Pending |
| Durable daemon integration | Pending |

---

## 05. Intelligence Provider Contract

The new provider conforms to the existing R020 intelligence interface.

```python
class Provider(Protocol):
    def generate(
        self,
        context: dict,
        history: tuple[str, ...]
    ) -> str:
        ...
```

The workforce does not need to know whether its intelligence originates from a deterministic fixture, local GPU, CPU inference or an authorized external service.

### Implemented provider configuration

```python
provider = LocalProvider(
    port=8080,
    model="configured-model",
    authorized=True,
    timeout=15
)
```

| Configuration | Purpose |
|---|---|
| `port` | Local inference server port |
| `model` | Explicit model identifier |
| `authorized` | Permission to transfer context to the local server |
| `timeout` | Socket inactivity timeout |

The destination address is fixed to `127.0.0.1`.

The adapter does not accept arbitrary remote URLs, automatically follow redirects or silently fall back to cloud inference.

---

## 06. Structured Intelligence Execution

The provider sends the assignment context and previously collected observations to the configured inference endpoint.

```mermaid
sequenceDiagram
    participant W as Workforce
    participant H as Native Harness
    participant P as Local Provider
    participant M as Inference Server
    participant T as Scoped Tool
    participant R as Reviewer

    W->>H: Scoped assignment
    H->>P: Request structured intelligence
    P->>M: HTTP generation request
    M-->>P: Proposed tool request
    P-->>H: Structured response
    H->>H: Validate tool and scope
    H->>T: Read permitted fixture
    T-->>H: Evidence
    H->>P: Context and observation
    P->>M: Request findings
    M-->>P: Structured findings
    P-->>H: Findings
    H->>H: Validate evidence
    H->>R: Review acceptance
    R-->>W: Verified fixture result
```

This sequence was exercised using a real local HTTP server returning deterministic test responses.

**The HTTP transport is real. The model intelligence is still simulated.**

---

## 07. Intelligence Security Boundary

Connecting an actual language model must not automatically grant it access to the operating system.

```mermaid
flowchart TD
    MODEL[Model Output]
    PARSE[Structured Response Parser]
    POLICY{Tool and Resource Permitted?}
    TOOL[Scoped Tool Execution]
    EVIDENCE[Evidence Validator]
    ACCEPT[Acceptance Gate]
    DENY[Reject Operation]

    MODEL --> PARSE
    PARSE --> POLICY
    POLICY -->|Yes| TOOL
    POLICY -->|No| DENY
    TOOL --> EVIDENCE
    EVIDENCE --> ACCEPT
```

### Current exposed capabilities

| Resource or operation | Availability |
|---|---|
| Synthetic repository source | Allowed within scope |
| Synthetic metadata | Not granted in this evaluation |
| Host filesystem | Not exposed |
| Host credentials | Not exposed |
| Shell commands | Disabled |
| Browser control | Disabled |
| Arbitrary HTTP requests | Disabled |
| Cloud inference fallback | Disabled |
| Permission modification | Disabled |
| Emergency reset | Disabled |

These restrictions apply to the implemented tool interface. They are not independent OS-level containment.

The local inference server itself must be trusted because AMBIOS cannot currently verify its identity or prevent it from forwarding received information elsewhere.

---

## 08. Provider Resource Restrictions

| Resource | Experimental configuration |
|---|---:|
| Maximum serialized request | 32 KiB |
| Maximum HTTP response | 64 KiB |
| Maximum extracted model response | 8,192 characters |
| Requested output token limit | 512 |
| Provider calls per evaluation | 3 |
| Review revisions in local evaluation | 0 |
| Default socket timeout | 15 seconds |
| Maximum configurable socket timeout | 60 seconds |
| Automatic retries | 0 |
| Automatic cloud fallback | Disabled |

The requested output token limit depends on the inference server honoring the request.

The socket timeout is also not a guaranteed total execution deadline. A server that continuously sends small amounts of data could extend the overall response duration.

Hard deadlines and cancellation must be implemented before this adapter is connected to long-running daemon assignments.

---

## 09. Provider Failure Handling

| Failure condition | Current behavior |
|---|---|
| Transfer not authorized | Reject provider initialization |
| Invalid configuration | Reject |
| Connection failure | Raise provider error |
| Non-success HTTP status | Reject |
| HTTP redirect | Reject without following |
| Malformed JSON | Reject |
| Excessive response size | Reject |
| Incomplete generation | Reject |
| Unknown model-generated tool | Reject through harness |
| Unauthorized resource | Reject through harness |
| Fabricated evidence | Reject through verification |
| Provider unavailable | No automatic cloud fallback |

The intended production behavior will additionally classify failures into recoverable, permanent, uncertain and intervention-required states.

---

# 10. Local Inference Technology Selection

The following candidates remain relevant to the AMBIOS intelligence architecture.

| Candidate ID | Technology | Proposed role | Decision |
|---|---|---|---|
| AMB-C058 | llama.cpp | Primary local inference runtime | Leading candidate |
| AMB-C059 | Ollama | Simplified local model management | Alternative |
| AMB-C182 | ROCm | AMD compute backend | Conditional |
| AMB-C183 | Vulkan | AMD inference backend | Leading experiment |
| AMB-C060 | ONNX Runtime | Lightweight inference | Evaluate |
| AMB-C197 | llama-bench | Performance benchmarking | Candidate |
| AMB-C022 | Pydantic AI | Native agent framework | Leading candidate |
| AMB-C026 | LiteLLM | Provider gateway alternative | Evaluate |
| AMB-C179 | Mistral.rs | Alternative inference runtime | Evaluate |
| AMB-C180 | Candle | Rust-native inference | Evaluate |

### Primary repositories

| Technology | Repository |
|---|---|
| llama.cpp | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp?utm_source=chatgpt.com) |
| Ollama | [ollama/ollama](https://github.com/ollama/ollama?utm_source=chatgpt.com) |
| ROCm | [ROCm/ROCm](https://github.com/ROCm/ROCm?utm_source=chatgpt.com) |
| ONNX Runtime | [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime?utm_source=chatgpt.com) |
| Mistral.rs | [EricLBuehler/mistral.rs](https://github.com/EricLBuehler/mistral.rs?utm_source=chatgpt.com) |
| Candle | [huggingface/candle](https://github.com/huggingface/candle?utm_source=chatgpt.com) |
| Pydantic AI | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai?utm_source=chatgpt.com) |

No new comparative source audit or inference benchmark was performed against these candidates during R025.

---

## 11. Workstation-Specific Intelligence Strategy

Your existing workstation provides the initial hardware target for AMBIOS.

| Component | Configuration |
|---|---|
| Processor | AMD Ryzen 7 5700X |
| CPU | 8 cores / 16 threads |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System memory | 16 GB DDR4 |
| Storage | 1 TB NVMe + 500 GB HDD |
| Primary OS | Ubuntu 24.04 LTS |
| Secondary OS | Windows |

The architecture should prioritize workstation coexistence rather than maximum inference throughput.

### Shared intelligence architecture

```mermaid
flowchart TB
    COS[Chief of Staff]
    RESEARCHER[Researcher]
    REVIEWER[Reviewer]
    CONVERSATION[Conversational Agent]

    COS --> SCHEDULER[Inference Scheduler]
    RESEARCHER --> SCHEDULER
    REVIEWER --> SCHEDULER
    CONVERSATION --> SCHEDULER

    SCHEDULER --> CONTEXT[Independent Role Contexts]
    CONTEXT --> MODEL[Shared Resident Model]

    MODEL --> CPU[CPU]
    MODEL --> GPU[AMD GPU]
```

Multiple logical agents do not necessarily require multiple independently loaded language models.

This allows AMBIOS to maintain specialist roles while reducing memory duplication.

---

## 12. Proposed Local Model Allocation

The following values are theoretical weight-storage estimates for four-bit models, excluding runtime overhead, KV cache and other allocations.

| Model size | Approximate weight storage | Intended workload |
|---|---:|---|
| 1B | 0.5 GB | Classification |
| 3B | 1.5 GB | Intent routing |
| 4B | 2 GB | Lightweight conversation |
| 7B | 3.5 GB | General specialist work |
| 8B | 4 GB | Research and structured reasoning |
| 14B | 7 GB | Conditional advanced reasoning |
| 20B | 10 GB | Restricted experimentation |
| 32B | 16 GB | Not preferred for initial local deployment |

### Initial qualification priorities

| Priority | Model class | Objective |
|---|---|---|
| P0 | 1–4B | Responsive ambient interaction |
| P0 | 7–8B | Structured specialist execution |
| P1 | 9–14B | Higher reasoning capability |
| P2 | 20B+ | Conditional experiments |

A model fitting into available VRAM does not establish that it can run efficiently alongside games, browsers, development tools and speech-processing workloads.

---

## 13. Resource-Aware Inference Scheduling

AMBIOS should eventually schedule intelligence according to human attention and workstation activity.

| Priority | Workload |
|---|---|
| P0 | Emergency control |
| P1 | Audio interruption |
| P2 | Human conversational response |
| P3 | Human approval interaction |
| P4 | Foreground assignment |
| P5 | Background specialist |
| P6 | Scheduled assignment |
| P7 | Memory indexing |
| P8 | Maintenance and evaluation |

```mermaid
flowchart TD
    REQUEST[Intelligence Request]
    PRIVACY{Transfer Authorized?}
    CAPACITY{Local Resources Available?}
    PRIORITY[Priority Scheduler]
    LOCAL[Local Inference]
    CLOUD{Cloud Explicitly Authorized?}
    REMOTE[Cloud Inference]
    WAIT[Defer Assignment]

    REQUEST --> PRIVACY
    PRIVACY -->|Local only| CAPACITY
    PRIVACY -->|Cloud permitted| CAPACITY

    CAPACITY -->|Yes| PRIORITY
    PRIORITY --> LOCAL
    CAPACITY -->|No| CLOUD

    CLOUD -->|Yes| REMOTE
    CLOUD -->|No| WAIT
```

This scheduler remains a target architecture. R025 does not implement GPU admission control or cloud routing.

---

## 14. FE-012 — Backend Qualification Matrix

The local inference backend should be selected through controlled measurements rather than theoretical compatibility alone.

| Configuration | Backend | Qualification |
|---|---|---|
| A | CPU-only | Baseline |
| B | Vulkan partial GPU offload | High priority |
| C | Vulkan full GPU offload | High priority |
| D | ROCm/HIP | Conditional compatibility |
| E | Ollama-managed inference | Comparative |
| F | Authorized cloud inference | Comparative |

### Required controlled variables

| Variable | Benchmark requirement |
|---|---|
| Model | Same model revision |
| Model file | Record file hash |
| Quantization | Identical where possible |
| Context size | 2K, 4K, 8K and 16K |
| Prompt | Same evaluation fixture |
| Generation limit | Identical |
| Sampling | Controlled |
| GPU offload | Record configuration |
| Background workload | Idle and active workstation |
| Runtime version | Record exact build |

### Required measurements

| Metric | Purpose |
|---|---|
| Model loading time | Startup responsiveness |
| Time to first token | Conversational latency |
| Prompt processing throughput | Context-processing performance |
| Generation throughput | Reasoning responsiveness |
| Peak RAM | System-memory pressure |
| Peak VRAM | GPU-memory pressure |
| Structured-output success | Agent compatibility |
| Tool-selection accuracy | Operational reliability |
| Evidence-validation success | Deliverable reliability |
| Foreground application impact | Workstation coexistence |
| Cancellation latency | Human control |

No values have been invented for these measurements.

---

## 15. Actual Environment Qualification

I inspected the available execution environment before attempting local inference.

Actual results:

```text
Linux x86_64
llama-server unavailable
ollama unavailable
vulkaninfo unavailable
rocminfo unavailable
ls: cannot access '/dev/dri': No such file or directory
```

| Requirement | Result |
|---|---|
| Linux environment | Available |
| Python execution | Available |
| Local HTTP transport | Available |
| llama.cpp inference server | Unavailable |
| Ollama | Unavailable |
| Vulkan diagnostic utility | Unavailable |
| ROCm diagnostic utility | Unavailable |
| GPU device interface | Unavailable |
| Physical AMD workstation | Not accessible |

:chatgpt-content-reference{index="15"}

Consequently, actual GPU inference and model-quality benchmarks remain blocked.

---

## 16. Actual Automated Test Results

All seven new provider integration tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_success` | HTTP provider completes workforce fixture | PASS |
| `test_denied` | Unauthorized transfer rejected before request | PASS |
| `test_redirect` | HTTP redirect rejected | PASS |
| `test_bad_json` | Malformed server response rejected | PASS |
| `test_oversize` | Excessive HTTP response rejected | PASS |
| `test_unauthorized_tool` | Model-generated unauthorized resource rejected | PASS |
| `test_fabrication` | Unsupported evidence rejected | PASS |

Actual execution output:

```text
test_bad_json ... ok
test_denied ... ok
test_fabrication ... ok
test_oversize ... ok
test_redirect ... ok
test_success ... ok
test_unauthorized_tool ... ok

----------------------------------------------------------------------
Ran 7 tests in 3.192s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 7 |
| Tests passed | 7 |
| Tests failed | 0 |
| Test duration | 3.192 seconds |
| Real HTTP server | Yes |
| Workforce execution | Yes |
| Actual model inference | No |
| GPU inference | No |
| API expenditure | $0 |

:chatgpt-content-reference{index="16"}

The test duration is not an inference-performance measurement.

---

## 17. Running the Local Intelligence Adapter

Extract the R025 package.

### Run the integration tests

```bash
cd ambios-r025

python3 -m unittest discover \
  -s experiments/FE-012 -v
```

### Connect to an existing local inference server

Once you have independently installed a compatible llama.cpp server and obtained a suitable GGUF model, a typical CPU-only starting configuration would be:

```bash
llama-server \
  -m /path/to/model.gguf \
  --host 127.0.0.1 \
  --port 8080 \
  -c 4096 \
  -ngl 0
```

The exact supported arguments depend on the installed llama.cpp version.

### Execute the AMBIOS workforce evaluation

```bash
python3 experiments/FE-012/provider.py \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-local-transfer
```

Replace `YOUR_MODEL_ID` with the model identifier supported by your server.

The evaluation attempts to obtain structured findings using the existing Researcher and Reviewer workflow.

A model that produces invalid tool requests, unsupported findings or malformed output will fail the evaluation.

### Output structure

```json
{
  "artifact": {
    "task": "local-eval",
    "kind": "verified-synthetic-fixture",
    "findings": [],
    "calls": 0,
    "trace": []
  },
  "metrics": []
}
```

This is an illustrative structure, not an actual successful LLM inference result.

---

## 18. Updated Repository Structure

```text
ambios-r025/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── docs/
└── experiments/
    ├── FE-001/
    │   └── Hardware diagnostics
    ├── FE-002/
    │   └── Desktop interface
    ├── FE-003/
    │   └── Native intelligence harness
    ├── FE-004/
    │   └── Durable Task Kernel
    ├── FE-005/
    │
