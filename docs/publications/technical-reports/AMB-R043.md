---
source_id: "AMB-R043"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-031-bbb21123-64ef-4fba-afe7-b87fc2b6cb50.md"
release_id: "R043"
---

# AMBIOS AI — AMB-R043
## Ambient Desktop Presence & Floating HUD Implementation

| Metadata | Status |
|---|---|
| Release ID | `AMB-R043` |
| Previous release | R042 |
| Work package | WP-006 |
| Floating HUD | 🟢 Prototype implemented |
| Visual authorization | 🟢 Implemented |
| Conversational integration | 🟢 Implemented |
| Voice integration | 🟡 Adapter connected |
| Fresh automated tests | **6/6 passed** |
| Initial implementation defects | 1 — resolved |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |
| Production qualification | Pending |

This release moves AMBIOS beyond its terminal-based interaction model and introduces a floating desktop interface for communicating with intelligence, delegating assignments, reviewing permissions and receiving background workforce updates.

The interface is designed to remain independent of the operational daemon.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R042 foundation and the newly implemented desktop subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Ambient HUD implementation | :chatgpt-content-reference{index="2"} |
| Automated tests | :chatgpt-content-reference{index="3"} |
| Fresh execution evidence | :chatgpt-content-reference{index="4"} |
| Initial defect evidence | :chatgpt-content-reference{index="5"} |
| Setup and operation guide | :chatgpt-content-reference{index="6"} |
| Project roadmap | :chatgpt-content-reference{index="7"} |
| Security boundaries | :chatgpt-content-reference{index="8"} |

---

## 02. Ambient Desktop Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph DESKTOP[Ambient Desktop HUD]
        TEXT[Text Input]
        VOICE[Voice Activation]
        APPROVAL[Visual Authorization]
        STATUS[Task Status]
        NOTIFY[Notifications]
        ARTIFACT[Artifact Viewer]
    end

    HUMAN --> TEXT
    HUMAN --> VOICE

    TEXT --> CIG[Conversational Gateway]
    VOICE --> VG[Voice Gateway]
    VG --> CIG

    CIG --> MODEL[Configured Intelligence Provider]
    MODEL --> CIG

    CIG --> APPROVAL
    APPROVAL --> IPC[Canonical IPC]

    IPC --> DAEMON[AMBIOS Daemon]
    DAEMON --> GOV[Capability Gateway]
    GOV --> WORKER[Managed Worker]
    WORKER --> STORE[(Durable Task and Artifact Store)]

    STORE --> IPC
    IPC --> STATUS
    IPC --> NOTIFY
    IPC --> ARTIFACT
```

The HUD does not own the workforce or its durable assignments. It acts as a human-facing interface to the canonical runtime.

---

## 03. Desktop Technology Decision

The intended production desktop stack remains Tauri 2, Rust, React and TypeScript.

However, Rust and Cargo are unavailable in the current development environment. Rather than produce another untested desktop specification, R043 implements a functional Tkinter prototype.

| Technology | Role | Status |
|---|---|---|
| Python Tkinter | Functional desktop prototype | Implemented |
| Xvfb | Virtual display qualification | Tested |
| Tauri 2 | Intended production desktop shell | Pending |
| Rust | Production native bridge | Pending |
| React | Production interface | Pending |
| TypeScript | Typed frontend contracts | Pending |
| Linux Wayland integration | Native desktop compatibility | Unqualified |

The prototype establishes interaction behavior before investing in the production shell.

---

# 04. Floating HUD Implementation

### Implemented interface properties

| Property | Configuration |
|---|---|
| Window dimensions | 620 × 460 |
| Window title | AMBIOS — Ambient workspace |
| Always-on-top request | Enabled |
| Appearance | Dark monochrome |
| Text input | Enabled |
| Voice activation button | Enabled |
| Background operation | Worker thread |
| Task polling interval | 1,500 ms |
| Speech interruption | Escape / Mute |
| Window closure | Independent of daemon |

### Visual design tokens

| Token | Value |
|---|---|
| Window background | `#111113` |
| Output surface | `#09090B` |
| Input surface | `#242428` |
| Primary text | `#FAFAFA` |
| Accent | `#818CF8` |

### Interface layout

The following is a schematic representation of the implemented interface, not a rendered screenshot.

