---
source_id: "AMB-R034"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-040-bbb21d8f-a569-460c-b906-49d2106e3d9a.md"
release_id: "R034"
---

# AMBIOS AI — AMB-R034
## Interactive Client & End-to-End Human Experience

| Metadata | Status |
|---|---|
| Research ID | `AMB-R034` |
| Project version | Foundation v0.21 |
| Previous phase | Conversational Intelligence |
| Current phase | Interactive Application |
| Primary experiments | FE-002 / FE-007 / FE-017 |
| New automated tests | **3/3 passed** |
| Interactive AMBIOS client | Implemented |
| Conversation HTTP integration | Tested |
| Actual daemon IPC | Tested |
| Independent client and assignment lifecycles | Tested |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release introduces the first interactive terminal application connecting the conversational gateway, human authorization interface and canonical background execution runtime.

| Deliverable | File |
|---|---|
| Interactive AMBIOS client | :chatgpt-content-reference{index="1"} |
| End-to-end integration tests | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Client documentation | :chatgpt-content-reference{index="4"} |
| Canonical daemon | :chatgpt-content-reference{index="5"} |
| Project README | :chatgpt-content-reference{index="6"} |
| Updated roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

The ZIP archive passed its integrity check. Previous experimental implementations remain preserved.

---

## 02. Architectural Significance

Until R033, AMBIOS primarily consisted of infrastructure components that developers could interact with programmatically.

R034 introduces a human-facing application that connects those components into a usable workflow.

The most important achievement is not the terminal interface itself. It is demonstrating that the human-facing application does not need to remain open for the workforce to continue operating.

```mermaid
flowchart LR
    A[Human Instruction] --> B[Interactive Client]
    B --> C[Conversation Gateway]
    C --> D[Assignment Proposal]
    D --> E[Human Authorization]
    E --> F[Canonical Daemon]
    F --> G[Background Execution]
    G --> H[Verification]
    H --> I[(Durable Artifact)]

    B -. Client exits .-> J[Conversation Closed]
    G --> K[Execution Continues]
```

This is a foundational requirement for the ambient AMBIOS experience.

---

## 03. Implementation Progress

| Capability | R033 | R034 |
|---|---|---|
| Conversational adapter | Unit tested | HTTP fixture tested |
| Human-facing interface | Pending | Interactive CLI |
| Assignment proposals | Unit tested | Integrated |
| Contract confirmation | Programmatic | Interactive |
| Canonical daemon connection | Mocked | Actual IPC tested |
| Independent client lifecycle | Architectural | Tested |
| Background task monitoring | Pending | Implemented |
| Completion notifications | Session polling | Background polling |
| Artifact retrieval | Manual IPC | Interactive command |
| Cancellation | Programmatic | Interactive confirmation |
| Provider failure handling | Partial | Tested |
| Model-independent operation | Partial | Manual delegation available |
| Actual model reasoning | Pending | Pending |
| Physical microphone | Pending | Pending |

---

## 04. AMBIOS Application Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph CLIENT[AMBIOS Interactive Client]
        INPUT[Input Interface]
        CIG[Conversation Gateway]
        AUTH[Contract Confirmation]
        MONITOR[Background Monitor]
        OUTPUT[Response and Notifications]
    end

    HUMAN --> INPUT
    INPUT --> CIG
    CIG --> MODEL[Optional Local Model]
    CIG --> AUTH
    AUTH --> IPC

    subgraph DAEMON[Canonical AMBIOS Daemon]
        IPC[Local IPC]
        GOV[Capability Gateway]
        DTK[Durable Task Kernel]
        SUP[Execution Supervisor]
    end

    IPC --> GOV
    IPC --> DTK
    GOV --> SUP

    subgraph WORKFORCE[Managed Execution]
        CAPTURE[Evidence Acquisition]
        RESEARCH[Research Worker]
        VERIFY[Verification Worker]
    end

    SUP --> CAPTURE
    CAPTURE --> RESEARCH
    RESEARCH --> VERIFY
    VERIFY --> DTK

    DTK --> STORE[(SQLite)]
    DTK --> MONITOR
    MONITOR --> OUTPUT
    OUTPUT --> HUMAN
```

The interactive client does not directly own worker processes, repository execution or durable assignment state.

Those responsibilities remain with the canonical daemon.

---

# 05. Interactive AMBIOS Client

The new application entry point is:

```text
services/core/ambiosctl.py
```

### Supported commands

| Command | Responsibility | Model required? |
|---|---|---:|
| `status` | Retrieve canonical assignment state | No |
| `/inspect` | Manually prepare repository investigation | No |
| `/artifact ID` | Retrieve accepted deliverable | No |
| `/cancel ID` | Request assignment cancellation | No |
| `/quit` | Close interactive client | No |
| Natural-language input | Conversation and intent proposals | Yes |

This design ensures that the operational runtime remains usable even when no inference engine is installed.

### Operating modes

| Mode | Description |
|---|---|
| Deterministic | Manual delegation, status, cancellation and artifacts |
| Intelligence-enabled | Natural-language interaction through an authorized endpoint |
| Background | Daemon continues assignments independently of the client |

---

## 06. Human Authorization Interface

AMBIOS now displays the proposed objective and resource contract before submitting an assignment.

### Illustrative interaction

```text
AMBIOS> /inspect

