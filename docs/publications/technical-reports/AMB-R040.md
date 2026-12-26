---
source_id: "AMB-R040"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-034-bbb21f15-3e62-4c73-abff-f508a86db706.md"
release_id: "R040"
---

# AMBIOS AI — AMB-R040
## Consolidated Regression & Implementation Baseline

| Metadata | Status |
|---|---|
| Release ID | `AMB-R040` |
| Previous implementation | R034 — Foundation v0.21 |
| Current phase | Implementation recovery |
| Source recovery | ✅ Completed |
| Consolidated regression | ✅ Completed |
| Test modules | **21/21 passed** |
| Fresh automated tests | **141/141 passed** |
| Initial regression errors | 1 — resolved |
| Release archive | ✅ Integrity checked |
| Evidence level | E3 — Executed prototype |
| External API expenditure | $0 |
| Production qualification | Pending |

Unlike R035–R038, this phase includes actual execution, fresh automated test evidence and a newly packaged release.

---

## 01. Updated Project Package

### :chatgpt-content-reference{index="0"}

This package contains the recovered implementation, historical experiments, canonical application, consolidated regression runner and newly generated execution evidence.

| Deliverable | File |
|---|---|
| Complete implementation | :chatgpt-content-reference{index="1"} |
| Regression runner | :chatgpt-content-reference{index="2"} |
| Consolidated test results | :chatgpt-content-reference{index="3"} |
| Execution output | :chatgpt-content-reference{index="4"} |
| Initial regression results | :chatgpt-content-reference{index="5"} |
| Initial desktop failure | :chatgpt-content-reference{index="6"} |
| Environment diagnostics | :chatgpt-content-reference{index="7"} |
| Qualification documentation | :chatgpt-content-reference{index="8"} |
| Project roadmap | :chatgpt-content-reference{index="9"} |
| Security boundaries | :chatgpt-content-reference{index="10"} |

---

## 02. Actual Consolidated Regression Results

For the first time in this development sequence, the recovered test modules have been executed through one consolidated regression runner.

| Experiment | Subsystem | Tests | Result |
|---|---|---:|---|
| FE-002 | Desktop interface | 5 | PASS |
| FE-003 | Native agent harness | 10 | PASS |
| FE-004 | Initial durable kernel | 5 | PASS |
| FE-004 v2 | Durable task kernel | 10 | PASS |
| FE-005 | Governance kernel | 13 | PASS |
| FE-005 v2 | IPC control | 7 | PASS |
| FE-005 v3 | Execution supervisor | 8 | PASS |
| FE-005 v4 | Unified controller | 6 | PASS |
| FE-006 | Voice interaction prototype | 9 | PASS |
| FE-008 | Workforce coordination | 10 | PASS |
| FE-012 | Intelligence provider | 7 | PASS |
| FE-017 | Capability gateway | 8 | PASS |
| FE-017 | Worker qualification | 4 | PASS |
| FE-017 | Responsive execution | 3 | PASS |
| FE-017 | Sealed evidence | 6 | PASS |
| FE-017 | Repository inspection | 11 | PASS |
| FE-017 | Integrated runtime | 4 | PASS |
| Core | Canonical daemon | 3 | PASS |
| Core | Interactive client | 3 | PASS |
| Core | Conversational gateway | 7 | PASS |
| Core | Intelligence integration | 2 | PASS |
| **Total** | **21 modules** | **141** | **PASS** |

These are freshly executed tests, not accumulated historical results.

### Regression outcome

| Metric | Initial run | Final run |
|---|---:|---:|
| Test modules executed | 21 | 21 |
| Tests executed | 141 | 141 |
| Passing tests | 140 | 141 |
| Errors | 1 | 0 |
| Timed-out modules | 0 | 0 |
| Passing modules | 20 | 21 |
| Pass rate | 99.29% | **100%** |

The result establishes a reproducible experimental baseline. It does not establish complete product functionality or production security.

---

## 03. Defect Investigation

### DEF-001 — Desktop display initialization failure

During the initial regression, the desktop test encountered the following error:

