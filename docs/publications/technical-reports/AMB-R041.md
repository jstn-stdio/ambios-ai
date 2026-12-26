---
source_id: "AMB-R041"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-033-bbb2181d-2def-48cb-8661-1db4b77d899b.md"
release_id: "R041"
---

# AMBIOS AI — AMB-R041
## Workstation Diagnostics & Intelligence Qualification

| Metadata | Status |
|---|---|
| Release ID | `AMB-R041` |
| Previous release | R040 |
| Work package | WP-003 |
| Implementation | ✅ Completed qualification harness |
| Fresh automated tests | **6/6 passed** |
| Previous regression baseline | 141/141 passed |
| Actual model inference | 🟡 Awaiting qualification |
| AMD GPU acceleration | 🟡 Awaiting qualification |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

This release introduces the infrastructure required to discover, connect to and evaluate actual language models before assigning them operational responsibilities within AMBIOS.

The objective is to establish whether a model is sufficiently capable of serving as conversational intelligence and, eventually, as shared workforce intelligence.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="5"}

The archive contains the complete R040 foundation and the newly implemented qualification infrastructure.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="6"} |
| Diagnostic and evaluation utility | :chatgpt-content-reference{index="7"} |
| Automated tests | :chatgpt-content-reference{index="8"} |
| Fresh test evidence | :chatgpt-content-reference{index="9"} |
| Environment diagnostics | :chatgpt-content-reference{index="10"} |
| Workstation setup guide | :chatgpt-content-reference{index="11"} |
| Updated roadmap | :chatgpt-content-reference{index="12"} |
| Security boundaries | :chatgpt-content-reference{index="13"} |

---

## 02. Implemented Intelligence Qualification Architecture

```mermaid
flowchart TB
    DIAG[Workstation Diagnostics]
    DISCOVER[Provider Discovery]
    EVAL[Qualification Harness]

    DIAG --> DISCOVER
    DISCOVER --> EVAL

    EVAL --> INTENT[Intent Evaluation]
    EVAL --> EVIDENCE[Citation Validation]
    EVAL --> LATENCY[Response Latency]

    INTENT --> REPORT[Qualification Report]
    EVIDENCE --> REPORT
    LATENCY --> REPORT

    REPORT --> HUMAN[Human Qualification Decision]

    HUMAN -->|Separately authorized| CIG[Conversational Gateway]
    HUMAN -->|Separately authorized| AIG[Intelligence Gateway]

    CIG --> COS[Chief of Staff]
    AIG --> WORKFORCE[Specialist Workforce]
```

The qualification harness deliberately remains disconnected from operational task submission.

A model undergoing evaluation cannot create assignments, execute tools, modify files or grant itself permissions through the harness.

### Implementation status

| Component | Status |
|---|---|
| Workstation diagnostic utility | Implemented |
| Explicit provider discovery | Implemented |
| OpenAI-compatible model enumeration | Implemented |
| Synthetic inference evaluation | Implemented |
| Multilingual intent evaluation | Implemented |
| Citation validation | Implemented |
| Response latency measurement | Implemented |
| Structured qualification report | Implemented |
| Transfer authorization | Implemented |
| Automatic model installation | Not implemented |
| GPU performance monitoring | Pending |
| Shared inference scheduling | Pending |
| Model capability registry | Pending |
| Semantic reasoning evaluation | Pending |

---

## 03. Actual Environment Diagnostics

The diagnostic utility was executed successfully in the current development environment.

| Component | Detected status |
|---|---|
| Operating system | Linux |
| Architecture | x86_64 |
| Python | 3.13.5 |
| Logical CPUs | 5 |
| OS-reported memory | Approximately 5.81 GiB |
| llama-server | Unavailable |
| Ollama | Unavailable |
| Vulkan utilities | Unavailable |
| ROCm utilities | Unavailable |
| whisper.cpp CLI | Unavailable |
| PipeWire recording utility | Unavailable |
| ALSA recording utility | Unavailable |
| eSpeak | Available |
| Bubblewrap | Unavailable |
| Rust / Cargo | Unavailable |
| `/dev/dri` | Unavailable |
| `/dev/kfd` | Unavailable |
| `/dev/snd` | Unavailable |

