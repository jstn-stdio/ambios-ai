---
source_id: "AMB-R036"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-038-bbb2165b-ec2d-4543-babf-eeabfe32122a.md"
release_id: "R036"
---

# AMBIOS AI — AMB-R036
## Ambient Desktop Presence, Floating HUD & System Integration

**Project stage:** Personal Workforce MVP  
**Phase status:** Architecture and implementation specification  
**Latest implemented release:** R034 — Foundation v0.21  
**Outstanding implementation:** R035 Physical Voice Gateway

R036 defines how AMBIOS should exist within your operating system without behaving like a conventional application that you must constantly open, navigate and monitor.

The objective is **persistent accessibility without persistent distraction**.

---

## 01. Ambient Presence Architecture

AMBIOS should operate through five interconnected interfaces.

| Interface | Responsibility |
|---|---|
| System Tray | Persistent access and runtime status |
| Floating HUD | Immediate conversation and delegation |
| Global Activation | Keyboard and microphone activation |
| Command Center | Workforce management and configuration |
| Notification Overlay | Completion events and authorization requests |

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph PRESENCE[AMBIOS Ambient Presence]
        TRAY[System Tray]
        HUD[Floating HUD]
        HOTKEY[Global Activation]
        CENTER[Command Center]
        NOTIFY[Notification Overlay]
    end

    HUMAN --> HOTKEY
    HUMAN --> TRAY
    HOTKEY --> HUD
    TRAY --> CENTER

    HUD --> CIG[Conversation Gateway]
    HUD --> VOICE[Voice Gateway]
    CENTER --> IPC[Canonical IPC]
    CIG --> IPC
    VOICE --> CIG

    IPC --> CORE[AMBIOS Daemon]

    CORE --> WORKFORCE[Personal AI Workforce]
    CORE --> EVENTS[Canonical Events]

    EVENTS --> TRAY
    EVENTS --> HUD
    EVENTS --> NOTIFY
    EVENTS --> CENTER
```

The desktop application is a presentation and control layer. The daemon remains responsible for execution, governance and durable state.

---

## 02. Desktop Technology Selection

| Technology | Responsibility | Decision |
|---|---|---|
| Tauri 2 | Native desktop shell | Primary candidate |
| Rust | Native OS integration | Primary candidate |
| React | Desktop interface | Adopt provisionally |
| TypeScript | Typed frontend contracts | Adopt provisionally |
| Tailwind CSS | Interface styling | Candidate |
| Zustand | Ephemeral interface state | Candidate |
| SQLite | Canonical durable state | Retain |
| Unix domain sockets | Linux daemon communication | Retain |
| PipeWire | Audio integration | Qualify |
| systemd user service | Persistent daemon lifecycle | Qualify |
| Electron | Desktop fallback | Conditional |

### Why Tauri?

AMBIOS should remain available throughout the day without unnecessarily consuming workstation resources.

Tauri is a suitable candidate because it supports native integration through Rust while using the operating system's webview for interface rendering.

However, lower resource consumption is a hypothesis that must be measured against the actual application.

| Evaluation criterion | Weight |
|---|---:|
| Idle memory consumption | 20% |
| Native OS integration | 20% |
| Security boundaries | 20% |
| Cross-platform portability | 15% |
| Interface responsiveness | 10% |
| Maintainability | 10% |
| Ecosystem maturity | 5% |

References: [Tauri](https://v2.tauri.app/?utm_source=chatgpt.com) · [Electron](https://www.electronjs.org/?utm_source=chatgpt.com)

---

## 03. Interface Architecture

AMBIOS should use progressive disclosure. Most interactions should not require opening the full Command Center.

| Surface | Usage frequency | Complexity |
|---|---|---|
| System Tray | Persistent | Minimal |
| Floating HUD | Frequent | Low |
| Authorization Card | Conditional | Low |
| Notification Overlay | Event-driven | Minimal |
| Command Center | Occasional | High |
| Diagnostic Console | Exceptional | Technical |

### Surface hierarchy

```text
AMBIOS
│
├── Ambient Layer
│   ├── System Tray
│   ├── Floating HUD
│   ├── Voice Indicator
│   └── Notifications
│
├── Operational Layer
│   ├── Active Assignments
│   ├── Workforce
│   ├── Approvals
│   └── Deliverables
│
└── Administration Layer
    ├── Intelligence Providers
    ├── Capability Contracts
    ├── Memory
    ├── Resource Policies
    ├── Connected Devices
    └── Diagnostics
