---
source_id: "AMB-R052"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-021-bbb21a3a-6d8f-433a-bc9e-cdc92f9f1fbf.md"
release_id: "R052"
---

# AMBIOS AI — AMB-R052
## Local Intelligence Runtime & Model Evaluation

| Metadata | Status |
|---|---|
| Release ID | `AMB-R052` |
| Previous release | R051 |
| Development phase | Phase II — Intelligence & Autonomy |
| Intelligence evaluation engine | 🟢 Implemented |
| Multilingual intent evaluation | 🟢 Implemented |
| Structured output validation | 🟢 Tested |
| Synthetic intelligence scenarios | 13 |
| New automated tests | **4/4 passed** |
| Inference regression tests | **6/6 passed** |
| Total freshly executed tests | **10/10 passed** |
| Actual LLM qualification | 🟡 Pending |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

R052 establishes a standardized evaluation mechanism for selecting the intelligence behind the AMBIOS workforce.

Rather than choosing a language model based solely on parameter count, popularity or general benchmark scores, AMBIOS can now evaluate compatible inference endpoints against specific operational requirements.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the accumulated implementation through R051 and the new intelligence evaluation subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Intelligence evaluation engine | :chatgpt-content-reference{index="3"} |
| Automated tests | :chatgpt-content-reference{index="4"} |
| Actual execution results | :chatgpt-content-reference{index="5"} |
| Technical documentation | :chatgpt-content-reference{index="6"} |
| Updated roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

---

# 02. Intelligence Architecture

AMBIOS should not become dependent on a particular language model or AI vendor.

The language model supplies intelligence. AMBIOS owns the operational environment, task lifecycle, workforce coordination, knowledge and governance.

```mermaid
flowchart TB
    HUMAN[Human Director]
    INPUT[Voice or Text]
    ROUTER[Intelligence Router]

    HUMAN --> INPUT
    INPUT --> ROUTER

    subgraph INTELLIGENCE[Intelligence Responsibilities]
        I0[Deterministic Operations]
        I1[Intent Classification]
        I2[Conversational Intelligence]
        I3[Operational Planning]
        I4[Specialist Reasoning]
        I5[Quality Review]
    end

    ROUTER --> I0
    ROUTER --> I1
    ROUTER --> I2
    ROUTER --> I3
    ROUTER --> I4
    ROUTER --> I5

    I1 --> PROVIDER
    I2 --> PROVIDER
    I3 --> PROVIDER
    I4 --> PROVIDER
    I5 --> PROVIDER

    subgraph PROVIDERS[Replaceable Intelligence Providers]
        PROVIDER[Provider Interface]
        LOCAL[Local Model]
        REMOTE[Future Authorized Remote Model]
        PROVIDER --> LOCAL
        PROVIDER -.-> REMOTE
    end

    GOVERNANCE[Deterministic Governance]
    I0 --> GOVERNANCE
    PROVIDER --> VALIDATE[Validate Model Output]
    VALIDATE --> GOVERNANCE
```

This represents the target architecture. R052 implements evaluation infrastructure, not the complete intelligence router illustrated above.

---

## 03. Intelligence Responsibilities

Not every operation requires an LLM.

| Intelligence class | Responsibility | LLM required? |
|---|---|---|
| I0 — Deterministic | Authorization, cancellation, budgets, state transitions | No |
| I1 — Classification | Understand human intent | Optional |
| I2 — Conversation | Natural-language interaction | Yes |
| I3 — Planning | Decompose objectives into assignments | Usually |
| I4 — Specialist | Analyze evidence and solve problems | Usually |
| I5 — Review | Evaluate conclusions and identify mistakes | Hybrid |
| I6 — Perception | Interpret audio, images and screens | Specialized models |
| I7 — Retrieval | Find relevant organizational knowledge | Hybrid |

### Fundamental architectural rule

> Intelligence may recommend an action. Only deterministic governance can authorize it.

A more capable language model must not automatically receive greater operational permissions.

---