```text
ERROR: test_gui (test_desktop.Tests.test_gui)

_tkinter.TclError:
couldn't connect to display ":0"

Ran 5 tests

FAILED (errors=1)
```

### Root cause

The test attempted to initialize a graphical interface against an unavailable display in the execution environment.

| Investigation | Finding |
|---|---|
| Affected subsystem | FE-002 desktop prototype |
| Failure location | Tkinter initialization |
| Available physical display | Not accessible |
| Virtual display infrastructure | Xvfb available |
| Runtime logic defect demonstrated | No |
| Classification | Test environment configuration |

### Resolution

The consolidated runner now uses `xvfb-run` for the desktop test module when available.

```python
cmd = [
    sys.executable,
    "-m",
    "unittest",
    "-v",
    path.stem,
]

if path.stem == "test_desktop" and shutil.which("xvfb-run"):
    cmd = ["xvfb-run", "-a"] + cmd
```

The entire regression was then executed again.

```text
Desktop module:
Ran 5 tests
OK

Consolidated result:
21/21 modules passed
141/141 tests passed
```

The original failure evidence remains preserved inside the release.

**No canonical runtime source changes were necessary to resolve this particular failure.**

---

## 04. Consolidated Qualification Infrastructure

The new regression runner provides a common entry point for testing the recovered project.

```mermaid
flowchart TD
    START[Regression Runner]
    DISCOVER[Discover Test Modules]
    QUEUE[Test Execution Queue]
    POOL[Four Concurrent Test Processes]

    START --> DISCOVER
    DISCOVER --> QUEUE
    QUEUE --> POOL

    POOL --> CORE[Canonical Runtime Tests]
    POOL --> EXP[Historical Experiments]
    POOL --> GUI[Virtual Display Tests]

    CORE --> COLLECT[Collect Results]
    EXP --> COLLECT
    GUI --> COLLECT

    COLLECT --> LOGS[Individual Execution Logs]
    COLLECT --> JSON[Structured Results]
    COLLECT --> STATUS{All Modules Passed?}

    STATUS -->|Yes| PASS[Successful Regression]
    STATUS -->|No| FAIL[Nonzero Exit Status]
```

| Runner capability | Implementation |
|---|---|
| Automatic test discovery | Implemented |
| Separate test processes | Implemented |
| Concurrent test execution | Four suites |
| Per-module timeout | 90 seconds |
| Timeout termination | Process-group termination |
| Virtual desktop support | Xvfb |
| Individual execution logs | Implemented |
| Structured JSON results | Implemented |
| Failure exit status | Implemented |
| Initial failure preservation | Included |
| Independent security sandbox | Not implemented |

The runner uses Python's standard library and existing environment utilities. No new Python packages were installed.

---

## 05. Canonical Application Qualification

The canonical application received particular attention because it will become the foundation for subsequent voice, desktop and workforce integrations.

| Canonical module | Tests | Result |
|---|---:|---|
| `test_ambiosd.py` | 3 | PASS |
| `test_client.py` | 3 | PASS |
| `test_conversation.py` | 7 | PASS |
| `test_intelligence.py` | 2 | PASS |
| **Total** | **15** | **PASS** |

### Verified experimental capabilities

| Capability | Fresh evidence |
|---|---|
| Canonical daemon startup | PASS |
| Actual local IPC | PASS |
| Governed repository submission | PASS |
| Managed worker execution | PASS |
| Sealed evidence acquisition | PASS |
| Evidence stability after source modification | PASS |
| Cancellation during verification | PASS |
| Durable artifact retrieval | PASS |
| Conversational intent validation | PASS |
| Rejection of model-generated permissions | PASS |
| Explicit delegation confirmation | PASS |
| Client lifecycle independence | PASS |
| Local HTTP intelligence transport | PASS |
| Provider failure handling | PASS |
| Session-level notification deduplication | PASS |

Actual language model reasoning remains unqualified. The intelligence tests use controlled provider responses.

---

## 06. Updated Repository Structure