```

---

## 04. Floating HUD

The floating HUD should become the primary human-facing interface.

Unlike a conventional chatbot window, it should appear when needed and disappear when dismissed without affecting background execution.

### HUD states

| State | Visual behavior |
|---|---|
| Hidden | No visible interface |
| Ready | Compact activation surface |
| Listening | Microphone activity indicator |
| Transcribing | Recognition status |
| Thinking | Conversational processing indicator |
| Speaking | Audio playback indicator |
| Awaiting approval | Actionable authorization card |
| Working | Compact background assignment status |
| Completed | Deliverable notification |
| Error | Concise actionable error |
| Emergency | Persistent stop-state indicator |

```mermaid
stateDiagram-v2
    [*] --> Hidden
    Hidden --> Ready: Activation
    Ready --> Listening
    Listening --> Transcribing
    Transcribing --> Thinking

    Thinking --> Speaking
    Thinking --> AwaitingApproval
    AwaitingApproval --> Working: Authorized
    AwaitingApproval --> Ready: Declined

    Speaking --> Ready
    Working --> Completed
    Completed --> Ready

    Ready --> Hidden: Dismiss
    Working --> Hidden: Dismiss

    Listening --> Error
    Thinking --> Error
    Error --> Ready
```

Dismissing the HUD must not terminate an accepted assignment.

---

## 05. Proposed Visual Identity

For AMBIOS, I would retain its monochromatic interlocking brand identity and develop an interface that feels more like an operating-system utility than a typical AI chatbot.

image_group{"query":["minimal monochrome floating desktop AI assistant HUD interface","macOS spotlight raycast dark floating command palette","minimal voice assistant waveform black white UI","dark mission control agent dashboard minimal interface"],"layout":"carousel","aspect_ratio":"16:9"}

These are visual references, not implemented AMBIOS designs.

### Design tokens

| Token | Proposed value |
|---|---|
| Background | `#09090B` |
| Surface | `#111113` |
| Elevated surface | `#18181B` |
| Primary text | `#FAFAFA` |
| Secondary text | `#A1A1AA` |
| Border | `#27272A` |
| Active intelligence | `#818CF8` |
| Successful completion | `#22C55E` |
| Authorization required | `#F59E0B` |
| Emergency | `#EF4444` |
| Typography | Inter / system sans-serif |
| Technical typography | JetBrains Mono |
| Corner radius | 12–16px |

The interface should avoid excessive gradients, decorative animations and persistent visual noise.

---

## 06. System Tray

The system tray represents AMBIOS's persistent operating presence.

| Runtime state | Tray representation |
|---|---|
| Daemon unavailable | Disconnected |
| Ready | Standard AMBIOS mark |
| Assignment running | Activity indicator |
| Listening | Microphone indicator |
| Approval pending | Amber indicator |
| Assignment failed | Warning indicator |
| Emergency stopped | Red indicator |

### Proposed tray menu

```text
AMBIOS AI
────────────────────────
● Runtime connected

Open AMBIOS
Open Command Center

Active assignments       2
Pending approvals        1

────────────────────────
Voice activation
Privacy mode
Focus mode
Gaming mode

────────────────────────
Emergency stop
Settings
Quit interface
```

**Quit interface** and **Stop AMBIOS runtime** must remain distinct operations.

---

## 07. Global Activation Controls

The following are proposed default bindings.

| Shortcut | Operation |
|---|---|
| `Ctrl + Space` | Toggle floating HUD |
| `Ctrl + Shift + Space` | Push-to-talk |
| `Esc` | Dismiss HUD or interrupt playback |
| `Ctrl + Shift + A` | Open Command Center |
| `Ctrl + Shift + Esc` | Request emergency stop |