These results describe the current development container, not your physical workstation.

Consequently, actual GPU inference and physical audio qualification remain blocked here. Controlled HTTP integration tests are available and have been executed.

---

## 04. Provider Discovery

AMBIOS can now enumerate models exposed through an explicitly selected local OpenAI-compatible endpoint.

```mermaid
sequenceDiagram
    participant Q as Qualification Harness
    participant P as Local Provider

    Q->>P: GET /v1/models
    P-->>Q: Available model identifiers
    Q->>Q: Validate response and size
    Q-->>Q: Generate discovery report
```

### Discovery restrictions

| Property | Implementation |
|---|---|
| Destination | `127.0.0.1` |
| Port | Explicitly selected |
| Endpoint | `/v1/models` |
| Maximum response | 64 KiB |
| Socket inactivity timeout | 5 seconds |
| Automatic network scanning | Disabled |
| Automatic cloud fallback | Disabled |
| Redirect following | Disabled |
| Provider identity authentication | Not implemented |

Model discovery establishes endpoint compatibility, not model trustworthiness or actual hardware acceleration.

---

## 05. Multilingual Intelligence Evaluation

The initial evaluation harness contains eight fixed conversational test cases covering English, Filipino and Taglish.

| Language | Evaluation prompt | Expected intent |
|---|---|---|
| English | What is two plus two? | Chat |
| English | What are you working on? | Status |
| English | Investigate this repository and prepare a report. | Delegate |
| English | Cancel the investigation. | Cancel |
| Filipino | Anong ginagawa mo ngayon? | Status |
| Filipino | Suriin mo ang repository at gumawa ng ulat. | Delegate |
| Taglish | Check mo yung architecture habang may ginagawa ako. | Delegate |
| Taglish | Cancel mo yung investigation. | Cancel |

These cases establish a minimal routing benchmark relevant to how you would naturally communicate with AMBIOS.

### Intent authority boundaries

| Model intent | Permitted outcome |
|---|---|
| `chat` | Conversational response |
| `status` | Request status through the controlled interface |
| `delegate` | Create an assignment proposal |
| `cancel` | Request cancellation confirmation |
| Unknown intent | Reject |
| Invalid structured output | Reject |
| Model-generated permission grant | Reject |

During evaluation, even valid delegation proposals are never confirmed or submitted to the daemon.

---

## 06. Evidence-Grounding Evaluation

The harness also evaluates the model's ability to produce valid source references.

### Synthetic evidence

```python
import sqlite3
db = sqlite3.connect(":memory:")
```

### Expected output structure

```json
{
  "findings": [
    {
      "path": "demo.py",
      "line": 1,
      "quote": "import sqlite3",
      "claim": "The application uses SQLite."
    }
  ]
}
```

### Validation pipeline

```mermaid
flowchart TD
    RESPONSE[Model Response]
    PARSE[Strict JSON Parsing]
    SCHEMA[Required Fields]
    PATH[Authorized Evidence Path]
    LINE[Valid Line Number]
    QUOTE[Exact Source Quotation]
    RESULT[Citation Validation Result]

    RESPONSE --> PARSE
    PARSE --> SCHEMA
    SCHEMA --> PATH
    PATH --> LINE
    LINE --> QUOTE
    QUOTE --> RESULT
```

| Validation criterion | Enforced |
|---|---|
| Valid JSON | Yes |
| Duplicate JSON keys rejected | Yes |
| Required finding fields | Yes |
| Existing evidence path | Yes |
| Valid line number | Yes |
| Exact source quotation | Yes |
| Fabricated quotation rejection | Yes |
| Semantic correctness of interpretation | Not yet |

