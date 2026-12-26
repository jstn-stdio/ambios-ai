---
source_id: "AMB-R022"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-052-bbb21321-af4f-4f95-9e47-521e68d3cb62.md"
release_id: "R022"
---

# AMBIOS AI — AMB-R022
## Desktop Presence & Ambient Control Interface

| Metadata | Status |
|---|---|
| Research ID | `AMB-R022` |
| Previous phase | Specialist Workforce |
| Current phase | Desktop Interaction |
| Project version | Foundation v0.9 |
| Experiment | FE-002 |
| New automated tests | **5/5 passed** |
| GUI execution | Tested using virtual X11 display |
| Evidence level | E3 — Executed prototype |
| API expenditure | $0 |
| Native Tauri shell | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Packages

**:chatgpt-content-reference{index="6"}**

I also resolved the missing downloadable archive from the previous phase:

:chatgpt-content-reference{index="7"}

Both ZIP archives have passed integrity checks.

### New deliverables

| Deliverable | File |
|---|---|
| Desktop application | :chatgpt-content-reference{index="8"} |
| Desktop integration tests | :chatgpt-content-reference{index="9"} |
| Actual test results | :chatgpt-content-reference{index="10"} |
| Experiment documentation | :chatgpt-content-reference{index="11"} |
| Updated roadmap | :chatgpt-content-reference{index="12"} |
| Security boundaries | :chatgpt-content-reference{index="13"} |

---

## 02. Architectural Significance

This is the first AMBIOS prototype with an actual graphical desktop interface connected to its background execution daemon.

Until now, interaction required terminal commands or direct Python execution.

The desktop interface introduces a separation between three independent lifecycles:

| Lifecycle | Responsibility |
|---|---|
| Human interaction | Desktop interface, microphone and future mobile companion |
| Assignment | Durable Task Kernel |
| Execution | Background daemon and managed workers |

The interface should be disposable. Closing it should not destroy the workforce or interrupt accepted assignments.

This directly supports the original AMBIOS vision of delegating work while continuing your normal activities.

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph PRESENCE[Ambient Presence Layer]
        DESKTOP[Desktop HUD]
        TRAY[Future System Tray]
        VOICE[Future Voice Interface]
        MOBILE[Future Mobile Companion]
    end

    HUMAN --> DESKTOP
    HUMAN -.-> TRAY
    HUMAN -.-> VOICE
    HUMAN -.-> MOBILE

    DESKTOP --> IPC[Local Unix Socket]

    subgraph CORE[AMBIOS Daemon]
        DTK[Durable Task Kernel]
        SCHEDULER[Scheduler]
        SUP[Execution Supervisor]
        ARTIFACTS[Artifact Storage]
    end

    IPC --> DTK
    DTK --> SCHEDULER
    SCHEDULER --> SUP
    SUP --> WORKER[Trusted Background Worker]
    WORKER --> ARTIFACTS
    ARTIFACTS --> DTK