All shortcuts should be configurable.

Linux desktop environments and existing applications may reserve these combinations. AMBIOS must detect registration failures rather than silently claiming that a shortcut works.

### Activation priority

```mermaid
flowchart TD
    INPUT[Human Input]
    CLASSIFY{Activation Type}

    INPUT --> CLASSIFY

    CLASSIFY --> EMERGENCY[Emergency Control]
    CLASSIFY --> INTERRUPT[Playback Interruption]
    CLASSIFY --> VOICE[Voice Activation]
    CLASSIFY --> HUD[HUD Activation]

    EMERGENCY --> CORE[Canonical Daemon]
    INTERRUPT --> PLAYER[Audio Playback]
    VOICE --> CAPTURE[Microphone]
    HUD --> WINDOW[Floating Interface]
```

Emergency control should not depend on the conversational model.

---

## 08. Command Center

The Command Center is the full management interface for AMBIOS.

### Navigation structure

| Section | Responsibility |
|---|---|
| Overview | Runtime health and active workload |
| Workforce | Specialist profiles and execution status |
| Assignments | Queued, running and historical work |
| Approvals | Pending capability authorization |
| Deliverables | Accepted artifacts and reports |
| Memory | Governed retained information |
| Capabilities | Tools, contracts and resource permissions |
| Intelligence | Models and inference providers |
| Devices | Connected workstation and companion devices |
| Resources | CPU, RAM, GPU and workload policies |
| Activity | Canonical operational events |
| Settings | Application configuration |

### Dashboard concept

```text
┌─────────────────────────────────────────────────────────────┐
│ AMBIOS AI                         ● Runtime Connected       │
├───────────────┬─────────────────────────────────────────────┤
│ Overview      │                                             │
│ Workforce     │  Active       Completed       Approvals     │
│ Assignments   │     2             12               1        │
│ Approvals     │                                             │
│ Deliverables  ├─────────────────────────────────────────────┤
│ Memory        │                                             │
│ Capabilities  │  ACTIVE WORKFORCE                           │
│ Intelligence  │                                             │
│ Devices       │  Researcher    Investigating repository     │
│ Resources     │  Reviewer      Awaiting evidence            │
│ Activity      │  Engineer      Idle                         │
│ Settings      │                                             │
│               ├─────────────────────────────────────────────┤
│               │  SYSTEM RESOURCES                           │
│               │  CPU     RAM     VRAM     Inference         │
│               │                                             │
│ Emergency     │  RECENT ACTIVITY                            │
└───────────────┴─────────────────────────────────────────────┘
```

All displayed workforce and resource states must originate from authoritative runtime data. The frontend should not fabricate agent activity or progress percentages.

---

## 09. Authorization Cards

Authorization cards are where the original AMBIOS WebMCP switchboard concept becomes part of the broader personal workforce.

Instead of granting an agent unrestricted access, the human authorizes a specific operation.

### Proposed authorization card

```text
┌─────────────────────────────────────────┐
│ AMBIOS — Authorization Required         │
│                                         │
│ Researcher requests repository access.  │
│                                         │
│ Objective                               │
│ Investigate application architecture    │
│                                         │
│ Capability                              │
│ repository.inspect                      │
│                                         │
│ Resources                               │
│ /projects/example/README.md             │
│ /projects/example/src/main.py           │
│                                         │
│ Permissions                             │
│ ✓ Read selected files                   │
│ ✗ Modify files                          │
│ ✗ Execute commands                      │
│ ✗ External data transfer                │
│                                         │
│ [View contract]                         │
│                                         │
│ [Deny]                [Authorize once]   │
└─────────────────────────────────────────┘
```

### Approval properties

| Property | Requirement |
|---|---|
| Objective | Visible |
| Requested capability | Visible |
| Resource scope | Visible |
| Data transfer destination | Visible |
| Estimated cost | Visible when applicable |
| Expiration | Explicit |
| Approval reuse | Denied by default |
| Contract modification | Requires new approval |
| Sensitive operations | Stronger authentication |
| Model-generated authorization | Prohibited |

