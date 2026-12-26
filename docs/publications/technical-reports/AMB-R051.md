---
source_id: "AMB-R051"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-022-bbb218ed-0356-4164-8fe3-ef066eb0fe8a.md"
release_id: "R051"
---

# AMBIOS AI — AMB-R051
## Physical Workstation Qualification & Performance Baseline

| Metadata | Status |
|---|---|
| Release ID | `AMB-R051` |
| Previous release | R050 |
| Development phase | Phase II — Intelligence & Autonomy |
| Workstation qualification toolkit | 🟢 Implemented |
| Environment diagnostics | 🟢 Executed |
| Automated qualification collector | 🟢 Tested |
| Fresh automated tests | **6/6 passed** |
| Release archive | ✅ Integrity verified |
| Physical workstation qualification | 🟡 Awaiting execution |
| Independent execution isolation | 🔴 Blocked in development environment |
| External API expenditure | $0 |

R051 begins the second development phase of AMBIOS. Instead of adding more architectural components, this release establishes a reproducible method for qualifying the existing implementation against your actual computer.

The objective is to determine whether AMBIOS can operate alongside your everyday applications without unnecessarily consuming workstation resources.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R050 implementation alongside the new workstation qualification toolkit.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Workstation qualification collector | :chatgpt-content-reference{index="3"} |
| Automated tests | :chatgpt-content-reference{index="4"} |
| Actual test results | :chatgpt-content-reference{index="5"} |
| Development environment evidence | :chatgpt-content-reference{index="6"} |
| Workstation qualification guide | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

## 02. Phase II Engineering Strategy

Phase I established the infrastructure. Phase II must establish the intelligence and actual user experience.

```mermaid
flowchart LR
    A[Phase I Foundation] --> B[R051 Workstation]
    B --> C[R052 Intelligence]
    C --> D[R053 Scheduler]
    D --> E[R054 Voice]
    E --> F[R055 Chief of Staff]
    F --> G[R056 Specialists]
    G --> H[R057 Review]
    H --> I[R058 Isolation]
    I --> J[R059 Ambient Desktop]
    J --> K[R060 Private Alpha]

    style A fill:#166534,color:#fff
    style B fill:#1d4ed8,color:#fff
```

The central engineering challenge is no longer simply whether AMBIOS can execute an assignment. It is whether AMBIOS can understand, delegate and complete meaningful assignments while remaining responsive, resource-efficient and governed.

---

# 03. Target Workstation

The qualification strategy is tailored to your existing hardware and zero-cost inference requirement.

| Component | Target configuration |
|---|---|
| Operating system | Ubuntu 24.04 LTS |
| Secondary OS | Windows |
| CPU | AMD Ryzen 7 5700X |
| CPU cores | 8 |
| CPU threads | 16 |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System RAM | 16 GB DDR4 |
| Primary storage | 1 TB NVMe |
| Secondary storage | 500 GB HDD |
| External inference budget | $0 |
| Preferred inference backend | llama.cpp Vulkan |
| Speech recognition candidate | whisper.cpp |
| Speech synthesis baseline | eSpeak |
| Persistent memory | SQLite + FTS5 |

### Primary resource constraint

Your GPU has a reasonable amount of VRAM for experimenting with quantized local language models. However, your 16 GB system RAM must also accommodate the operating system, browser, IDE, AMBIOS and any other applications you are using.

AMBIOS should therefore prioritize **resource coexistence rather than maximum model size**.

---

## 04. Workstation Qualification Architecture

```mermaid
flowchart TB
    WS[Physical Workstation] --> COLLECT[Qualification Collector]

    COLLECT --> OS[OS and Kernel]
    COLLECT --> GPU[Vulkan Diagnostics]
    COLLECT --> AUDIO[Audio Devices]
    COLLECT --> SERVICE[User Service Manager]
    COLLECT --> ISO[Optional Isolation Probe]
    COLLECT --> LLM[Optional Inference Evaluation]

    OS --> REPORT[Workstation Evidence Report]
    GPU --> REPORT
    AUDIO --> REPORT
    SERVICE --> REPORT
    ISO --> REPORT
    LLM --> REPORT

    REPORT --> REVIEW[Engineering Review]
    REVIEW --> CONFIG[Qualified Runtime Configuration]
    CONFIG --> SCHED[Future Resource Scheduler]
```