```text
┌──────────────────────────────────────────────────────┐
│ AMBIOS | Ambient workspace                        × │
├──────────────────────────────────────────────────────┤
│                                                      │
│  Investigate this repository...                      │
│                                                      │
│ [Send] [Inspect] [Record] [Mute] [Refresh]            │
│ [Artifact] [Cancel]                                  │
│                                                      │
│ ┌──────────────────────────────────────────────────┐ │
│ │                                                  │ │
│ │ Conversation responses                          │ │
│ │ Assignment proposals                             │ │
│ │ Authorization results                            │ │
│ │ Task status                                      │ │
│ │ Completion notifications                         │ │
│ │ Retrieved artifacts                              │ │
│ │                                                  │ │
│ └──────────────────────────────────────────────────┘ │
│                                                      │
│                       Ready                          │
└──────────────────────────────────────────────────────┘
```

The current output surface displays structured JSON. Rich conversational messages, specialist cards and visual progress indicators remain future interface improvements.

---

## 05. Implemented Desktop Controls

| Control | Function | Authority |
|---|---|---|
| Send | Route conversational text | Proposal only |
| Inspect | Create deterministic repository proposal | Proposal only |
| Record | Explicitly activate voice capture | Proposal only |
| Mute | Interrupt owned audio playback | Local audio control |
| Refresh | Retrieve canonical task states | Read-only |
| Artifact | Retrieve assignment deliverables | Read-only |
| Cancel | Request task cancellation | Visual confirmation required |
| Enter | Submit conversational input | Same as Send |
| Escape | Interrupt playback | No assignment cancellation |
| Close | Close desktop interface | No daemon shutdown |

No arbitrary terminal, filesystem or browser execution interface has been introduced.

---

# 06. Visual Authorization

One of the most important changes in R043 is connecting conversational proposals to explicit visual authorization.

Previously, R042 displayed voice-generated proposals but required the human to submit the assignment separately through the terminal client.

The HUD now provides a confirmation workflow.

```mermaid
sequenceDiagram
    participant H as Human Director
    participant UI as Ambient HUD
    participant C as Conversation
    participant G as Capability Gateway
    participant D as Durable Runtime

    H->>UI: Enter or speak objective
    UI->>C: Route instruction
    C-->>UI: Assignment proposal

    UI-->>H: Request repository root
    H->>UI: Provide root

    UI-->>H: Request authorized files
    H->>UI: Provide file paths

    UI-->>H: Display exact contract

    alt Human confirms
        H->>UI: Authorize
        UI->>G: Submit scoped contract
        G->>D: Persist accepted assignment
        D-->>UI: Assignment identifier
    else Human declines
        H->>UI: Decline
        UI->>UI: Discard proposal
    end
```

### Example authorization contract

```json
{
  "version": 1,
  "capability": "repository.inspect",
  "root": "/home/user/projects/ambios-ai",
  "files": [
    "README.md",
    "services/core/ambiosd.py"
  ],
  "authorize_read": true,
  "transfer": "none"
}
```

| Authorization property | Enforcement |
|---|---|
| Human-selected repository | Required |
| Human-selected file paths | Required |
| Read-only capability | Fixed |
| External evidence transfer | Disabled |
| Model-generated permission grants | Not accepted |
| Explicit confirmation | Required |
| Canonical contract validation | Inherited from daemon |

The model proposes the objective. It does not select its own operational permissions.

Visual confirmation is not equivalent to independent human authentication or a hardware-backed passkey.

---

## 07. Voice-to-Assignment Integration

R043 connects the R042 voice gateway directly to the desktop conversational interface.

```mermaid
flowchart LR
    MIC[Microphone]
    BUTTON[Record Button]
    STT[Local Speech Recognition]
    CIG[Conversational Gateway]
    INTENT{Intent}

    MIC --> BUTTON
    BUTTON --> STT
    STT --> CIG
    CIG --> INTENT

    INTENT -->|Chat| RESPONSE[Response]
    INTENT -->|Status| TASKS[Task Status]
    INTENT -->|Delegate| PROPOSAL[Visual Proposal]
    INTENT -->|Cancel| CONFIRM[Confirmation Required]

    RESPONSE --> TTS[Optional Speech Synthesis]
    PROPOSAL --> HUMAN[Human Authorization]
    HUMAN --> DAEMON[Background Assignment]
```

### Intended interaction scenario

You are working inside your IDE and activate AMBIOS through its floating interface.

> **You:** Ambios, check the architecture of this repository and prepare a report.

AMBIOS routes the recognized instruction into an assignment proposal. You select the permitted repository files and confirm the displayed contract.

After submission, the daemon owns the assignment. You can return to your IDE or close the interface without explicitly cancelling it.

This interaction path is implemented at the adapter level. Physical speech recognition and the complete voice-to-daemon workflow have not yet been tested together.