The desktop confirmation should eventually bind to an immutable authorization digest rather than merely returning a Boolean.

---

## 10. Desktop Security Boundary

The frontend must not become an unrestricted execution interface.

```mermaid
flowchart TB
    WEBVIEW[React WebView]
    BRIDGE[Typed Tauri Commands]
    VALIDATE[Request Validation]
    IPC[Authenticated Local IPC]
    CORE[Canonical Daemon]
    GOV[Capability Gateway]
    WORKER[Managed Worker]

    WEBVIEW --> BRIDGE
    BRIDGE --> VALIDATE
    VALIDATE --> IPC
    IPC --> CORE
    CORE --> GOV
    GOV --> WORKER

    WEBVIEW -. Denied .-> SHELL[Arbitrary Shell]
    WEBVIEW -. Denied .-> FILES[Unrestricted Filesystem]
    WEBVIEW -. Denied .-> SECRETS[Host Credentials]
```

### Proposed Tauri command allowlist

| Command | Purpose |
|---|---|
| `get_runtime_health` | Runtime status |
| `list_assignments` | Assignment records |
| `get_assignment` | Assignment details |
| `submit_authorized_assignment` | Governed submission |
| `cancel_assignment` | Scoped cancellation |
| `get_artifact` | Retrieve deliverable |
| `list_pending_approvals` | Authorization requests |
| `respond_to_approval` | Explicit authorization decision |
| `start_voice_capture` | Explicit recording |
| `stop_voice_capture` | End recording |
| `interrupt_playback` | Stop speech |
| `emergency_stop` | Stop managed execution |

No generic `execute_shell`, `read_any_file` or `invoke_any_tool` command should be exposed.

---

## 11. Linux Desktop Compatibility

Your Ubuntu workstation should remain the initial qualification environment.

| Integration | Ubuntu X11 | Ubuntu Wayland |
|---|---|---|
| Floating windows | Candidate | Candidate |
| Global shortcuts | Qualify | Compositor/portal dependent |
| System tray | Desktop dependent | Desktop dependent |
| Microphone access | PipeWire/ALSA | PipeWire/ALSA |
| Notifications | Desktop integration | Desktop integration |
| Screen capture | Explicit authorization | Portal-mediated |
| Independent background daemon | systemd user service | systemd user service |
| Arbitrary desktop automation | Disabled initially | Disabled initially |

Wayland restrictions should be treated as security boundaries, not obstacles to bypass.