The collector consolidates available diagnostic evidence into a JSON report.

It does not automatically modify the workstation, install dependencies, download models or declare the hardware qualified.

---

# 05. Workstation Qualification Coverage

| ID | Qualification requirement | R051 status |
|---|---|---|
| WS-001 | OS and kernel diagnostics | Collector implemented |
| WS-002 | Normal-user installation | Manual qualification pending |
| WS-003 | Systemd lifecycle | Partial diagnostic |
| WS-004 | AMD GPU detection | Diagnostic support |
| WS-005 | Vulkan compatibility | Diagnostic support |
| WS-006 | CPU inference baseline | Optional evaluation |
| WS-007 | GPU inference baseline | Optional evaluation |
| WS-008 | RAM and VRAM consumption | Manual measurement pending |
| WS-009 | Microphone detection | Diagnostic support |
| WS-010 | Physical audio playback | Manual qualification pending |
| WS-011 | Desktop coexistence | Manual measurement pending |
| WS-012 | Landlock and namespace qualification | Integrated probe |
| WS-013 | Background assignment demonstration | Manual qualification pending |
| WS-014 | Emergency stop | Manual qualification pending |
| WS-015 | Consolidated workstation report | Implemented |

---

# 06. Automated Qualification Collector

The new implementation is located at:

```text
qualification/workstation/qualify.py
```

### Supported execution modes

| Mode | Responsibility |
|---|---|
| Default | Environment and device diagnostics |
| `--isolation` | Execute fixed synthetic isolation fixture |
| `--authorize-synthetic-transfer` | Explicitly enable synthetic inference evaluation |
| `--port` | Select local inference endpoint |
| `--model` | Identify the configured local model |

### Default behavior

| Operation | Default |
|---|---|
| Network inference requests | Disabled |
| Model downloads | Disabled |
| Microphone recording | Disabled |
| Package installation | Disabled |
| Privilege escalation | Disabled |
| Private file scanning | Disabled |
| Isolation probe | Explicit opt-in |
| Diagnostic report | Local JSON output |

The collector reuses the existing inference and isolation qualification implementations rather than introducing duplicate runtime systems.

---

## 07. Actual Development Environment Results

The qualification collector was executed in the available development environment.

| Property | Observed result |
|---|---|
| Operating system | Linux |
| Kernel | `6.18.64` |
| Architecture | `x86_64` |
| Python | `3.13.5` |
| Logical CPUs | 5 |
| Available reported RAM | Approximately 5.81 GiB |
| Normal-user execution | No |
| Vulkan tools | Unavailable |
| GPU device interface | Unavailable |
| Physical audio devices | Unavailable |
| eSpeak | Available |
| llama-server | Unavailable |
| whisper-cli | Unavailable |
| Systemd user manager | Offline |
| Landlock | `ENOSYS` |
| Actual inference | Not executed |

### Qualification outcomes

| Diagnostic | Result |
|---|---|
| Environment collection | 🟢 PASS |
| Vulkan diagnostics | 🔴 BLOCKED |
| User service manager | 🔴 FAIL |
| Audio capture enumeration | 🔴 BLOCKED |
| Audio playback enumeration | 🔴 BLOCKED |
| Independent isolation | 🔴 BLOCKED |
| Model evaluation | ⚪ NOT RUN |

These results describe the development environment only. They do not indicate that your RX 6700 XT or Ubuntu workstation is incompatible.

---

# 08. Local Intelligence Qualification Strategy