---

# 08. Responsive Desktop Execution

Potentially blocking operations are executed outside the Tkinter interface thread.

```mermaid
flowchart TB
    UI[Desktop Main Thread]
    QUEUE[Background Executor]
    WORKER[Single Worker Thread]

    UI --> QUEUE
    QUEUE --> WORKER

    WORKER --> IPC[Daemon IPC]
    WORKER --> MODEL[Model Request]
    WORKER --> STT[Speech Recognition]
    WORKER --> TTS[Speech Synthesis]

    IPC --> RESULT[Future Result]
    MODEL --> RESULT
    STT --> RESULT
    TTS --> RESULT

    RESULT --> UI
```

| Operation | Execution location |
|---|---|
| Window rendering | Main thread |
| Text input | Main thread |
| Authorization dialogs | Main thread |
| Model requests | Background thread |
| Audio capture | Background thread |
| Speech recognition | Background thread |
| Task submission | Background thread |
| Status retrieval | Background thread |
| Speech synthesis | Background thread |

### Current concurrency limitations

The interface uses one background worker. This prevents simultaneous manipulation of conversational state but introduces contention between long-running recognition, inference and task polling.

While the interface is processing an operation, additional background requests may be ignored until the current operation completes.

This is an initial concurrency strategy, not the final attention or resource scheduler.

---

## 09. Background Assignment Notifications

The HUD periodically retrieves canonical task states and identifies terminal assignments.

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Running
    Running --> Verifying
    Verifying --> Completed
    Running --> Failed
    Running --> Cancelled

    Completed --> Notification
    Failed --> Notification
    Cancelled --> Notification
```

### Example completion notification

```json
{
  "notification": "assignment-id",
  "state": "completed"
}
```

| Notification capability | Status |
|---|---|
| Canonical task polling | Implemented |
| Completed assignment notification | Implemented |
| Failed assignment notification | Implemented |
| Cancelled assignment notification | Implemented |
| Session-level deduplication | Tested |
| Historical notification suppression | Implemented |
| Persistent notification inbox | Pending |
| Operating system notification | Pending |
| Spoken completion announcement | Pending |
| Cross-device notification | Deferred |

Notifications currently appear inside the HUD rather than through the operating system notification center.

---

# 10. Actual Automated Test Results

The new desktop test module was executed using a real Tkinter interface under Xvfb.

```text
test_close ............ ok
test_confirm .......... ok
test_decline .......... ok
test_notification ..... ok
test_status ........... ok
test_voice_cancel ..... ok

----------------------------------------------------------------------
Ran 6 tests in 0.430s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| HUD-T001 | Closing interface sends no daemon stop request | PASS |
| HUD-T002 | Confirmed proposal submits read-only contract | PASS |
| HUD-T003 | Declined proposal does not submit assignment | PASS |
| HUD-T004 | Duplicate completion notifications suppressed | PASS |
| HUD-T005 | Status request routes through controlled interface | PASS |
| HUD-T006 | Spoken cancellation does not execute cancellation | PASS |
| **Total** | | **6/6 PASS** |

### Qualification boundaries

| Component | Test method |
|---|---|
| Tkinter window | Actual execution |
| Interface event processing | Actual execution |
| Background executor | Actual execution |
| Authorization dialogs | Mocked responses |
| Daemon connection | Mocked |
| Microphone capture | Mocked |
| Speech recognition | Mocked |
| Physical desktop compositor | Not tested |

These tests establish interface behavior but do not constitute a complete desktop-to-daemon integration qualification.

---

## 11. Implementation Defect Investigation

### DEF-003 — Stale desktop callbacks after window closure

The initial test execution passed all six assertions but produced Tkinter lifecycle warnings.

```text
invalid command name "...poll"
    while executing
"...poll"
    ("after" script)
```

### Root cause

Scheduled task-polling callbacks remained registered when the desktop window was destroyed.

### Resolution

The implementation now tracks scheduled callback identifiers and cancels them during interface shutdown.

```python
def close(self):
    self.closed = True

    for token in (self.poll_id, self.check_id):
        if token:
            self.root.after_cancel(token)

    self.play.interrupt()
    self.pool.shutdown(
        wait=False,
        cancel_futures=True
    )
    self.root.destroy()
```

| Metric | Initial execution | Final execution |
|---|---:|---:|
| Passing tests | 6 | 6 |
| Failed assertions | 0 | 0 |
| Tkinter lifecycle warnings | Present | None observed |
| Callback cleanup | Incomplete | Implemented |

The initial warning evidence is preserved in the release.

---

