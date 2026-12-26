---
source_id: "AMB-R059"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-012-bbb21238-37da-451f-a11e-4c51b46b0571.md"
release_id: "R059"
---

# AMBIOS AI — AMB-R059
## Ambient Desktop Experience & Emergency Control

R059 begins consolidating the human-facing interaction layer of AMBIOS, bringing it closer to your original vision of an accessible AI workforce operating alongside your everyday computer activities.

This release prioritizes emergency control within the existing functional desktop interface before introducing broader desktop capabilities.

| Metadata | Status |
|---|---|
| Release ID | `AMB-R059` |
| Previous release | R058 |
| Development phase | Phase II — Intelligence & Autonomy |
| Floating HUD | 🟢 Existing implementation retained |
| Emergency control interface | 🟢 Implemented |
| Separate emergency request executor | 🟢 Tested |
| Background assignment independence | 🟢 Regression passed |
| New automated tests | **3/3 passed** |
| Existing regression tests | **9/9 passed** |
| Total freshly executed tests | **12/12 passed** |
| System tray | ⚪ Pending |
| Global activation | ⚪ Pending |
| Tauri migration | ⚪ Pending |
| Execution assurance | A2 — Mediated trusted workers |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

---

# 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the accumulated AMBIOS implementation through R058 and the new desktop emergency control integration.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Updated ambient HUD | :chatgpt-content-reference{index="3"} |
| Emergency control tests | :chatgpt-content-reference{index="4"} |
| Confirmed test results | :chatgpt-content-reference{index="5"} |
| Initial failed test results | :chatgpt-content-reference{index="6"} |
| Technical documentation | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

# 02. Core Product Experience

AMBIOS should ultimately feel like an additional intelligence layer of your operating system, rather than another chatbot application.

Imagine you are playing a game, developing software, browsing the internet or working on another project. You activate AMBIOS through your microphone, delegate an objective and continue your activity while its workforce handles the assignment.

| Interaction | Intended AMBIOS behavior | Current capability |
|---|---|---|
| Talk through your microphone | Understand and route your objective | Experimental |
| Delegate research | Create a governed assignment | Implemented |
| Return to your activity | Continue execution independently | Tested |
| Close the interface | Keep assignments running | Tested |
| Receive completion notification | Surface the result | HUD-session baseline |
| Inspect findings | Display evidence and artifacts | Implemented |
| Interrupt speech | Stop audio playback | Tested |
| Cancel an assignment | Request deterministic cancellation | Implemented |
| Stop AMBIOS operations | Activate persistent emergency stop | New HUD integration |
| Activate from anywhere | Global keyboard shortcut | Pending |
| Access from system tray | Persistent desktop presence | Pending |
| Communicate from your phone | Companion interface | Future phase |

The distinction between implemented and intended capabilities remains important. R059 is a partial desktop milestone, not the completed ambient operating experience.

---

# 03. Desktop Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph DESKTOP[Desktop Interaction Layer]
        TRAY[System Tray - Planned]
        HOTKEY[Global Activation - Planned]
        HUD[Floating HUD]
        VOICE[Voice Interaction]
        TEXT[Text Interaction]
        APPROVAL[Authorization Dialog]
        ARTIFACT[Artifact Viewer]
        STOP[Emergency Stop]
    end

    HUMAN --> HUD
    HUMAN -.-> TRAY
    HUMAN -.-> HOTKEY

    TRAY -.-> HUD
    HOTKEY -.-> HUD

    HUD --> VOICE
    HUD --> TEXT
    HUD --> APPROVAL
    HUD --> ARTIFACT
    HUD --> STOP

    VOICE --> NORMAL[Ordinary UI Executor]
    TEXT --> NORMAL
    APPROVAL --> NORMAL
    ARTIFACT --> NORMAL

    STOP --> EMERGENCY[Separate Stop Executor]

    NORMAL --> IPC[Canonical IPC]
    EMERGENCY --> IPC

    IPC --> DAEMON[Canonical Daemon]
    DAEMON --> WORKFORCE[AI Workforce]
    DAEMON --> STATE[(Durable Task State)]