```text
ambios-r040/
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
│       ├── intelligence.py
│       ├── test_ambiosd.py
│       ├── test_client.py
│       ├── test_conversation.py
│       └── test_intelligence.py
│
├── qualification/                    # NEW
│   ├── regression.py
│   ├── README.md
│   ├── environment.txt
│   ├── results.json
│   ├── run.txt
│   ├── initial-results.json
│   ├── initial-run.txt
│   ├── initial-desktop.txt
│   └── logs/
│       └── ...                       # 21 module logs
│
├── experiments/
│   ├── FE-001/
│   ├── FE-002/
│   ├── FE-003/
│   └── ...
│
└── docs/
```

Previous experiments remain preserved rather than being prematurely removed or rewritten.

---

## 07. Reproducing the Regression

After extracting the R040 archive on your workstation:

```bash
cd ambios-r040

python3 qualification/regression.py
```

The runner automatically discovers the test modules and generates the execution evidence.

### Inspect the results

```bash
cat qualification/results.json
```

### Run only the canonical conversation tests

```bash
python3 -m unittest discover \
    -s services/core \
    -p test_conversation.py \
    -v
```

### Start the canonical runtime

```bash
python3 services/core/ambiosd.py \
    serve /tmp/ambios-r040-private
```

### Start the interactive client

From another terminal:

```bash
python3 services/core/ambiosctl.py \
    /tmp/ambios-r040-private
```

The deterministic application can be exercised without downloading a language model.

---

## 08. Actual Environment Diagnostics

The following results were obtained from the current execution environment, **not your physical workstation**.

| Component | Availability |
|---|---|
| Operating system | Linux x86_64 |
| Python | 3.13.5 |
| Xvfb | Available |
| Bubblewrap | Unavailable |
| llama-server | Unavailable |
| Ollama | Unavailable |
| whisper-cli | Unavailable |
| pw-record | Unavailable |
| `/dev/dri` | Unavailable |

These findings explain why physical voice, GPU acceleration, actual local inference and independent sandbox qualification cannot yet be completed in this environment.

However, their adapters, validation logic and controlled integration tests can still be developed.

---

## 09. Implementation Recovery Dashboard

| Work package | Status |
|---|---|
| WP-001 — Repository recovery | 🟢 Completed |
| Consolidated regression | 🟢 141/141 passed |
| WP-002 — Runtime consolidation | 🟡 Existing canonical runtime tested |
| WP-003 — Workstation and inference qualification | 🔵 Next |
| WP-004 — Physical audio | ⚪ Pending |
| WP-005 — Speech recognition | ⚪ Pending |
| WP-006 — Ambient desktop HUD | ⚪ Pending |
| WP-007 — Specialist registry | ⚪ Pending |
| WP-008 — Delegation router | ⚪ Pending |
| WP-009 — Researcher and reviewer orchestration | ⚪ Pending |
| WP-010 — Memory kernel | ⚪ Pending |
| WP-011 — Governed retrieval | ⚪ Pending |
| WP-012 — Context Broker | ⚪ Pending |
| WP-013 — Independent isolation | 🔴 Environment blocked |
| WP-014 — Integrated MVP | ⚪ Pending |
| WP-015 — Workstation benchmark | ⚪ Pending |
| WP-016 — Linux packaging | ⚪ Pending |
| WP-017 — Private alpha | ⚪ Pending |
| WP-018 — External runtimes and WebMCP | ⚪ Pending |

---

## 10. Release Quality Gates

| Gate | Requirement | R040 status |
|---|---|---|
| QG-001 | Source archive integrity | PASS |
| QG-002 | Canonical imports and startup | PASS |
| QG-003 | Consolidated regression | PASS |
| QG-004 | Actual model inference | Pending |
| QG-005 | Physical audio interaction | Pending |
| QG-006 | Integrated ambient desktop | Pending |
| QG-007 | Dynamic specialist coordination | Pending |
| QG-008 | Memory isolation | Pending |
| QG-009 | Independent execution isolation | Blocked |
| QG-010 | Complete MVP scenario | Pending |
| QG-011 | Workstation resource benchmark | Pending |
| QG-012 | Sustained operation | Pending |

Passing the first three gates provides a reliable starting point for implementation. It does not justify a private alpha designation yet.

---