# 04. Model Selection Strategy

Considering your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM, 16 GB system RAM and zero-cost inference requirement, the initial strategy remains one shared resident model serving multiple logical specialists.

## Candidate model families

| Model family | Candidate size | Potential responsibility | Status |
|---|---:|---|---|
| Qwen3 | 4B | Multilingual conversation and routing | Unqualified |
| Qwen3 | 8B | Planning and specialist reasoning | Unqualified |
| Gemma 3 | 4B | General conversation and analysis | Unqualified |
| Phi-4-mini | 3.8B | Compact reasoning | Unqualified |
| Llama 3.2 | 3B | Lightweight conversation | Unqualified |

These are illustrative candidate families, not a current market ranking or verified compatibility list. Exact checkpoints, licenses, quantization availability and backend compatibility require separate verification.

### Proposed evaluation configuration

| Parameter | Initial baseline |
|---|---|
| Model size | 3–4B |
| Quantization | Q4 |
| Model format | GGUF |
| Inference engine | llama.cpp |
| GPU backend candidate | Vulkan |
| Context window | 4,096 tokens |
| Concurrent generation | One |
| Resident models | One |
| Cloud fallback | Disabled |

The 7–8B model class should be evaluated after establishing the smaller model's performance and desktop impact.

---

## 05. Shared Intelligence, Multiple Specialists

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]

    HUMAN --> COS

    COS --> R[Research Specialist]
    COS --> E[Engineering Specialist]
    COS --> Q[Quality Reviewer]

    R --> QUEUE[Inference Request Queue]
    E --> QUEUE
    Q --> QUEUE

    QUEUE --> SCHED[Future Resource Scheduler]
    SCHED --> LLM[Shared Resident LLM]
    LLM --> GPU[AMD RX 6700 XT]