Objective:
Investigate the architecture of my project.

Absolute repository root:
/home/user/projects/example

File paths (JSON array):
["README.md", "src/main.py"]
```

AMBIOS presents the proposed contract:

```json
{
  "objective": "Investigate the architecture of my project.",
  "contract": {
    "version": 1,
    "capability": "repository.inspect",
    "root": "/home/user/projects/example",
    "files": [
      "README.md",
      "src/main.py"
    ],
    "authorize_read": true,
    "transfer": "none"
  }
}
```

The user must explicitly confirm:

```text
Authorize exactly this contract? type YES:
```

Only after confirmation does the client submit the assignment to the daemon.

| Authorization property | Implementation |
|---|---|
| Display proposed objective | Implemented |
| Display repository scope | Implemented |
| Display authorized files | Implemented |
| Display transfer policy | Implemented |
| Explicit confirmation | Implemented |
| Decline authorization | Tested |
| Daemon-side contract validation | Retained |
| Hardware-backed human authentication | Pending |

The terminal confirmation is not equivalent to authenticated human presence.

---

## 07. Independent Operational Lifecycle

This is the most significant integration test in R034.

### Actual tested workflow

```mermaid
sequenceDiagram
    participant H as Human Input Fixture
    participant C as Interactive Client
    participant M as HTTP Model Fixture
    participant D as Actual Daemon
    participant W as Managed Workers
    participant S as Artifact Store

    H->>C: Investigate
    C->>M: Interpret instruction
    M-->>C: Delegation proposal

    H->>C: Select repository and files
    H->>C: Confirm contract

    C->>D: Submit assignment
    D-->>C: Assignment identifier

    H->>C: /quit
    Note over C: Client loop exits

    D->>W: Continue assignment
    W->>W: Capture and inspect evidence
    W->>W: Verify findings
    W->>S: Persist accepted artifact

    Note over D,S: Operational runtime remains available
```

### Actual results

| Requirement | Result |
|---|---|
| Launch canonical daemon subprocess | PASS |
| Establish actual Unix socket connection | PASS |
| Send conversation request over HTTP | PASS |
| Receive structured delegation proposal | PASS |
| Explicitly authorize source contract | PASS |
| Persist assignment | PASS |
| Exit interactive client loop | PASS |
| Continue daemon execution | PASS |
| Retrieve completed artifact | PASS |
| Daemon remains running | PASS |

The test executed the interactive client loop using injected input rather than a physical terminal session. The daemon and HTTP fixture were actual running processes/services.

This establishes the core lifecycle separation without claiming that the complete desktop or voice experience is already qualified.

---

# 08. Background Monitoring

The interactive client introduces a separate monitoring thread.

```mermaid
flowchart TB
    subgraph CLIENT[Interactive Client]
        INPUT[Input and Conversation Thread]
        MONITOR[Background Monitoring Thread]
    end

    INPUT --> IPC[Canonical IPC]
    MONITOR --> IPC

    IPC --> DAEMON[AMBIOS Daemon]
    DAEMON --> TASKS[(Assignment State)]

    TASKS --> MONITOR
    MONITOR --> TERMINAL{Terminal State?}

    TERMINAL -->|Completed| SUCCESS[Completion Notification]
    TERMINAL -->|Failed| FAILURE[Failure Notification]
    TERMINAL -->|Cancelled| CANCEL[Cancellation Notification]
    TERMINAL -->|Running| WAIT[Continue Monitoring]