References: [XDG Desktop Portal](https://flatpak.github.io/xdg-desktop-portal/?utm_source=chatgpt.com) · [PipeWire](https://pipewire.org/?utm_source=chatgpt.com)

---

## 12. Persistent Daemon Lifecycle

AMBIOS should not require manually opening a terminal and launching its daemon every time the computer starts.

### Proposed lifecycle

```mermaid
flowchart TD
    LOGIN[User Login]
    SYSTEMD[systemd User Service]
    DAEMON[AMBIOS Daemon]
    RECOVERY[Startup Reconciliation]
    READY[Runtime Ready]
    DESKTOP[Desktop Interface]

    LOGIN --> SYSTEMD
    SYSTEMD --> DAEMON
    DAEMON --> RECOVERY
    RECOVERY --> READY
    DESKTOP --> READY

    DESKTOP --> CLOSE[Interface Closed]
    CLOSE --> READY
```

### Draft systemd service

```ini
[Unit]
Description=AMBIOS AI Personal Workforce Runtime
After=default.target

[Service]
Type=simple
ExecStart=%h/.local/share/ambios/venv/bin/python %h/.local/share/ambios/services/core/ambiosd.py serve %t/ambios
Restart=on-failure
RestartSec=3
UMask=0077
NoNewPrivileges=true

[Install]
WantedBy=default.target
```

This is a proposed deployment template. Installation paths, service permissions, recovery behavior and compatibility with future sandboxing require testing.

| Event | Intended behavior |
|---|---|
| Desktop interface closes | Daemon continues |
| Desktop interface crashes | Daemon continues |
| Inference provider crashes | Assignment fails or defers safely |
| Daemon crashes | Service restarts and reconciles |
| Computer sleeps | Local execution pauses |
| Computer shuts down | Local execution stops |
| Emergency stop | Persistent stop state remains active |

Automatic service restart must not override a persistent emergency-stop latch.

---

## 13. Workstation Resource Management

For your Ryzen 7 5700X, RX 6700 XT and 16 GB RAM configuration, AMBIOS should prioritize coexistence with human applications.

| Component | Proposed idle target |
|---|---:|
| Desktop shell | ≤100 MiB RAM |
| Core daemon | ≤150 MiB RAM |
| Combined core and shell | ≤250 MiB RAM |
| Combined idle CPU | ≤2% |
| HUD activation P95 | ≤250 ms |
| Local status request P95 | ≤250 ms |
| Playback interruption P95 | ≤300 ms |
| Idle GPU allocation by shell | Minimal |

These targets exclude resident inference models and active execution workers. They have not been measured.

### Resource policies

| Mode | Desktop | Intelligence | Workforce |
|---|---|---|---|
| Normal | Available | Balanced | Enabled |
| Focus | Minimal notifications | Foreground priority | Reduced |
| Gaming | Lightweight | Restricted GPU usage | Deferred where necessary |
| Idle | Available | Increased budget | Increased budget |
| Privacy | Local interfaces | Local-only policy | Restricted transfer |
| Emergency | Control interface only | No new work | Stopped |

---

## 14. Proposed Repository Structure

```text
ambios-ai/
├── apps/
│   ├── desktop/
│   │   ├── src/
│   │   │   ├── components/
│   │   │   ├── surfaces/
│   │   │   │   ├── hud/
│   │   │   │   ├── approvals/
│   │   │   │   ├── notifications/
│   │   │   │   └── command-center/
│   │   │   ├── features/
│   │   │   │   ├── workforce/
│   │   │   │   ├── assignments/
│   │   │   │   ├── intelligence/
│   │   │   │   └── resources/
│   │   │   ├── hooks/
│   │   │   ├── stores/
│   │   │   ├── contracts/
│   │   │   └── styles/
│   │   │
│   │   └── src-tauri/
│   │       ├── src/
│   │       │   ├── commands/
│   │       │   ├── ipc/
│   │       │   ├── tray/
│   │       │   ├── windows/
│   │       │   ├── shortcuts/
│   │       │   └── main.rs
│   │       ├── capabilities/
│   │       ├── Cargo.toml
│   │       └── tauri.conf.json
│   │
│   └── companion/              # Deferred
│
├── services/
│   ├── core/
│   └── voice/
│
├── packages/
│   ├── contracts/
│   └── ui/
│
├── deployment/
│   └── linux/
│       └── ambios.service
│
├── benchmarks/
│   └── desktop/
│
├── experiments/
└── docs/
```

This is the target structure, not a claim that these files have been created.

---

## 15. Desktop Qualification Plan

| Test ID | Scenario | Acceptance condition |
|---|---|---|
| AD-T001 | Launch desktop | Connect to canonical daemon |
| AD-T002 | Tray activation | Open requested interface |
| AD-T003 | Global shortcut | Display HUD |
| AD-T004 | Shortcut conflict | Report registration failure |
| AD-T005 | HUD dismissal | Background assignment continues |
| AD-T006 | Desktop crash | Daemon remains operational |
| AD-T007 | Daemon unavailable | Display actual disconnected state |
| AD-T008 | Daemon restart | Reconnect without duplicate assignments |
| AD-T009 | Approval declined | No execution dispatched |
| AD-T010 | Approval accepted | Exact authorized contract submitted |
| AD-T011 | Unauthorized frontend command | Request rejected |
| AD-T012 | Notification received | Display canonical terminal event |
| AD-T013 | Voice activation | Capture only after explicit activation |
| AD-T014 | Playback interrupted | Assignment remains unaffected |