AMBIOS should initially use one resident language model for multiple logical specialist identities.

```mermaid
flowchart TB
    HUMAN[Human Director] --> COS[Chief of Staff]

    COS --> A[Research Specialist]
    COS --> B[Engineering Specialist]
    COS --> C[Quality Reviewer]

    A --> QUEUE[Inference Queue]
    B --> QUEUE
    C --> QUEUE

    QUEUE --> SCHED[Resource Scheduler]
    SCHED --> LLM[Shared Local Language Model]

    LLM --> GPU[RX 6700 XT]
```

A workforce of ten logical specialists does not necessarily require ten separately loaded language models.

Specialists can differ through their responsibilities, instructions, capabilities, authorized context and acceptance criteria while sharing the same inference engine.

### Proposed model experiments

| Model class | Quantization | Approximate weight footprint | Priority |
|---|---|---:|---|
| 1–2B | Q4 | 0.8–1.5 GB | Fast routing experiment |
| 3–4B | Q4 | 2–3 GB | Initial baseline |
| 7–8B | Q4 | 4–6 GB | Reasoning experiment |
| 12–14B | Q4 | 7–10 GB | Conditional experiment |
| 20B+ | Q4 | 12 GB+ | Deferred |

These are approximate weight sizes, not total inference memory requirements. KV cache, context length, runtime buffers and GPU allocations require additional memory.

### Initial runtime defaults

| Parameter | Proposed value |
|---|---|
| Model size | 3–4B |
| Quantization | Q4 |
| Context window | 4,096 tokens |
| Concurrent generation | 1 |
| Resident models | 1 |
| Logical specialists | 3 initially |
| Automatic cloud fallback | Disabled |
| Provider binding | IPv4 loopback |

Specific model selection remains an R052 evaluation decision.

---

# 09. CPU vs. Vulkan Qualification

Before permanently adopting GPU inference, AMBIOS needs comparable CPU and GPU measurements.

```mermaid
flowchart LR
    MODEL[Same GGUF Model] --> CPU[CPU Inference]
    MODEL --> GPU[Vulkan Inference]

    CPU --> BENCH[Comparable Evaluation]
    GPU --> BENCH

    BENCH --> LATENCY[Latency]
    BENCH --> SPEED[Tokens per Second]
    BENCH --> MEMORY[RAM and VRAM]
    BENCH --> QUALITY[Task Accuracy]
    BENCH --> IMPACT[Desktop Impact]
```

### Proposed benchmark matrix

| Metric | CPU baseline | Vulkan baseline |
|---|---|---|
| Model loading time | Pending | Pending |
| Time to first token | Pending | Pending |
| Generation throughput | Pending | Pending |
| Total response latency | Pending | Pending |
| Peak system RAM | Pending | Pending |
| Peak VRAM | N/A | Pending |
| Intent classification accuracy | Pending | Pending |
| Evidence citation accuracy | Pending | Pending |
| Desktop responsiveness | Pending | Pending |

The collector supports the existing synthetic intent and citation evaluation. Throughput, GPU offload, peak resource consumption and time to first token still require additional measurement.

---

## 10. Workstation Coexistence Policy

Your original vision requires AMBIOS to remain useful while you are doing something else.

That means its resource policy should adapt to the human's activity.

| Human activity | Intended AMBIOS behavior |
|---|---|
| Browsing | Normal background inference |
| Writing documents | Normal background inference |
| Programming | Controlled background execution |
| Compiling software | Reduce competing workloads |
| Gaming | Defer GPU-intensive assignments |
| Rendering | Defer or pause inference where supported |
| Using ComfyUI | Avoid competing GPU allocations |
| Workstation idle | Resume eligible background work |
| Memory pressure | Defer new workloads |
| Emergency stop | Reject subsequent managed execution |

These policies are proposed for R053. They are not automatically enforced by R051.

### Future scheduling priority