## 11. Engineering Decisions & Limitations

| Decision or limitation | Explanation |
|---|---|
| Four concurrent test suites | Selected to reduce regression execution time |
| 90-second module timeout | Provisional protection against hanging tests |
| Xvfb desktop qualification | Enables graphical tests without a physical display |
| Preserve historical experiments | Maintains implementation evidence |
| Preserve initial failures | Prevents successful reruns from obscuring defects |
| Runtime source unchanged | No runtime hardening changes were necessary for the observed failure |
| Runner is not a sandbox | Executes trusted project tests |
| Descendant process cleanup | Not independently guaranteed |
| Regression logs overwritten on rerun | Initial failure evidence is separately preserved |
| Physical hardware unavailable | Workstation qualification remains necessary |
| R035–R038 | Still specifications awaiting implementation |

I selected the regression concurrency, timeout and virtual-display strategy without requesting individual approval. No GitHub repository was modified, and no external inference requests were made.

---

# Next Phase — AMB-R041
## Workstation Diagnostics & Actual Intelligence Qualification

Now that the existing software baseline passes its consolidated regression, the next priority is connecting AMBIOS to actual intelligence.

```mermaid
flowchart LR
    BASE[R040 Qualified Test Baseline]
    DIAG[Workstation Diagnostics]
    DISCOVER[Provider Discovery]
    CPU[CPU Inference Baseline]
    GPU[Vulkan Qualification]
    EVAL[Model Evaluation]
    AIG[Intelligence Gateway]
    CIG[Conversational Gateway]
    WORKFORCE[Specialist Workforce]

    BASE --> DIAG
    DIAG --> DISCOVER
    DISCOVER --> CPU
    CPU --> GPU
    GPU --> EVAL
    EVAL --> AIG
    AIG --> CIG
    AIG --> WORKFORCE
```

### Planned implementation deliverables

| Component | Objective | Priority |
|---|---|---|
| Workstation diagnostic utility | Detect CPU, GPU, memory and audio infrastructure | P0 |
| Provider discovery | Identify installed inference engines | P0 |
| Provider health checks | Verify endpoint availability | P0 |
| Model capability registry | Record supported model characteristics | P0 |
| Inference qualification harness | Execute reproducible model evaluations | P0 |
| Structured intent evaluation | Measure conversational routing accuracy | P0 |
| Evidence-grounding evaluation | Measure unsupported claims | P0 |
| Inference latency benchmark | Measure response time and throughput | P0 |
| AMD Vulkan setup guide | Prepare RX 6700 XT qualification | P0 |
| Resource monitoring | Measure RAM and GPU consumption where available | P1 |
| Shared inference scheduling | Prepare conversation and workforce coexistence | P1 |

### Initial workstation qualification targets

For your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM and 16 GB RAM:

| Configuration | Purpose |
|---|---|
| Quantized 3–4B model | Lightweight baseline |
| Quantized 7–8B model | Balanced intelligence candidate |
| Quantized 9–14B model | Conditional quality evaluation |
| CPU inference | Compatibility baseline |
| Vulkan inference | AMD acceleration candidate |
| Single resident model | Shared workforce intelligence |
| Zero external API budget | Default qualification policy |

These remain candidates until measured.

---

## Revised Implementation Sequence

```mermaid
flowchart LR
    R40[R040 Regression] --> R41[R041 Intelligence]
    R41 --> R42[R042 Voice]
    R42 --> R43[R043 Desktop]
    R43 --> R44[R044 Specialists]
    R44 --> R45[R045 Workforce]
    R45 --> R46[R046 Memory]
    R46 --> R47[R047 Context]
    R47 --> R48[R048 Isolation]
    R48 --> R49[R049 Integrated MVP]
    R49 --> R50[R050 Packaging]

    style R40 fill:#166534,color:#fff
    style R41 fill:#1d4ed8,color:#fff
```

**Current achievement:** AMBIOS has a newly packaged, reproducible implementation baseline supported by 141 freshly passing automated tests across 21 test modules.

**Next objective:** Replace simulated intelligence with qualified model integration, while retaining deterministic governance and the existing independent operational lifecycle.