```

The implemented desktop currently connects to the R019 unified daemon. The R020 intelligence harness and R021 workforce are not yet integrated into that execution path.

---

## 03. Desktop Implementation Progress

| Capability | Status |
|---|---|
| Graphical desktop window | Implemented |
| Text-based assignment delegation | Tested |
| Unix socket client | Tested |
| Daemon connection indicator | Implemented |
| Assignment monitoring | Implemented |
| Automatic status refresh | Implemented |
| Background IPC requests | Implemented |
| Assignment cancellation control | Implemented |
| Artifact inspection | Implemented |
| Emergency stop control | Implemented |
| Idempotent submission retry | Tested at IPC level |
| Independent desktop lifecycle | Tested |
| Connection recovery through polling | Implemented |
| Native system tray | Pending |
| Global activation shortcut | Pending |
| Always-on-top floating HUD | Pending |
| Workforce activity visualization | Pending |
| Human approval cards | Pending |
| Microphone activation | Pending |
| Native notifications | Pending |

---

## 04. AMBIOS Ambient Presence Architecture — APA

AMBIOS should eventually expose multiple interaction surfaces without duplicating its intelligence or execution systems.

| Surface | Primary purpose | Activation |
|---|---|---|
| System tray | Persistent workstation presence | Always available |
| Floating HUD | Quick delegation and conversation | Hotkey or tray |
| Workforce dashboard | Detailed assignment monitoring | On demand |
| Approval card | Human authorization | Risk-triggered |
| Voice interface | Hands-free interaction | Push-to-talk or wake word |
| Notification | Important execution updates | Event-triggered |
| Mobile companion | Remote delegation and monitoring | Phone application |
| CLI | Engineering and automation | Terminal |

These surfaces should communicate with the same canonical daemon rather than maintaining separate task states.

---

## 05. Target Desktop Interaction States

The final desktop experience should avoid behaving like another conventional chatbot window.

| State | Behavior |
|---|---|
| Dormant | AMBIOS remains available without occupying screen space |
| Available | Tray indicates readiness |
| Listening | Microphone explicitly activated |
| Processing | Human instruction is being interpreted |
| Delegating | Assignment is accepted and dispatched |
| Background working | Workforce continues independently |
| Attention required | Human approval or intervention needed |
| Deliverable ready | Verified output available |
| Degraded | Provider, daemon or execution unavailable |
| Emergency stopped | New execution prohibited |

```mermaid
stateDiagram-v2
    [*] --> Dormant
    Dormant --> Available
    Available --> Listening
    Listening --> Processing
    Processing --> Delegating
    Delegating --> BackgroundWorking
    BackgroundWorking --> AttentionRequired
    AttentionRequired --> BackgroundWorking
    BackgroundWorking --> DeliverableReady
    DeliverableReady --> Available
    BackgroundWorking --> EmergencyStopped
    Available --> EmergencyStopped
    Processing --> Degraded
    Degraded --> Available
```

These are proposed product interaction states. The current desktop prototype implements only a subset through connection status and task monitoring.

---

## 06. Desktop Technology Selection

### Candidate registry

| Candidate ID | Technology | Intended role | Decision |
|---|---|---|---|
| AMB-C046 | Tauri | Production desktop shell | Leading candidate |
| AMB-C047 | Electron | Alternative desktop shell | Alternative |
| AMB-C048 | Wails | Go-based desktop shell | Evaluate |
| AMB-C153 | tray-icon | Native tray integration | Candidate |
| AMB-C154 | global-hotkey | Global activation | Candidate |
| AMB-C072 | XDG Desktop Portal | Linux desktop permissions | Candidate |
| AMB-C174 | zbus | Linux D-Bus communication | Candidate |
| R022 baseline | Tkinter | Functional desktop experiment | Temporary |

### Technology references

| Technology | Repository |
|---|---|
| Tauri | [tauri-apps/tauri](https://github.com/tauri-apps/tauri?utm_source=chatgpt.com) |
| Electron | [electron/electron](https://github.com/electron/electron?utm_source=chatgpt.com) |
| Wails | [wailsapp/wails](https://github.com/wailsapp/wails?utm_source=chatgpt.com) |
| tray-icon | [tauri-apps/tray-icon](https://github.com/tauri-apps/tray-icon?utm_source=chatgpt.com) |
| global-hotkey | [tauri-apps/global-hotkey](https://github.com/tauri-apps/global-hotkey?utm_source=chatgpt.com) |
| XDG Desktop Portal | [flatpak/xdg-desktop-portal](https://github.com/flatpak/xdg-desktop-portal?utm_source=chatgpt.com) |

### Actual implementation decision

The build environment has Python, Tkinter and Xvfb available, but Cargo is unavailable.

Rather than claiming an untested Tauri implementation, I created an executable Tkinter baseline and tested it against the existing daemon.

**Tkinter is not replacing Tauri as the leading production candidate.**

The temporary implementation establishes the desktop interaction contract independently of the eventual presentation framework.

---

## 07. Target Production Desktop Stack

| Layer | Proposed technology |
|---|---|
| Native desktop shell | Tauri |
| Native integration | Rust |
| Presentation | React |
| Frontend language | TypeScript |
| System tray | Tauri tray integration |
| Global activation | Native shortcut integration |
| Linux permissions | XDG Desktop Portal |
| Local communication | Unix domain socket |
| Background daemon | Python initially |
| Canonical persistence | SQLite |
| Voice worker | Independent speech pipeline |

```mermaid
flowchart TB
    subgraph SHELL[Tauri Desktop Shell]
        REACT[React and TypeScript]
        BRIDGE[Typed Rust Commands]
        TRAY[Native Tray]
        HOTKEY[Global Shortcut]

        TRAY --> REACT
        HOTKEY --> REACT
        REACT --> BRIDGE
    end

    BRIDGE --> IPC[Authenticated Local IPC]
    IPC --> DAEMON[AMBIOS Daemon]

    DAEMON --> DTK[Durable Kernel]
    DAEMON --> GOV[Governance]
    DAEMON --> WORKFORCE[Workforce]
    DAEMON --> VOICE[Voice Worker]