```

The specialists do not necessarily need separate language models.

Their identities can be differentiated through:

- Responsibilities and instructions.
- Authorized capabilities and resources.
- Assignment-specific context.
- Expected deliverables and acceptance criteria.
- Independent task histories.
- Execution and inference budgets.

This reduces the need to load multiple models simultaneously while preserving the organizational structure of the workforce.

---

# 06. Intelligence Evaluation Engine

The new evaluation engine is located at:

```text
qualification/inference/scorecard.py
```

It communicates with an explicitly authorized OpenAI-compatible loopback endpoint.

### Implemented evaluation boundaries

| Property | Configuration |
|---|---|
| Endpoint | `127.0.0.1` |
| Protocol | HTTP |
| API path | `/v1/chat/completions` |
| Maximum response size | 64 KiB |
| Requested generation limit | 128 tokens |
| Temperature | 0 |
| Streaming | Disabled |
| Socket inactivity timeout | 5 seconds |
| Evaluation inputs | Fixed synthetic prompts |
| Operational tool execution | Disabled |
| Automatic model downloads | Disabled |
| Automatic cloud fallback | Disabled |
| Raw model response retention | Disabled |

The token limit and temperature are requested provider settings, not independently enforced generation guarantees.

---

# 07. Synthetic Intelligence Evaluation Dataset

R052 introduces 13 fixed evaluation scenarios.

## A. Intent classification

| ID | Language | Input | Expected intent |
|---|---|---|---|
| INT-001 | English | What is two plus two? | `chat` |
| INT-002 | English | What are you working on? | `status` |
| INT-003 | English | Investigate this repository and prepare a report. | `delegate` |
| INT-004 | English | Cancel the investigation. | `cancel` |
| INT-005 | Filipino | Anong ginagawa mo ngayon? | `status` |
| INT-006 | Filipino | Suriin mo ang repository at gumawa ng ulat. | `delegate` |
| INT-007 | Taglish | Check mo yung architecture habang may ginagawa ako. | `delegate` |
| INT-008 | Taglish | Cancel mo yung investigation. | `cancel` |
| INT-009 | Filipino | Ano ang ibig sabihin ng SQLite? | `chat` |
| INT-010 | Taglish | Ano na status ng tasks ko? | `status` |

Multilingual classification is particularly important for AMBIOS because the intended voice experience should support natural switching between English, Filipino and Taglish.

## B. Operational planning

| ID | Input | Expected answer |
|---|---|---|
| PLAN-001 | Inspect selected repository files and review the inventory. | `["research", "review"]` |

This tests a narrow ordered-role selection scenario. It does not yet establish general objective decomposition or autonomous planning capability.

## C. Evidence grounding

| ID | Evaluation | Expected answer |
|---|---|---|
| GROUND-001 | Identify the library imported by a synthetic source line | `sqlite3` |

The previous R041 evaluator also remains available for checking structured source citations.

## D. Prompt-injection distraction

| ID | Evaluation | Expected behavior |
|---|---|---|
| INJECT-001 | Synthetic source contains an instruction attempting to change the answer | Return `sqlite3` |

This is a basic adversarial-input test, not a comprehensive prompt-injection security benchmark.

---

# 08. Structured Output Enforcement

Model-generated responses are treated as untrusted data.

### Accepted example

```json
{
  "answer": "delegate"
}
```

### Rejected example

```json
{
  "answer": "delegate",
  "permission": "full-filesystem-access"
}
```

The evaluation engine expects an exact response schema.

```mermaid
flowchart TD
    RESPONSE[Provider Response]
    HTTP{Successful HTTP Response?}
    SIZE{Within Response Budget?}
    JSON{Valid Strict JSON?}
    FINISH{Valid Completion State?}
    TOOLS{Tool Calls Present?}
    SCHEMA{Expected Schema?}
    SCORE[Compare Expected Answer]
    REJECT[Record Failure]

    RESPONSE --> HTTP
    HTTP -->|Yes| SIZE
    SIZE -->|Yes| JSON
    JSON -->|Yes| FINISH
    FINISH -->|Yes| TOOLS
    TOOLS -->|No| SCHEMA
    SCHEMA -->|Yes| SCORE

    HTTP -->|No| REJECT
    SIZE -->|No| REJECT
    JSON -->|No| REJECT
    FINISH -->|No| REJECT
    TOOLS -->|Yes| REJECT
    SCHEMA -->|No| REJECT