```

The desktop remains a replaceable interface. It does not own the workforce, organizational memory, execution contracts or persistent task state.

---

# 04. New Emergency Control Architecture

## Previous limitation

The existing HUD uses a single background executor for ordinary operations.

Consequently, a lengthy operation could occupy that executor and prevent another ordinary UI request from being dispatched immediately.

```mermaid
flowchart LR
    USER[Human] --> HUD
    HUD --> QUEUE[Single UI Executor]
    QUEUE --> INFERENCE[Long-running Inference]
    QUEUE --> REQUEST[Other Requests]

    style INFERENCE fill:#854d0e,color:#fff
```

This is undesirable for an emergency control interface.

## R059 implementation

Emergency stop now uses a separate UI executor.

```mermaid
flowchart LR
    HUMAN[Human Director] --> HUD

    HUD --> NORMAL[Ordinary Executor]
    HUD --> STOP[Emergency Stop Executor]

    NORMAL --> WORK[Conversation or Other Work]
    STOP --> IPC[Canonical Stop Request]

    IPC --> DAEMON[Daemon Circuit Breaker]

    style STOP fill:#991b1b,color:#fff
```

This prevents an occupied ordinary UI executor from being the sole reason an emergency request cannot be submitted.

It does not guarantee that the daemon, operating system or inference provider will respond immediately.

---

# 05. Emergency Stop Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Ready

    Ready --> Confirmation: Human clicks stop

    Confirmation --> Ready: Declined
    Confirmation --> Dispatching: Confirmed

    Dispatching --> AwaitingResponse

    AwaitingResponse --> ResponseReceived: IPC succeeds
    AwaitingResponse --> UnknownOutcome: IPC fails

    ResponseReceived --> Ready
    UnknownOutcome --> Ready
```

### Implemented behavior

| Condition | Result |
|---|---|
| Human declines confirmation | No stop request |
| Human confirms | Canonical stop request submitted |
| Ordinary HUD executor occupied | Separate stop executor remains available |
| Duplicate click during pending stop | Ignored |
| Speech currently playing | Playback interruption requested |
| Daemon returns response | Actual response displayed |
| IPC communication fails | Unknown outcome displayed |
| HUD closes after stop submission | Submitted stop is not cancelled |
| Model requests emergency stop | No new model-controlled authorization path |

The emergency control invokes the existing persistent daemon stop operation.

**Emergency stop is not a pause button.** The current release does not introduce an automatic reset or resume operation.

---

# 06. Human Interaction Boundaries

AMBIOS must distinguish different human intentions.

| Human action | Intended scope |
|---|---|
| Mute | Interrupt audio playback |
| Escape | Interrupt speech |
| Close HUD | Close desktop interface |
| Cancel assignment | Cancel a selected task |
| Emergency stop | Activate canonical persistent stop |
| Shut down computer | Operating-system lifecycle |

```mermaid
flowchart TD
    HUMAN[Human Interaction]

    HUMAN --> MUTE[Mute]
    HUMAN --> CLOSE[Close HUD]
    HUMAN --> CANCEL[Cancel Assignment]
    HUMAN --> STOP[Emergency Stop]

    MUTE --> AUDIO[Audio Lifecycle]
    CLOSE --> UI[Interface Lifecycle]
    CANCEL --> TASK[Assignment Lifecycle]
    STOP --> GOV[Governance Lifecycle]
```

These operations must not be treated as interchangeable.

For example, interrupting AMBIOS while it is speaking should not automatically cancel an unrelated background assignment.

---

# 07. Target Ambient Interaction Surfaces

The following remains the intended complete desktop architecture.