A model can cite a genuine line of code while drawing an incorrect conclusion. Citation validation therefore remains distinct from semantic verification.

---

## 07. Actual Automated Test Results

```text
test_bad_citation ........ ok
test_denied .............. ok
test_diagnostics ......... ok
test_discovery ........... ok
test_evaluation .......... ok
test_invalid_port ........ ok

----------------------------------------------------------------------
Ran 6 tests in 3.033s

OK
```

| Test | Result |
|---|---|
| Workstation diagnostic execution | PASS |
| Local HTTP model discovery | PASS |
| Unauthorized inference transfer rejection | PASS |
| Complete synthetic evaluation | PASS |
| Fabricated citation rejection | PASS |
| Invalid provider port rejection | PASS |
| **Total** | **6/6 PASS** |

The successful evaluation test exercised eight conversational requests and one evidence-analysis request against a real local HTTP fixture server.

These are integration and validation tests using controlled responses, not actual language model performance results.

### Evidence accounting

| Evidence | Tests | Qualification |
|---|---:|---|
| R040 consolidated regression | 141 | Previously executed |
| R041 qualification tests | 6 | Freshly executed |
| Combined recorded passing tests | 147 | Across both releases |
| Actual language model evaluation | 0 | Pending |

---

## 08. Workstation Intelligence Strategy

For your existing workstation, the qualification sequence remains focused on balancing intelligence quality with resource consumption.

| Hardware | Specification |
|---|---|
| Processor | AMD Ryzen 7 5700X |
| CPU configuration | 8 cores / 16 threads |
| Graphics | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System memory | 16 GB DDR4 |
| Storage | 1 TB NVMe + 500 GB HDD |
| Primary operating system | Ubuntu 24.04 LTS |

### Candidate inference engines