```

The future WebView should not receive unrestricted filesystem, terminal or network privileges.

---

## 08. Desktop Communication Contract

The desktop client communicates using a narrow operation allowlist.

| Operation | Purpose |
|---|---|
| `submit` | Delegate an assignment |
| `tasks` | Retrieve assignment list |
| `health` | Inspect daemon availability and emergency state |
| `cancel` | Cancel selected assignment |
| `artifacts` | Retrieve deliverables |
| `stop` | Activate persistent emergency stop |

The desktop does not directly open the SQLite database.

It also does not expose arbitrary shell commands, manual worker claiming or unrestricted execution requests.

### Assignment submission

```json
{
  "op": "submit",
  "key": "<unique-request-key>",
  "objective": "Investigate repository architecture"
}
```

### Health inspection

```json
{
  "op": "health"
}
```

### Artifact retrieval

```json
{
  "op": "artifacts",
  "task": "<task-id>"
}
```

The client applies a five-second socket timeout and a one-megabyte response-size limit.

---

## 09. Independent Desktop Lifecycle

```mermaid
sequenceDiagram
    participant H as Human
    participant UI as Desktop
    participant D as Daemon
    participant W as Worker

    H->>UI: Delegate assignment
    UI->>D: Submit objective
    D-->>UI: Assignment identifier
    D->>W: Dispatch worker

    H->>UI: Close desktop

    Note over D,W: Background execution continues

    W-->>D: Return fixture result
    D->>D: Persist completion

    H->>UI: Reopen desktop
    UI->>D: Retrieve assignments
    D-->>UI: Completed assignment