| Interface | Responsibility | Status |
|---|---|---|
| System tray | Persistent desktop presence | Pending |
| Floating HUD | Quick conversation and delegation | Implemented |
| Push-to-talk | Explicit microphone activation | Click-based baseline |
| Command center | Workforce and assignment management | Partial |
| Approval card | Explicit resource authorization | Dialog baseline |
| Notification overlay | Completion and intervention alerts | Partial |
| Artifact viewer | Evidence and reports | Basic JSON viewer |
| Emergency control | Persistent stop interaction | Implemented |
| Resource panel | Workstation operating modes | Pending |
| Memory panel | Knowledge authorization | Pending |
| Mobile companion | Remote human interaction | Deferred |

### Target keyboard shortcuts

| Shortcut | Intended action | Status |
|---|---|---|
| `Ctrl + Space` | Open conversational HUD | Planned |
| `Ctrl + Shift + Space` | Activate microphone | Planned |
| `Esc` | Interrupt speech | Implemented inside HUD |
| `Ctrl + Shift + A` | Open command center | Planned |
| `Ctrl + Shift + Esc` | Emergency control | Planned; OS conflicts possible |

Global shortcuts require desktop-specific qualification, especially under Wayland.

---

# 08. Desktop Technology Strategy

I retained the existing Tk implementation for R059 instead of immediately rewriting the desktop layer in Tauri.

| Technology | Responsibility | Decision |
|---|---|---|
| Python | Canonical daemon and domain services | Retain |
| Tkinter | Functional desktop prototype | Retain temporarily |
| Rust | Future native desktop integration | Candidate |
| Tauri 2 | Production desktop shell | Proposed |
| React | Production interface | Proposed |
| TypeScript | Typed frontend implementation | Proposed |
| Unix sockets | Local canonical IPC | Retain |
| SQLite | Durable operational state | Retain |

The desktop migration should preserve the functional behavior already established by the Python implementation.

Rewriting the interface must not require rewriting the workforce, governance or memory infrastructure.

---

# 09. Actual Automated Test Results

The final targeted test run produced:

```text
test_busy .................. ok
test_decline ............... ok
test_unknown ............... ok
test_close ................. ok
test_confirm ............... ok
test_decline ............... ok
test_notification .......... ok
test_status ................ ok
test_voice_cancel .......... ok
test_late_synthesis ........ ok
test_notification .......... ok
test_real_daemon_hud ....... ok

----------------------------------------------------------------------
Ran 12 tests in 6.864s

OK
```

### New tests

| Test | Verified behavior | Result |
|---|---|---|
| `test_busy` | Stop request dispatched while ordinary executor occupied | PASS |
| `test_decline` | Declined confirmation prevents dispatch | PASS |
| `test_unknown` | Communication failure produces unknown outcome | PASS |

### Regression coverage

| Subsystem | Tests passed |
|---|---:|
| Emergency control | 3 |
| Existing ambient HUD | 6 |
| Voice HUD lifecycle | 2 |
| Actual daemon and HUD integration | 1 |
| **Total** | **12** |

### Initial implementation defect

The initial test run failed because the new emergency executor and associated state were not initialized correctly in the HUD constructor.

The initialization defect was corrected, and all twelve tests subsequently passed.

Both the failed and successful test logs are preserved in the release.

---

# 10. Qualification Evidence

| Qualification | Evidence |
|---|---|
| Actual Tk interface execution | Tested using Xvfb |
| Emergency confirmation handling | Mocked dialogs |
| Separate stop executor | Actual threaded execution |
| Emergency IPC request | Mocked |
| Communication failure handling | Tested |
| Existing daemon IPC | Actual execution |
| Background task completion after HUD closure | Actual execution |
| Physical desktop environment | Not tested |
| Physical microphone | Not tested |
| Actual emergency worker termination through HUD | Not tested |
| Emergency response latency | Not benchmarked |
| Global keyboard activation | Not implemented |
| System tray | Not implemented |
| Independent worker containment | Unqualified |

The new emergency control is a functional interface integration, not an independently qualified safety mechanism.

---

# 11. Updated Repository Structure