| Priority | Workload |
|---|---|
| P0 | Emergency stop and governance |
| P1 | Human voice interaction |
| P2 | Conversational responses |
| P3 | Foreground assignments |
| P4 | Background specialists |
| P5 | Memory indexing |
| P6 | Maintenance and optimization |

The human workstation remains the primary environment. AMBIOS is a background participant, not the owner of all available computing resources.

---

# 11. Running R051 on Your Computer

This is the first milestone that requires evidence from your actual workstation.

## Step 1 — Download and extract

Download :chatgpt-content-reference{index="1"}.

```bash
unzip ambios-r051.zip
cd ambios-r051
```

You do not need to install AMBIOS to run the qualification collector.

## Step 2 — Run workstation qualification

```bash
python3 qualification/workstation/qualify.py \
  --isolation \
  > workstation-report.json
```

Run this as your normal Ubuntu user, without `sudo`.

## Step 3 — Review the report

```bash
python3 -m json.tool workstation-report.json
```

The generated report contains available environment, Vulkan, audio, service-manager and isolation diagnostics.

Review it before sharing because diagnostic output may include device names or local paths.

## Step 4 — Optional diagnostic dependencies

If Vulkan and audio tools are missing, you can install the relevant Ubuntu packages:

```bash
sudo apt update

sudo apt install \
  vulkan-tools \
  alsa-utils \
  python3-tk \
  espeak
```

Then repeat Step 2.

Do not disable AppArmor or weaken kernel security settings to make the isolation probe pass.

## Step 5 — Return the evidence

Upload the generated `workstation-report.json` here.

That report will allow us to make subsequent implementation decisions using actual hardware evidence rather than assumptions.

---

# 12. Optional Local Inference Evaluation

If you already have a compatible llama.cpp server and local GGUF model, you can also execute the synthetic inference evaluation.

### CPU baseline

Start your locally installed server using CPU inference:

```bash
llama-server \
  -m /path/to/model.gguf \
  -ngl 0 \
  -c 4096 \
  --host 127.0.0.1 \
  --port 8080
```

### Run evaluation

```bash
python3 qualification/workstation/qualify.py \
  --port 8080 \
  --model local \
  --authorize-synthetic-transfer \
  > cpu-inference-report.json
```

Replace `local` with the actual served model identifier.

### Vulkan baseline

After stopping the CPU server, use a Vulkan-enabled llama.cpp build:

```bash
llama-server \
  -m /path/to/model.gguf \
  -ngl 99 \
  -c 4096 \
  --host 127.0.0.1 \
  --port 8080
```

Verify GPU offloading in the server logs.

```bash
python3 qualification/workstation/qualify.py \
  --port 8080 \
  --model local \
  --authorize-synthetic-transfer \
  > vulkan-inference-report.json
```

The evaluation uses synthetic prompts rather than your personal files or conversation history.

However, loopback connectivity alone does not prove that a provider processes everything locally. Use a provider you trust and have configured yourself.

---

# 13. Actual Automated Test Results

Six new automated tests were executed successfully.