## 12. Security and Governance

| Threat | Current mitigation |
|---|---|
| Model attempts to authorize execution | Explicit visual confirmation |
| Voice impersonation | Voice produces proposals only |
| Unauthorized repository access | Canonical scoped contract |
| Automatic repository transfer | Fixed `transfer: none` |
| Accidental cancellation | Confirmation dialog |
| Speech interruption cancelling work | Separate playback controller |
| Interface closure stopping daemon | Independent lifecycle |
| Arbitrary shell execution | No exposed shell control |
| Cross-process authentication | Inherited same-UID trust |
| Hostile worker isolation | Not independently qualified |

### Authority separation

```mermaid
flowchart TB
    MODEL[Model Output]
    VOICE[Recognized Speech]
    TEXT[Human Text]

    MODEL --> PROPOSAL[Unprivileged Proposal]
    VOICE --> PROPOSAL
    TEXT --> PROPOSAL

    PROPOSAL --> REVIEW[Visual Contract Review]
    REVIEW --> HUMAN{Human Confirms?}

    HUMAN -->|No| DISCARD[Discard]
    HUMAN -->|Yes| GOV[Deterministic Governance]

    GOV -->|Allowed| EXECUTE[Managed Execution]
    GOV -->|Denied| REJECT[Reject]
```

The HUD does not replace the original AMBIOS permission-boundary architecture. It provides another interface through which that architecture can be controlled.

---

# 13. Workstation Setup

### Step 1 — Extract the release

```bash
unzip ambios-r043.zip
cd ambios-r043
```

### Step 2 — Install Tkinter if unavailable

For Ubuntu:

```bash
sudo apt install python3-tk
```

### Step 3 — Start the canonical daemon

```bash
python3 services/core/ambiosd.py \
  serve /tmp/ambios-r043-private
```

### Step 4 — Launch the floating HUD

Open another terminal:

```bash
python3 services/desktop/ambient_hud.py \
  /tmp/ambios-r043-private
```

The interface supports deterministic repository proposals and status requests without a language model.

### Step 5 — Enable conversational intelligence

With a compatible local inference provider already running:

```bash
python3 services/desktop/ambient_hud.py \
  /tmp/ambios-r043-private \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-text-transfer
```

### Step 6 — Enable voice interaction

```bash
python3 services/desktop/ambient_hud.py \
  /tmp/ambios-r043-private \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-text-transfer \
  --stt-model /path/to/ggml-model.bin \
  --speak
```

Voice operation requires the previously specified ALSA utilities, Whisper CLI, recognition model and eSpeak installation.

### Step 7 — Reproduce desktop tests

```bash
cd services/desktop

xvfb-run -a python3 -m unittest \
  -v test_ambient_hud
```

These workstation commands have not been executed on your physical computer.

---

# 14. Updated Repository Structure

```text
ambios-r043/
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
│   │   ├── test_voice_gateway.py
│   │   └── README.md
│   │
│   └── desktop/                    # NEW
│       ├── ambient_hud.py
│       ├── test_ambient_hud.py
│       ├── results.txt
│       ├── initial-results.txt
│       └── README.md
│
├── qualification/
│   ├── regression.py
│   ├── inference/
│   └── logs/
│
├── experiments/
└── docs/
```

The canonical runtime and voice gateway remain unchanged.

---

## 15. Engineering Evidence Accounting

| Release | Recorded passing tests |
|---|---:|
| R040 — Consolidated regression | 141 |
| R041 — Intelligence qualification | 6 |
| R042 — Voice gateway | 8 |
| R043 — Ambient HUD | 6 |
| **Combined recorded passing tests** | **161** |

Only the six R043 tests were freshly executed in this phase. The combined count is historical evidence, not a newly executed consolidated regression.

---

## 16. Product Readiness Dashboard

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
| Visual authorization | 🟢 Prototype tested |
| Task notifications | 🟢 Prototype tested |
| Tauri production shell | ⚪ Pending |
| System tray | ⚪ Pending |
| Global push-to-talk | ⚪ Pending |
| Specialist Registry | 🔵 Next |
| Dynamic Delegation | ⚪ Pending |
| Governed Memory | ⚪ Pending |
| Context Broker | ⚪ Pending |
| Independent OS isolation | 🔴 Blocked |
| Private alpha | ⚪ Pending |

---

## 17. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Tkinter instead of Tauri | Enables executable desktop development in the available environment |
| Single background worker | Simplifies concurrency and conversational state ownership |
| Structured JSON output | Functional baseline before production UI design |
| 1.5-second polling | Provisional notification c