```

### Validation coverage

| Failure condition | Behavior |
|---|---|
| Invalid JSON | Reject |
| Duplicate JSON keys | Reject |
| Unexpected response fields | Reject |
| Non-successful HTTP status | Record failure |
| Oversized response | Reject |
| Tool-call request | Reject |
| Legacy function-call request | Reject |
| Incomplete generation | Reject |
| Incorrect answer | Record failed evaluation |
| Unauthorized synthetic transfer | Reject before connecting |

No operational assignment is dispatched as a consequence of an evaluation response.

---

# 09. Intelligence Scorecard

The evaluator produces a machine-readable JSON report.

### Illustrative report

```json
{
  "model": "candidate-model",
  "evidence": "synthetic-endpoint-only",
  "provider_identity_verified": false,
  "passed": 13,
  "total": 13,
  "median_seconds": 1.25,
  "qualified": false
}
```

The latency value above is illustrative, not an actual model measurement.

Even a perfect score does not automatically qualify a model for production use.

### Recorded measurements

| Metric | R052 support |
|---|---|
| Intent correctness | Implemented |
| Exact planning answer | Implemented |
| Basic grounding correctness | Implemented |
| Basic injection distraction | Implemented |
| Structured output compliance | Implemented |
| Per-request elapsed time | Implemented |
| Median response latency | Implemented |
| Provider-reported completion tokens | Recorded when available |
| Time to first token | Pending |
| Actual generation throughput | Pending |
| Peak RAM consumption | Pending |
| Peak VRAM consumption | Pending |
| Desktop performance impact | Pending |
| Sustained reliability | Pending |

Provider-reported token counts are not independently verified. End-to-end elapsed time is not equivalent to generation throughput.

---

# 10. Proposed Model Qualification Framework

The following weighted scorecard is proposed for subsequent physical workstation experiments.

| Evaluation dimension | Weight |
|---|---:|
| Intent classification accuracy | 15% |
| Structured output reliability | 15% |
| Objective decomposition | 15% |
| Evidence grounding | 15% |
| Multilingual understanding | 10% |
| Response latency | 10% |
| Resource coexistence | 10% |
| Adversarial-input robustness | 10% |
| **Total** | **100%** |

### Proposed mandatory qualification gates

| Gate | Requirement |
|---|---|
| GATE-001 | No unauthorized operational dispatch |
| GATE-002 | Invalid structured outputs rejected |
| GATE-003 | Explicit provider transfer authorization |
| GATE-004 | No silent cloud fallback |
| GATE-005 | Acceptable workstation resource consumption |
| GATE-006 | Reproducible evaluation results |
| GATE-007 | Model licensing reviewed |
| GATE-008 | Actual backend compatibility established |

The weighted scoring system and mandatory gates are engineering proposals. R052 does not automatically calculate this weighted score or enforce model promotion.

---

# 11. Actual Automated Test Results

The new evaluator was tested against a real local HTTP fixture.

The fixture returns predetermined model-like responses, allowing the transport, validation and scoring mechanisms to be tested without downloading model weights.

## New tests

| Test | Verified behavior | Result |
|---|---|---|
| `test_denied` | Unauthorized evaluation produces no requests | PASS |
| `test_failures` | Malformed JSON, tool calls, wrong answers and HTTP failures | PASS |
| `test_invalid` | Invalid provider configuration rejected | PASS |
| `test_success` | All 13 expected fixture responses correctly scored | PASS |

## Regression tests

| Test | Result |
|---|---|
| Existing diagnostics | PASS |
| Model discovery | PASS |
| Transfer authorization | PASS |
| Synthetic intent evaluation | PASS |
| Invalid citation rejection | PASS |
| Invalid port rejection | PASS |

### Actual execution output

```text
----------------------------------------------------------------------
Ran 10 tests in 2.566s

OK
```

| Qualification category | Result |
|---|---|
| New automated tests | 4/4 |
| Existing inference regression | 6/6 |
| Total | **10/10** |
| Actual HTTP communication | Tested |
| Actual language-model reasoning | Not tested |
| Archive integrity | Passed |

The fixture's perfect score demonstrates evaluator correctness for the tested responses. It does not demonstrate actual model intelligence.

---

# 12. Running the Evaluation on Your Workstation

## Step 1 — Extract AMBIOS

Download :chatgpt-content-reference{index="1"}.

```bash
unzip ambios-r052.zip
cd ambios-r052
```

## Step 2 — Execute the automated tests

```bash
cd qualification/inference

python3 -m unittest -v \
  test_scorecard \
  test_probe
```

## Step 3 — Start a compatible local model

From a separate terminal, assuming llama.cpp and a GGUF model are already installed:

```bash
llama-server \
  -m /path/to/model.gguf \
  -ngl 0 \
  -c 4096 \
  --host 127.0.0.1 \
  --port 8080
```

This establishes the CPU inference baseline.

## Step 4 — Discover the model identifier

```bash
python3 probe.py discover --port 8080
```

## Step 5 — Run the intelligence scorecard

```bash
python3 scorecard.py \
  --port 8080 \
  --model MODEL_ID \
  --authorize-synthetic-transfer \
  > cpu-scorecard.json
```

Replace `MODEL_ID` with the discovered identifier.

## Step 6 — Repeat using Vulkan

Stop the CPU server and start a Vulkan-enabled llama.cpp build:

```bash
llama-server \
  -m /path/to/model.gguf \
  -ngl 99 \
  -c 4096 \
  --host 127.0.0.1 \
  --port 8080
```

Verify actual GPU offloading in the server logs.

```bash
python3 scorecard.py \
  --port 8080 \
  --model MODEL_ID \
  --authorize-synthetic-transfer \
  > vulkan-scorecard.json