```text
test_actual_process ... ok
test_default .......... ok
test_invalid .......... ok
test_opt_in ........... ok
test_output_limit ..... ok
test_timeout .......... ok

----------------------------------------------------------------------
Ran 6 tests in 3.519s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| WS-T001 | Actual subprocess success and failure reporting | PASS |
| WS-T002 | Inference and isolation disabled by default | PASS |
| WS-T003 | Invalid inference configuration rejected | PASS |
| WS-T004 | Explicit inference and isolation opt-in | PASS |
| WS-T005 | Diagnostic report output truncation | PASS |
| WS-T006 | Subprocess timeout handling | PASS |
| **Total** | | **6/6 PASS** |

### Evidence boundaries

| Component | Test method |
|---|---|
| Subprocess execution | Actual execution |
| Timeout handling | Actual execution |
| Output truncation | Actual execution |
| Optional inference routing | Mocked |
| Optional isolation routing | Mocked |
| Development diagnostics | Actual execution |
| Physical workstation | Not tested |
| Actual language model | Not tested |
| Full project regression | Not rerun |

---

## 14. Updated Repository Structure

```text
ambios-r051/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
│   ├── launch.py
│   ├── install.py
│   └── test_launch.py
│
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
│   ├── inference/
│   │
│   └── workstation/                 # NEW
│       ├── qualify.py
│       ├── test_qualify.py
│       ├── results.txt
│       ├── development-environment.json
│       └── README.md
│
├── experiments/
└── docs/
```

The canonical daemon and workforce execution implementation remain unchanged.

---

# 15. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Python standard library collector | Avoid additional dependencies |
| JSON evidence format | Machine-readable and reusable |
| Explicit inference opt-in | Prevent unintended information transfer |
| Synthetic evaluation prompts | Avoid exposing personal information |
| Vulkan-first strategy | Candidate backend for your AMD GPU |
| CPU comparison | Establish a reference baseline |
| Report output limit | 32 KiB per command |
| Subprocess timeout | Implemented for direct subprocesses |
| Temporary storage consumption | Not hard bounded |
| Descendant process cleanup | Not independently qualified |
| Automatic hardware qualification | Not implemented |
| Resource performance measurement | Still requires actual workstation evidence |
| Installer version path | Updated to R051, not installation-tested |
| Existing R050 upgrades | Not supported |
| Independent isolation | Still blocked in development environment |
| Full regression | Not rerun |
| GitHub repository changes | None |

I selected the collector format, subprocess limits, optional diagnostic modes and proposed model-size progression without requesting individual approval.

**The principal blocker is access to the physical workstation.** I cannot independently measure your GPU, microphone, desktop responsiveness or actual inference performance from this conversation.

R051 is therefore an implemented qualification toolkit, not a completed physical workstation qualification.

---

# Next Phase — AMB-R052
## Local Intelligence Runtime & Model Evaluation

The next engineering milestone introduces a more systematic intelligence evaluation layer.

| ID | Planned deliverable |
|---|---|
| INT-001 | Local model candidate registry |
| INT-002 | Model capability classification |
| INT-003 | Provider compatibility matrix |
| INT-004 | Structured output evaluation |
| INT-005 | English intent classification |
| INT-006 | Filipino intent classification |
| INT-007 | Taglish intent classification |
| INT-008 | Objective decomposition evaluation |
| INT-009 | Evidence grounding evaluation |
| INT-010 | Prompt-injection resistance evaluation |
| INT-011 | Inference latency measurements |
| INT-012 | Token throughput measurements |
| INT-013 | Model selection scorecard |
| INT-014 | Provider failure handling |
| INT-015 | Qualified intelligence configuration |

### Intended intelligence hierarchy

```mermaid
flowchart TB
    INPUT[Human Voice or Text] --> ROUTER[Intelligence Router]

    ROUTER --> I0[Deterministic Operations]
    ROUTER --> I1[Intent Classification]
    ROUTER --> I2[Conversational Intelligence]
    ROUTER --> I3[Operational Planning]
    ROUTER --> I4[Specialist Reasoning]
    ROUTER --> I5[Quality Review]

    I1 --> MODEL[Qualified Local Model]
    I2 --> MODEL
    I3 --> MODEL
    I4 --> MODEL
    I5 --> MODEL
```

The goal is not simply to connect a language model to AMBIOS. It is to determine which intelligence capabilities can be performed reliably within your workstation's resource constraints.

---

## Phase II Progress

| Release | Milestone | Status |
|---|---|---|
| R051 | Workstation qualification | 🟡 Toolkit ready; evidence pending |
| R052 | Local intelligence runtime | 🔵 Next |
| R053 | Resource scheduler | ⚪ Planned |
| R054 | Voice intelligence | ⚪ Planned |
| R055 | Intelligent Chief of Staff | ⚪ Planned |
| R056 | Context-aware specia