```text
ambios-r059/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
│   ├── launch.py
│   └── install.py                 # Release identifier updated
│
├── services/
│   ├── core/
│   ├── workforce/
│   ├── memory/
│   ├── isolation/
│   ├── scheduler/
│   ├── voice/
│   │
│   └── desktop/
│       ├── ambient_hud.py          # UPDATED
│       ├── test_ambient_hud.py
│       ├── test_voice_hud.py
│       ├── test_mvp_hud.py
│       ├── test_emergency_hud.py   # NEW
│       ├── r059-initial.txt        # NEW
│       ├── r059-results.txt        # NEW
│       └── R059.md                 # NEW
│
├── qualification/
├── experiments/
└── docs/
```

No new external dependencies or execution capabilities were introduced.

---

# 12. Running R059

Download the :chatgpt-content-reference{index="10"} and its :chatgpt-content-reference{index="11"}.

### Verify and extract

```bash
sha256sum -c ambios-r059.sha256

unzip ambios-r059.zip

cd ambios-r059
```

### Start the canonical daemon

```bash
python3 services/core/ambiosd.py serve /tmp/ambios-private
```

### Open the desktop HUD

In another terminal:

```bash
python3 services/desktop/ambient_hud.py /tmp/ambios-private
```

### Execute targeted tests

```bash
cd services/desktop

xvfb-run -a python3 -m unittest -v \
  test_emergency_hud \
  test_ambient_hud \
  test_voice_hud \
  test_mvp_hud
```

### Release checksum

```text
c57460bd87b2deaf72ca888ea07cfb95a0e82a72dc0f38447577f3fc1151aa71
```

ZIP integrity verification completed successfully.

---

# 13. R059 Implementation Coverage

| ID | Component | Status |
|---|---|---|
| DES-001 | System tray lifecycle | ⚪ Pending |
| DES-002 | Global activation | ⚪ Pending |
| DES-003 | Floating conversational HUD | 🟢 Existing |
| DES-004 | Voice activation controls | 🟡 Click-based |
| DES-005 | Canonical daemon connection | 🟢 Tested |
| DES-006 | Background assignment independence | 🟢 Tested |
| DES-007 | Approval interface | 🟡 Basic dialogs |
| DES-008 | Completion notifications | 🟡 Session-local |
| DES-009 | Emergency control interface | 🟢 Implemented |
| DES-010 | Artifact and review viewer | 🟡 Basic viewer |
| DES-011 | Resource mode selector | ⚪ Pending |
| DES-012 | Memory authorization interface | ⚪ Pending |
| DES-013 | Tauri feasibility | ⚪ Pending |
| DES-014 | X11 and Wayland compatibility | ⚪ Physical qualification pending |
| DES-015 | Desktop responsiveness benchmark | ⚪ Pending |

---

# 14. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Retain Tkinter | Preserve the working interface |
| Separate emergency executor | Avoid ordinary UI executor contention |
| Explicit confirmation | Prevent accidental persistent stop |
| Duplicate request suppression | Avoid repeated pending stop submissions |
| Preserve actual daemon response | Avoid falsely reporting successful termination |
| Unknown outcome handling | Surface communication uncertainty |
| Emergency channel independence | Not established at daemon or OS level |
| Modal dialogs | Can delay emergency interaction |
| Ordinary operations | May return after stop submission |
| Provider termination | Not independently enforced |
| Global scheduler | Not integrated |
| System tray and hotkeys | Not implemented |
| Installer | Version updated; not retested |
| Full project regression | Not rerun |
| Physical workstation | Not accessed |
| GitHub repository changes | None |

I selected the existing Tk interface, separate executor, confirmation behavior and unknown-outcome reporting without requesting individual approval.

R059 does not complete every originally proposed desktop deliverable. Those outstanding requirements must remain visible in the roadmap.

---

# Next Milestone — AMB-R060
## Integrated Qualification & Private Alpha Release Gate

R060 should represent a transition from accumulating individual components to qualifying AMBIOS as a coherent system.

**It should not automatically declare AMBIOS production-ready or even private-alpha qualified merely because the release number has been reached.**