```

### Qualification

| Behavior | Evidence |
|---|---|
| Desktop can submit through IPC | Tested |
| Daemon continues without submitting client | Tested |
| GUI closes without terminating daemon | Tested |
| New client can retrieve completed artifact | Tested |
| Native tray remains after HUD closure | Pending |
| Daemon survives operating-system logout | Pending |
| Daemon automatically starts after login | Pending |
| Desktop reconnects after daemon restart | Not independently tested |

The daemon must be started separately in this prototype.

---

## 10. Ambient HUD Product Specification

The production HUD should prioritize fast interaction rather than presenting every internal component.

### Proposed interaction hierarchy

| Region | Responsibility |
|---|---|
| Presence indicator | Listening, working, available or stopped |
| Conversation input | Text and voice delegation |
| Active assignments | Concise background work overview |
| Attention area | Approvals and required interventions |
| Recent deliverables | Completed work |
| Expand control | Open detailed workforce dashboard |

### Proposed HUD configuration

| Property | Initial target |
|---|---|
| Default placement | Bottom-right desktop region |
| Activation | Configurable keyboard shortcut |
| Default width | 420–480 pixels |
| Visibility | On demand |
| Always-on-top | Configurable |
| Focus stealing | Avoid during background execution |
| Theme | System-aware |
| Animation | Minimal |
| Microphone state | Explicitly visible |
| Emergency control | Immediately accessible |

These are proposed interface decisions, not properties of the current Tkinter window.

---

## 11. Human Attention Management

A persistent AI workforce must not continuously interrupt the human.

| Priority | Classification | Intended behavior |
|---|---|---|
| P0 | Critical security or execution issue | Immediate interruption |
| P1 | Human authorization required | Visible approval card |
| P2 | Important completion or failure | Desktop notification |
| P3 | Routine progress | HUD and dashboard |
| P4 | Diagnostic information | Logs and execution history |

### Example

| Workforce event | Intended response |
|---|---|
| Researcher starts investigation | Silent status update |
| Reviewer requests revision | Silent internal coordination |
| Assignment requires external credentials | Human authorization |
| Worker encounters recoverable failure | Internal recovery |
| Verified report becomes available | Completion notification |
| Unauthorized resource request detected | Security event |
| Emergency stop activated | Immediate visible status |

This subsystem remains a product specification. Native notification routing is not implemented in R022.

---

## 12. Desktop Security Boundaries

The graphical interface is not the security authority.

```mermaid
flowchart LR
    HUMAN[Human]
    UI[Desktop Interface]
    IPC[Controller IPC]
    GOV[Governance Kernel]
    EXEC[Execution Gateway]

    HUMAN --> UI
    UI --> IPC
    IPC --> GOV
    GOV --> EXEC
```

| Security requirement | Current status |
|---|---|
| No direct database access from UI | Implemented |
| Narrow desktop operation allowlist | Implemented |
| No arbitrary command interface | Implemented |
| Server-side peer UID verification | Inherited |
| Human confirmation before stop | Implemented |
| Human confirmation before cancellation | Implemented |
| Persistent stop state | Inherited |
| Application-specific authentication | Pending |
| Hardware-backed human authorization | Pending |
| Untrusted WebView containment | Pending |
| Independent OS worker isolation | Pending |

The same-user trust limitation from earlier releases remains unresolved.

The current emergency button can also be delayed by an in-flight IPC request. It is therefore not a qualified production emergency interface.

---

## 13. Actual Automated Test Results

All five new desktop tests were executed successfully against a real daemon process.

| Test | Verification | Result |
|---|---|---|
| `test_background` | Assignment completes independently of submitting client | PASS |
| `test_gui` | Actual Tk widgets submit an assignment and close without stopping daemon | PASS |
| `test_idempotent` | Repeated request key returns the same assignment | PASS |
| `test_restricted` | Desktop rejects unsupported execution operations | PASS |
| `test_stop` | Persistent stop prevents subsequent submissions | PASS |

Actual execution output:

```text
test_background ... ok
test_gui ... ok
test_idempotent ... ok
test_restricted ... ok
test_stop ... ok

----------------------------------------------------------------------
Ran 5 tests in 9.404s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 5 |
| Tests passed | 5 |
| Tests failed | 0 |
| Execution duration | 9.404 seconds |
| Real daemon subprocess | Yes |
| Actual GUI widgets | Yes |
| Virtual display | Xvfb |
| Physical desktop qualification | No |
| API expenditure | $0 |

:chatgpt-content-reference{index="14"}

The GUI was executed on a virtual X11 display. No manual visual usability evaluation or physical workstation testing was performed.

---

## 14. Running the Desktop Prototype

Extract the R022 package on Ubuntu.

### Terminal 1 — Start AMBIOS

```bash
cd ambios-r022

python3 experiments/FE-005/v4/unified.py \
  serve /tmp/ambios-r022-private
```

### Terminal 2 — Launch desktop interface

```bash
cd ambios-r022

python3 experiments/FE-002/desktop.py \
  /tmp/ambios-r022-private
```

Python with Tkinter support is required. On Ubuntu, if Tkinter is missing:

```bash
sudo apt install python3-tk
```

### Available desktop interactions

| Control | Behavior |
|---|---|
| Delegate assignment | Submit objective to daemon |
| Refresh | Retrieve current assignments |
| Cancel selected | Cancel selected assignment |
| View artifact | Display stored simulation output |
| Emergency stop | Persistently disable experimental execution |
| Close window | Close interface without stopping daemon |

**Important:** The submitted assignment currently executes a deterministic simulation. It does not perform real AI research.

Use a fresh private runtime directory for experimentation. Emergency stop persists in that directory's database and has no reset endpoint.

---

## 15. Updated Repository Structure

```text
ambios-r022/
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
    ├── FE-002/
    │   ├── README.md
    │   ├── desktop.py
    │   ├── test_desktop.py
    │   └── results.txt
    │
    ├── FE-003/
    │   └── Native intelligence harness
    │
    ├── FE-004/
    │   └── Durable Task Kernel
    │
    ├── FE-005/
    │   └── Governance and execution
    │
    └── FE-008/
        └── Workforce coordination
```

All previous experimental implementations remain preserved.

---

## 16. Cumulative Experimental Evidence

| Release | Experiment | Recorded passing tests |
|---|---|---:|
| R014 | Initial Durable Kernel | 5 |
| R015 | Durable Kernel v2 | 10 |
| R016 | Governance Kernel | 13 |
| R017 | Local IPC integration | 7 |
| R018 | Execution Supervisor | 8 |
| R019 | Unified Controller | 6 |
| R020 | Native Intelligence Harness | 10 |
| R021 | Workforce Coordination | 10 |
| R022 | Desktop Interaction | 5 |
| **Total historical test cases** | | **74** |

Only the five new desktop tests were executed during R022. The cumulative count represents historical experimental results, not a fresh combined regression run.

---

## 17. Workstation Resource Targets

For the intended ambient experience, AMBIOS should remain lightweight while you are gaming, developing software or performing other workstation activities.

| Resource | Proposed target |
|---|---:|
| Idle desktop shell memory | ≤100 MiB |
| Idle daemon and shell memory | ≤250 MiB |
| Idle CPU utilization | ≤2% |
| HUD activation latency | P95 ≤250 ms |
| Local status retrieval | P95 ≤250 ms |
| Validated assignment acknowledgement | P95 ≤500 ms |
| Reserved system memory headroom | 4 GiB |
| Idle microphone processing | Local only |
| Resident local LLMs | 1 initially |

These targets exclude active model inference and execution workers where applicable.

None of these resource targets has been benchmarked during R022.

---

## 18. Feasibility Experiment Dashboard

| ID | Experiment | Status |
|---|---|---|
| FE-001 | Hardware environment | 🟡 Prepared |
| FE-002 | Desktop tray and daemon | 🟡 GUI baseline tested |
| FE-003 | Native agent harness | 🟡 Mock baseline tested |
| FE-004 | Durable Task Kernel | 🟢 Prototype tested |
| FE-005 | Governance and isolation | 🟡 Partial integration |
| FE-006 | Voice pipeline | 🔵 Next |
| FE-007 | Independent lifecycles | 🟡 Desktop lifecycle tested |
| FE-008 | Workforce effectiveness | 🟡 Deterministic baseline tested |
| FE-009 | External runtime integration | ⚪ Pending |
| FE-010 | Independent computer execution | ⚪ Pending |
| FE-011 | Browser isolation | ⚪ Pending |
| FE-012 | AMD inference | ⚪ Pending |
| FE-013 | Workstation coexistence | ⚪ Pending |
| FE-014 | Crash recovery | 🟡 Partial evidence |
| FE-015 | Emergency stop | 🟡 Trusted-worker prototype |
| FE-016 | Context isolation | 🟡 Application-level prototype |
| FE-017 | Integrated vertical slice | ⚪ Pending |
| FE-018 | Extended reliability | ⚪ Pending |

---

## 19. Limitations,