```

| Monitoring property | Configuration |
|---|---|
| Default polling interval | 1 second |
| Monitoring execution | Separate thread |
| Authoritative data source | Canonical daemon |
| Duplicate suppression | Per client session |
| Persistent notification delivery | Not implemented |
| Desktop notification | Not implemented |
| Spoken notification | Not implemented |

The monitor operates independently of terminal input and synchronous conversation generation.

However, notification timing and delivery during actual blocked terminal input were not separately tested.

---

## 09. Attention-Aware Communication

The background monitor represents the initial implementation of the AMBIOS Attention Gateway.

The eventual objective is to inform the human only when attention is useful or necessary.

| Priority | Event | Target experience |
|---|---|---|
| P0 | Security incident | Immediate interruption |
| P1 | Authorization required | Actionable confirmation |
| P2 | Assignment completed or failed | Notification |
| P3 | Routine progress | Passive HUD indicator |
| P4 | Diagnostic activity | Background history |

R034 implements basic terminal-state notifications corresponding to P2.

The priority system itself remains planned.

### Current notification representation

```json
{
  "notification": "TASK_ID",
  "state": "completed"
}
```

The future desktop and voice interfaces should consume equivalent canonical events rather than invent their own assignment state.

---

## 10. Provider Failure Handling

A model-provider failure should not make AMBIOS operationally unusable.

```mermaid
flowchart TD
    INPUT[Human Instruction]
    MODEL{Model Available?}

    INPUT --> MODEL

    MODEL -->|Yes| INTENT[Structured Intent]
    MODEL -->|No| ERROR[Report Provider Error]

    ERROR --> AVAILABLE[Deterministic Controls Remain Available]

    AVAILABLE --> STATUS[Status]
    AVAILABLE --> INSPECT[Manual Delegation]
    AVAILABLE --> CANCEL[Cancellation]
    AVAILABLE --> ARTIFACT[Artifact Retrieval]
```

### Tested failure scenario

| Event | Result |
|---|---|
| Conversation provider raises exception | PASS |
| Client reports error | PASS |
| Subsequent status command remains available | PASS |
| Client exits normally | PASS |

This test uses an injected provider failure and mocked runtime interface.

A real inference-server outage during an active daemon assignment remains to be tested.

---

# 11. Running AMBIOS

The R034 package can be exercised without downloading a language model.

### Terminal 1 — Start the daemon

```bash
cd ambios-r034

python3 services/core/ambiosd.py \
    serve /tmp/ambios-r034-private
```

### Terminal 2 — Start the interactive client

```bash
python3 services/core/ambiosctl.py \
    /tmp/ambios-r034-private
```

Use a fresh private runtime directory.

### Prepare an investigation

```text
AMBIOS> /inspect
```

Enter your objective, absolute repository path and authorized file list.

### Retrieve assignment status

```text
AMBIOS> status
```

### Retrieve an artifact

```text
AMBIOS> /artifact TASK_ID
```

### Cancel an assignment

```text
AMBIOS> /cancel TASK_ID
```

Cancellation requires explicit confirmation.

### Close the client

```text
AMBIOS> /quit
```

The daemon remains independent of the client.

---

## 12. Optional Intelligence-Enabled Mode

If you already have a compatible local inference engine and model installed, the interactive client can use the conversational gateway.

### Start a compatible inference server

Illustrative llama.cpp configuration:

```bash
llama-server \
    -m /path/to/model.gguf \
    --host 127.0.0.1 \
    --port 8080
```

### Start AMBIOS with conversational intelligence

```bash
python3 services/core/ambiosctl.py \
    /tmp/ambios-r034-private \
    --port 8080 \
    --model YOUR_MODEL_ID \
    --authorize-text-transfer
```

The authorization flag explicitly permits transmitting conversational input to the selected loopback endpoint.

The interactive client's repository contracts still use:

```json
"transfer": "none"
```

Consequently, conversational inference does not automatically authorize sending repository contents to a model.

| Data category | Conversational mode |
|---|---|
| Human conversational input | Explicitly authorized |
| Repository contents | Not automatically transferred |
| Host credentials | Not intentionally included |
| Conversation history | Not automatically attached |
| Cloud fallback | Disabled |
| Model tool execution | Disabled |

Only connect to an inference server you trust. A loopback server could itself forward information externally.

---

# 13. Actual Automated Test Results

```text
test_decline ... ok
test_http_daemon_client_exit ... ok
test_provider_failure_status ... ok

----------------------------------------------------------------------
Ran 3 tests in 13.655s

OK
```

| Test | Verification | Result |
|---|---|---|
| `test_decline` | Declined authorization does not submit assignment | PASS |
| `test_http_daemon_client_exit` | HTTP conversation, actual daemon IPC and assignment completion after client loop exits | PASS |
| `test_provider_failure_status` | Provider failure does not prevent subsequent status requests | PASS |
| **Total** | | **3/3** |

:chatgpt-content-reference{index="9"}

### Evidence classification

| Qualification | Status |
|---|---|
| Actual HTTP transport | Executed |
| Actual daemon subprocess | Executed |
| Actual Unix socket IPC | Executed |
| Actual repository evidence acquisition | Executed |
| Actual managed workers | Executed |
| Actual durable artifact retrieval | Executed |
| Interactive client loop | Executed with injected input |
| Physical terminal interaction | Not tested |
| Actual language model inference | Not tested |
| Physical microphone interaction | Not tested |
| Full historical regression | Not executed |

The 13.655-second duration represents the complete test suite, not conversational latency.

### Reproduce the tests

```bash
python3 -m unittest discover \
    -s services/core \
    -p test_client.py \
    -v