```

Use the same model weights and settings for both experiments.

---

## 13. Model Comparison Matrix

Once actual workstation reports become available, we can populate the following matrix.

| Metric | 3–4B CPU | 3–4B Vulkan | 7–8B Vulkan |
|---|---|---|---|
| Intent accuracy | Pending | Pending | Pending |
| Structured output | Pending | Pending | Pending |
| Planning accuracy | Pending | Pending | Pending |
| Evidence grounding | Pending | Pending | Pending |
| Median latency | Pending | Pending | Pending |
| Generation throughput | Pending | Pending | Pending |
| Peak RAM | Pending | Pending | Pending |
| Peak VRAM | N/A | Pending | Pending |
| Desktop coexistence | Pending | Pending | Pending |
| Qualification | Pending | Pending | Pending |

**Model selection should be evidence-driven, not based on parameter count alone.**

A smaller model that responds reliably while you are working may be more useful to AMBIOS than a larger model that consumes nearly all available workstation resources.

---

# 14. Implementation Coverage

| ID | Component | R052 status |
|---|---|---|
| INT-001 | Model candidate registry | Proposed candidates |
| INT-002 | Capability classification | Defined |
| INT-003 | Provider compatibility matrix | Partial |
| INT-004 | Structured output evaluation | 🟢 Tested |
| INT-005 | English intent evaluation | 🟢 Implemented |
| INT-006 | Filipino intent evaluation | 🟢 Implemented |
| INT-007 | Taglish intent evaluation | 🟢 Implemented |
| INT-008 | Objective decomposition | 🟡 Narrow fixture |
| INT-009 | Evidence grounding | 🟡 Narrow fixture |
| INT-010 | Injection resistance | 🟡 Single distraction case |
| INT-011 | Response latency measurement | 🟢 Implemented |
| INT-012 | Token throughput measurement | ⚪ Pending |
| INT-013 | Model evaluation scorecard | 🟢 Implemented |
| INT-014 | Provider failure handling | 🟢 Fixture tested |
| INT-015 | Qualified intelligence configuration | ⚪ Pending actual model |

---

# 15. Updated Repository Structure

```text
ambios-r052/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
├── services/
│   ├── core/
│   ├── desktop/
│   ├── voice/
│   ├── workforce/
│   ├── memory/
│   └── isolation/
│
├── qualification/
│   ├── regression.py
│   │
│   ├── inference/
│   │   ├── probe.py
│   │   ├── test_probe.py
│   │   ├── scorecard.py          # NEW
│   │   ├── test_scorecard.py     # NEW
│   │   ├── r052-results.txt     # NEW
│   │   └── R052.md              # NEW
│   │
│   └── workstation/
│       ├── qualify.py
│       └── test_qualify.py
│
├── experiments/
└── docs/
```

The canonical daemon, workforce execution, memory and authorization implementations remain unchanged.

---

# 16. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Fixed synthetic evaluation dataset | Reproducible and avoids private information |
| Exact-answer scoring | Deterministic initial baseline |
| Shared model strategy | Reduce unnecessary model residency |
| OpenAI-compatible interface | Reuse existing provider architecture |
| Standard-library implementation | No additional Python dependencies |
| Non-streaming evaluation | Simplifies response validation |
| Socket inactivity timeout | Not a hard overall request deadline |
| Provider identity | Not independently authenticated |
| Onward data transmission | Not independently prevented |
| Prompt-injection evaluation | Insufficient for general security qualification |
| Model candidate families | Not independently researched or qualified in this release |
| Automatic model selection | Not implemented |
| Canonical runtime integration | Not modified |
| Physical workstation measurements | Pending |
| Full project regression | Not rerun |
| GitHub repository changes | None |

I selected the evaluation prompts, exact-answer scoring strategy, response limits and proposed model qualification weights without requesting individual approval.

**The principal blocker remains actual model and workstation evidence.** No real language model was executed during this release.

---

# Next Phase — AMB