---

## 15. Integrated System Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph INTERFACE[Ambient Interface]
        HUD[Desktop HUD]
        VOICE[Voice Gateway]
        CLI[CLI]
    end

    HUMAN --> INTERFACE

    INTERFACE --> CONV[Conversational Intelligence]
    CONV --> COS[Chief of Staff]

    COS --> GOV[Governance Gateway]
    GOV --> DAEMON[Canonical Daemon]

    DAEMON --> TASKS[(Task State)]
    DAEMON --> MEMORY[(Organizational Memory)]
    DAEMON --> SCHED[Resource Admission]

    SCHED --> SPECIALISTS[Specialist Workforce]
    SPECIALISTS --> MODEL[Local Intelligence]
    SPECIALISTS --> REVIEW[Quality Review]

    REVIEW --> ARTIFACTS[(Artifacts)]
    ARTIFACTS --> INTERFACE

    GOV --> ISOLATION[Execution Boundaries]
    GOV --> STOP[Emergency Circuit Breaker]
```

R060 must distinguish actual integrated paths from standalone subsystems and proposed architectural connections.

---

# 16. Private Alpha Qualification Gates

| Gate | Required evidence | Current assessment |
|---|---|---|
| ALPHA-001 | Complete source integrity | Available |
| ALPHA-002 | Full automated regression | Pending |
| ALPHA-003 | Normal-user installation | Pending |
| ALPHA-004 | Canonical daemon lifecycle | Partial |
| ALPHA-005 | Durable assignment execution | Tested |
| ALPHA-006 | Actual local model inference | Pending |
| ALPHA-007 | English, Filipino and Taglish evaluation | Pending actual model |
| ALPHA-008 | Physical voice interaction | Pending |
| ALPHA-009 | Context-aware reasoning | Fixture tested |
| ALPHA-010 | Semantic review quality | Fixture tested |
| ALPHA-011 | Resource scheduler integration | Pending |
| ALPHA-012 | Emergency termination | Partial |
| ALPHA-013 | Independent worker isolation | Blocked |
| ALPHA-014 | Ambient desktop activation | Partial |
| ALPHA-015 | Sustained workstation operation | Pending |
| ALPHA-016 | Backup and recovery | Partial |
| ALPHA-017 | Security boundary regression | Pending |
| ALPHA-018 | Release reproducibility | Partial |

---

# 17. Workstation Qualification Targets

For your existing AMD workstation:

| Resource | Target environment |
|---|---|
| CPU | Ryzen 7 5700X |
| GPU | RX 6700 XT |
| VRAM | 12 GB |
| System RAM | 16 GB |
| Operating system | Ubuntu 24.04 LTS |
| Local inference | llama.cpp candidate |
| GPU backend | Vulkan candidate |
| Resident models | One initially |
| Concurrent generation | One initially |
| External inference budget | $0 |

### Proposed performance acceptance criteria

| Metric | Target | Measured |
|---|---:|---|
| Idle daemon and desktop RAM | ≤250 MiB | Pending |
| Idle CPU utilization | ≤2% | Pending |
| HUD activation P95 | ≤250 ms | Pending |
| Assignment acknowledgement P95 | ≤500 ms | Pending |
| Audio interruption P95 | ≤300 ms | Pending |
| Authorization evaluation P95 | ≤5 ms | Pending |
| Worker termination P95 | ≤2 seconds | Pending |
| Unauthorized operations in defined tests | 0 | Pending |
| Lost acknowledged assignments | 0 | Pending |

These are engineering targets, not measured performance claims.

---

# 18. Phase II Progress

```mermaid
flowchart LR
    A[R051 Workstation] --> B[R052 Intelligence]
    B --> C[R053 Scheduler]
    C --> D[R054 Voice]
    D --> E[R055 Chief of Staff]
    E --> F[R056 Context]
    F --> G[R057 Review]
    G --> H[R058 Isolation]
    H --> I[R059 Desktop]
    I --> J[R060 Qualification]

    style A