```

---

## 14. Updated Repository Structure

```text
ambios-r034/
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
│       ├── intelligence.py
│       ├── conversation.py
│       │
│       ├── test_ambiosd.py
│       ├── test_intelligence.py
│       ├── test_conversation.py
│       ├── test_client.py
│       │
│       ├── client-results.txt
│       ├── CLIENT.md
│       ├── CONVERSATION.md
│       ├── INTELLIGENCE.md
│       └── README.md
│
├── experiments/
└── docs/
```

The canonical runtime now has two application entry points.

| Application | Responsibility |
|---|---|
| `ambiosd` | Persistent operational runtime |
| `ambiosctl` | Human-facing interactive client |

This establishes an interface boundary that the future desktop HUD and voice application can reuse.

---

## 15. Cumulative Experimental Evidence

| Release | Experiment | Historical passing tests |
|---|---|---:|
| R014 | Initial Durable Kernel | 5 |
| R015 | Durable Kernel v2 | 10 |
| R016 | Governance Kernel | 13 |
| R017 | Local IPC | 7 |
| R018 | Execution Supervisor | 8 |
| R019 | Unified Controller | 6 |
| R020 | Native Intelligence | 10 |
| R021 | Workforce Coordination | 10 |
| R022 | Desktop Presence | 5 |
| R023 | Voice Interaction | 9 |
| R024 | Integrated Runtime | 4 |
| R025 | Intelligence Provider | 7 |
| R026 | Repository Intelligence | 11 |
| R027 | Capability Governance | 8 |
| R028 | Responsive Execution | 3 |
| R029 | Separate Verification | 4 |
| R030 | Sealed Evidence | 6 |
| R031 | Canonical Runtime | 3 |
| R032 | Intelligence Activation | 2 |
| R033 | Conversational Intelligence | 7 |
| R034 | Interactive Client | 3 |
| **Historical total** | | **141** |

This is a historical count of passing experimental test cases, not a fresh unified regression result.

---

## 16. Product Readiness Dashboard

| Product capability | Current status |
|---|---|
| Durable background assignments | 🟢 Experimental implementation |
| Capability contracts | 🟢 Experimental implementation |
| Managed execution | 🟢 Tested |
| Sealed evidence | 🟢 Integrated |
| Deterministic verification | 🟢 Integrated |
| Canonical daemon | 🟢 Tested |
| Conversational intent routing | 🟢 Tested with fixtures |
| Interactive client | 🟢 Implemented |
| Human authorization interface | 🟢 Tested |
| Independent conversation lifecycle | 🟢 Integration tested |
| Background notifications | 🟡 Implemented, partial qualification |
| Actual model reasoning | 🟡 Awaiting environment |
| Chief of Staff | 🟡 Initial delegation boundary |
| Dynamic specialist orchestration | ⚪ Pending |
| Semantic reviewer | ⚪ Pending |
| Physical voice interaction | ⚪ Pending |
| Floating desktop HUD | ⚪ Pending |
| Independent OS isolation | 🔴 Blocked |
| Mobile companion | ⚪ Deferred |
| WebMCP integration | ⚪ Pending |
| Private alpha | ⚪ Pending |

---

## 17. Limitations, Blockers & Provisional Decisions

| Limitation | Required resolution |
|---|---|
| HTTP fixture instead of actual model | Real inference qualification |
| Client tested through injected input | Physical terminal usability testing |
| Notification polling includes historical tasks | Event cursor and subscription filtering |
| Notification state is session-local | Durable notification outbox |
| Background output may interrupt terminal input | Dedicated presentation layer |
| No explicit proposal retry interface | Recoverable authorization workflow |
| No hard conversation inference deadline | Managed inference supervision |
| No authenticated human presence | Stronger approval mechanism |
| Repository inference disabled in interactive client | Explicit transfer authorization UI |
| No independent OS sandbox | Security qualification |
| Synchronous daemon IPC | Responsive control-channel hardening |
| No full regression | Consolidated qualification |
| No workstation performance measurements | Hardware benchmarking |

I selected a standard-library terminal client, one-second background polling, explicit `YES` confirmation, JSON-formatted responses and deterministic-only repository contracts without individual confirmation.

These are provisional engineering decisions.

No external packages or model weights were installed, no GitHub repository was modified, and no source evidence was transmitted to an external inference provider.

---

# 18. Next Phase — AMB-R035
## Physical Voice Gateway & Workstation Intelligence Qualification

The project should now begin addressing the experience that originally motivated AMBIOS: communicating through your microphone while continuing unrelated activities.

Rather than introducing another