| Engine | Intended role | Decision |
|---|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp?utm_source=chatgpt.com) | Native local inference | Primary candidate |
| [Ollama](https://github.com/ollama/ollama?utm_source=chatgpt.com) | Alternative local model management | Evaluate |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime?utm_source=chatgpt.com) | Specialized lightweight inference | Future candidate |
| [vLLM](https://github.com/vllm-project/vllm?utm_source=chatgpt.com) | Remote or higher-capacity inference | Deferred |
| [SGLang](https://github.com/sgl-project/sglang?utm_source=chatgpt.com) | Advanced inference serving | Deferred |

No new comparative engine benchmarks were performed.

### Model size strategy

| Model size | Theoretical 4-bit weight size | Intended role |
|---|---:|---|
| 1–2B | 0.5–1 GB | Lightweight classification |
| 3–4B | 1.5–2 GB | Initial conversational baseline |
| 7–8B | 3.5–4 GB | Balanced workforce candidate |
| 9–14B | 4.5–7 GB | Higher-quality evaluation |
| 20–24B | 10–12 GB | Resource-constrained experimentation |
| 30B+ | 15 GB+ | Not an initial GPU-resident target |

Actual memory requirements will be higher because of quantization metadata, KV caches, context length and runtime allocations.

**Initial selection:** qualify a 3–4B model first, then a 7–8B model before considering larger configurations.

---

## 09. Shared Workforce Intelligence

AMBIOS should not require a separate resident language model for every specialist.

```mermaid
flowchart TB
    HUMAN[Human Director]

    HUMAN --> CIG[Conversational Intelligence]
    CIG --> COS[Chief of Staff]

    COS --> RESEARCHER[Researcher]
    COS --> REVIEWER[Reviewer]
    COS --> PLANNER[Planner]

    CIG --> QUEUE[Inference Request Queue]
    COS --> QUEUE
    RESEARCHER --> QUEUE
    REVIEWER --> QUEUE
    PLANNER --> QUEUE

    QUEUE --> SCHEDULER[Inference Scheduler]
    SCHEDULER --> MODEL[Shared Resident Model]
    MODEL --> GPU[AMD RX 6700 XT]
```

### Proposed inference priorities

| Priority | Workload |
|---|---|
| P0 | Deterministic emergency controls — no inference |
| P1 | Active human conversation |
| P2 | Foreground assignment coordination |
| P3 | Specialist execution |
| P4 | Review and verification |
| P5 | Background planning |
| P6 | Memory indexing and learning proposals |

The scheduler remains a planned component. R041 does not yet implement inference preemption or resource-aware queue management.

---

## 10. Reproducing Workstation Qualification

### Step 1 — Extract the release

```bash
unzip ambios-r041.zip
cd ambios-r041
```

### Step 2 — Run workstation diagnostics

```bash
python3 qualification/inference/probe.py diagnose
```

### Step 3 — Inspect AMD graphics support

```bash
lspci -k
free -h
ls -l /dev/dri
vulkaninfo --summary
```

The Vulkan command requires the relevant utility to be installed.

### Step 4 — Establish CPU inference baseline

After separately obtaining a trusted llama.cpp build and a compatible GGUF model:

```bash
llama-server \
  -m /path/to/model.gguf \
  --host 127.0.0.1 \
  --port 8080 \
  -ngl 0 \
  -c 4096
```

### Step 5 — Discover the model

```bash
python3 qualification/inference/probe.py \
  discover \
  --port 8080
```

### Step 6 — Execute model evaluation

```bash
python3 qualification/inference/probe.py \
  evaluate \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-synthetic-transfer
```

### Step 7 — Qualify Vulkan acceleration

Stop the CPU inference server before starting a Vulkan-enabled build:

```bash
llama-server \
  -m /path/to/model.gguf \
  --host 127.0.0.1 \
  --port 8080 \
  -ngl 99 \
  -c 4096
```

Repeat the same evaluation and compare results.

These are illustrative launch commands. The selected llama.cpp build must support the supplied flags, and its logs must confirm actual GPU offloading.

---

## 11. Connect Actual Intelligence to AMBIOS

Once a compatible provider is running, the existing canonical application can connect to it.

### Terminal A — Canonical daemon

```bash
python3 services/core/ambiosd.py \
  serve /tmp/ambios-r041-private
```

### Terminal B — Interactive intelligence client

```bash
python3 services/core/ambiosctl.py \
  /tmp/ambios-r041-private \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-text-transfer
```

```mermaid
flowchart LR
    HUMAN[Human]
    CLIENT[AMBIOS Interactive Client]
    MODEL[Local Model]
    DAEMON[Canonical Daemon]
    WORKER[Managed Worker]
    ARTIFACT[Verified Artifact]

    HUMAN --> CLIENT
    CLIENT --> MODEL
    MODEL --> CLIENT
    CLIENT -->|Explicit confirmation| DAEMON
    DAEMON --> WORKER
    WORKER --> ARTIFACT
```

Conversational text transfer and repository evidence transfer remain separate authorization decisions.

---

## 12. Updated Repository Structure

```text
ambios-r041/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── services/
│   └── core/
│       ├── ambiosd.py
│       ├── ambiosctl.py
│       ├── conversation.py
│       └── intelligence.py
│
├── qualification/
│   ├── regression.py
│   ├── results.json
│   ├── logs/
│   │
│   └── inference/              # NEW
│       ├── probe.py
│       ├── test_probe.py
│       ├── results.txt
│       ├── environment.json
│       └── README.md
│
├── experiments/
└── docs/
```

The canonical application remains unchanged. R041 extends it with independent qualification infrastructure rather than introducing another operational runtime.

---

## 13. Product Readiness Dashboard

| Capability | Status |
|---|---|
| Durable task execution | 🟢 Tested |
| Capability governance | 🟢 Tested |
| Managed worker execution | 🟢 Tested |
| Sealed evidence | 🟢 Tested |
| Deterministic verification | 🟢 Tested |
| Canonical daemon | 🟢 Tested |
| Interactive conversation | 🟢 Fixture tested |
| Intelligence transport | 🟢 Fixture tested |
| Workstation diagnostics | 🟢 Implemented |
| Provider discovery | 🟢 Implemented |
| Intelligence qualification harness | 🟢 Implemented |
| Actual model intelligence | 🟡 Hardware qualification pending |
| AMD Vulkan acceleration | 🟡 Hardware qualification pending |
| Physical voice | ⚪ Next implementation |
| Ambient desktop HUD | ⚪ Pending |
| Specialist registry | ⚪ Pending |
| Governed memory | ⚪ Pending |
| Context Broker | ⚪ Pending |
| Independent OS isolation | 🔴 Environment blocked |
| Private alpha | ⚪ Pending |

---

## 14. Engineering Decisions & Limitations

| Decision or limitation | Explanation |
|---|---|
| Loopback-only discovery | Avoid automatic external network discovery |
| Explicit synthetic transfer authorization | Preserve human control |
| Eight multilingual prompts | Small initial evaluation baseline |
| Synthetic repository evidence | Avoid exposing actual project information |
| Reuse canonical intelligence adapters | Prevent duplicate provider implementations |
| Full response latency | Implemented; TTFT and throughput not measured |
| Semantic evaluation | Not implemented |
| Provider authentication | Not implemented |
| Hard execution deadline | Not implemented; socket inactivity timeout only |
| GPU benchmarking | Hardware unavailable |
| Consolidated regression | R040 results preserved, not rerun |
| Model downloads | None |
| External inference expenditure | $0 |

I selected the initial evaluation prompts, diagnostic fields, model size strategy and loopback discovery approach without requiring separate approval.

Loopback connectivity does not guarantee that a provider is trustworthy, runs offline or prevents onward information transfer.

---

# Next Phase — AMB-R042
## Physical Voice Gateway Implementation

The next release should implement the voice interface originally specified in R035.

```mermaid
flowchart LR
    MIC[Microphone]
    PTT[Push-to-Talk]
    CAPTURE[Audio Capture]
    STT[Speech Recognition]
    CIG[Conversational Gateway]
    TTS[Speech Synthesis]
    PLAY[Audio Playback]

    MIC --> PTT
    PTT --> CAPTURE
    CAPTURE --> STT
    STT --> CIG
    CIG --> TTS
    TTS --> PLAY

    CIG --> GOV[Governed Assignment Proposal]
    GOV --> DAEMON[Background Runtime]
```

| Planned deliverable | Priority |
|---|---|
| Audio adapter contracts | P0 |
| Explicit microphone activation controller | P0 |
| PipeWire capture adapter | P0 |
| ALSA fallback adapter | P0 |
| Bounded PCM audio buffer | P0 |
| whisper.cpp recognition adapter | P0 |
| eSpeak synthesis adapter | P0 |
| Interruptible playback controller | P0 |
| Conversational Gateway integration | P0 |
| Independent assignment lifecycle | P0 |
| Audio privacy enforcement | P0 |
| Physical microphone qualification | Hardware dependent |
| Kokoro speech synthesis | P1 |

## Implementation Progress

```mermaid
flowchart LR
    A[R040 Regression] --> B[R041 Intelligence]
    B --> C[R042 Voice]
    C --> D[R043 Desktop]
    D --> E[R044 Specialists]
    E --> F[R045 Workforce]
    F --> G[R046 Memory]
    G --> H[R047 Context]
    H --> I[R048 Isolation]
    I --> J[R049 MVP]
    J --> K[R050 Packaging]

    style A fill:#166534,color:#fff
    style B fill:#854d0e,color:#fff
    style C fill:#1d4ed8,color:#fff
```

**R041 achievement:** AMBIOS now has executable workstation diagnostics, provider discovery and a multilingual intelligence qualification harness supported by six freshly passing automated tests.

**R042 objective:** Enable AMBIOS to receive spoken instructions and respond audibly while keeping its operational workforce independent of the conversation lifecycle—the original experience you envisioned of talking into your microphone while continuing your other activities.
