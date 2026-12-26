---
source_id: "AMB-R050"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-023-bbb21111-3309-4597-9f55-c612bea441b1.md"
release_id: "R050"
---

# AMBIOS AI — AMB-R050
## Linux Packaging & Private Alpha Preparation

| Metadata | Status |
|---|---|
| Release ID | `AMB-R050` |
| Previous release | R049 |
| Work packages | WP-016 / WP-017 preparation |
| Unified application launcher | 🟢 Implemented |
| Linux user installer | 🟢 Implemented |
| Systemd user service | 🟢 Configuration implemented |
| Central runtime configuration | 🟢 Tested |
| XDG-compatible storage | 🟢 Implemented |
| Emergency stop command | 🟢 Tested |
| Fresh automated tests | **3/3 passed** |
| Release archive | ✅ Integrity verified |
| Physical workstation qualification | 🟡 Pending |
| Private alpha readiness | 🟡 Candidate |
| External API expenditure | $0 |

R050 completes the packaging milestone of our initial implementation roadmap.

AMBIOS now has a unified application launcher, Linux installation helpers, persistent application directories, service configuration, workstation diagnostics and an operational emergency stop command.

The priority following this release is **actual workstation qualification rather than creating additional disconnected subsystems.**

---

# 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

This is the complete accumulated project, including the previous R049 implementation and the new packaging subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Unified launcher | :chatgpt-content-reference{index="3"} |
| Linux installer | :chatgpt-content-reference{index="4"} |
| Packaging tests | :chatgpt-content-reference{index="5"} |
| Actual test results | :chatgpt-content-reference{index="6"} |
| Installation and qualification guide | :chatgpt-content-reference{index="7"} |
| Project roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

# 02. Consolidated Application Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph INTERFACE[Ambient Interaction]
        HUD[Desktop HUD]
        VOICE[Voice Gateway]
        CLI[Command Line]
    end

    subgraph LIFECYCLE[Application Lifecycle]
        LAUNCH[Unified Launcher]
        SYSTEMD[Systemd User Service]
        CONFIG[Runtime Configuration]
        DIAG[Workstation Diagnostics]
    end

    subgraph CONTROL[AMBIOS Control Plane]
        DAEMON[Canonical Daemon]
        GOV[Capability Gateway]
        KERNEL[Durable Task Kernel]
        SUP[Execution Supervisor]
        STOP[Emergency Stop]
    end

    subgraph WORKFORCE[Logical AI Workforce]
        COS[Chief of Staff]
        RES[Research Specialist]
        REV[Quality Reviewer]
    end

    subgraph KNOWLEDGE[Organizational Knowledge]
        MEMORY[Memory Kernel]
        FTS[FTS5 Retrieval]
        CTX[Context Broker]
        ART[Accepted Artifacts]
    end

    HUMAN --> HUD
    HUMAN --> VOICE
    HUMAN --> CLI

    LAUNCH --> HUD
    LAUNCH --> CLI
    LAUNCH --> DIAG
    CONFIG --> LAUNCH
    SYSTEMD --> DAEMON

    HUD --> DAEMON
    VOICE --> DAEMON
    CLI --> DAEMON

    DAEMON --> GOV
    DAEMON --> KERNEL
    DAEMON --> SUP
    STOP --> DAEMON

    SUP --> COS
    COS --> RES
    RES --> REV
    REV --> ART

    ART -->|Explicit retention| MEMORY
    MEMORY --> FTS
    FTS --> CTX
    CTX -->|Operator retrieval| DAEMON
```

The application lifecycle layer introduced in R050 makes the existing AMBIOS implementation easier to install, launch, inspect and manage.

It does not introduce new autonomous reasoning capabilities.

---

# 03. Packaging Implementation Coverage

| ID | Component | R050 status |
|---|---|---|
| PKG-001 | Unified AMBIOS launcher | 🟢 Implemented |
| PKG-002 | Linux installation helper | 🟢 Implemented |
| PKG-003 | Safe uninstallation | 🟡 Manual removal checklist |
| PKG-004 | Systemd user service | 🟡 Generated configuration |
| PKG-005 | XDG-compatible directories | 🟢 Implemented |
| PKG-006 | Central runtime configuration | 🟢 Implemented |
| PKG-007 | Workstation diagnostic command | 🟢 Integrated launcher |
| PKG-008 | Provider configuration validation | 🟢 Tested |
| PKG-009 | Health command | 🟢 Tested |
| PKG-010 | Desktop application launcher | 🟡 Generated configuration |
| PKG-011 | Emergency stop command | 🟢 Tested |
| PKG-012 | Private alpha acceptance checklist | 🟢 Documented |
| PKG-013 | Backup and restore | 🟡 Documented, untested |
| PKG-014 | Release checksum | 🟢 Generated |
| PKG-015 | Installation and lifecycle tests | 🟡 Launcher lifecycle tested |
| PKG-016 | Physical workstation qualification guide | 🟢 Documented |

---

# 04. Unified AMBIOS Launcher

Previously, interacting with AMBIOS required directly invoking different Python modules.

R050 introduces a common application entry point:

```bash
python3 packaging/launch.py
```

### Supported commands

| Command | Responsibility |
|---|---|
| `serve` | Start canonical daemon |
| `hud` | Open ambient desktop interface |
| `cli` | Open conversational command-line interface |
| `health` | Inspect daemon health and execution assurance |
| `diagnose` | Inspect workstation capabilities |
| `isolation` | Execute isolation qualification probe |
| `stop --confirm-stop` | Activate persistent emergency stop |

### Application lifecycle

```mermaid
flowchart LR
    LAUNCH[AMBIOS Launcher]
    COMMAND{Selected Command}

    LAUNCH --> COMMAND

    COMMAND --> SERVE[Daemon]
    COMMAND --> HUD[Ambient HUD]
    COMMAND --> CLI[CLI]
    COMMAND --> HEALTH[Health]
    COMMAND --> DIAG[Diagnostics]
    COMMAND --> ISO[Isolation Probe]
    COMMAND --> STOP[Emergency Stop]
```

The launcher reuses the existing implementations rather than introducing another orchestration runtime.

---

# 05. Linux Application Storage

R050 adopts the XDG directory convention for persistent user-level application data.

```text
~/.local/share/ambios/
├── r050/
│   ├── packaging/
│   ├── services/
│   ├── experiments/
│   └── qualification/
│
└── runtime/
    ├── control.db
    ├── control.db.memory
    ├── control.sock
    └── daemon.lock

~/.config/ambios/
└── config.json

~/.config/systemd/user/
└── ambios.service

~/.local/share/applications/
└── ambios.desktop
```

SQLite may also create additional database sidecar files during operation.

| Storage category | Responsibility |
|---|---|
| Installed application | Versioned application source |
| Runtime directory | Durable assignments and operational state |
| Memory database | Retained organizational knowledge |
| Configuration directory | Local provider and voice settings |
| Systemd directory | Background daemon lifecycle |
| Applications directory | Desktop application launcher |

### Security defaults

| Property | Configuration |
|---|---|
| Application execution | Normal user |
| Private application directories | `0700` |
| Default file creation mask | `0077` |
| Root execution through installer | Rejected |
| Automatic external transmission | Disabled |
| Automatic model downloads | Disabled |
| Automatic service activation | Disabled |
| Automatic user-data deletion | Disabled |

These permissions protect against ordinary access by other local users. They do not independently isolate AMBIOS from other processes running under the same user identity.

---

# 06. Installing AMBIOS on Ubuntu

The following is the intended installation procedure for your Ubuntu workstation. Actual installation on that workstation remains to be qualified.

## Step 1 — Install basic prerequisites

```bash
sudo apt update
sudo apt install python3 python3-tk unzip
```

## Step 2 — Extract the release

```bash
unzip ambios-r050.zip
cd ambios-r050
```

## Step 3 — Install AMBIOS

```bash
python3 packaging/install.py install
```

Run the installer as your normal user, not with `sudo`.

The installer copies the application into your user data directory and generates the Systemd service and desktop application entry.

## Step 4 — Reload Systemd

```bash
systemctl --user daemon-reload
```

## Step 5 — Start AMBIOS

```bash
systemctl --user start ambios.service
```

## Step 6 — Check service status

```bash
systemctl --user status ambios.service
```

## Step 7 — Check application health

```bash
python3 packaging/launch.py health
```

## Step 8 — Open the ambient interface

```bash
python3 packaging/launch.py hud
```

You can also use the generated AMBIOS AI application entry once your desktop environment recognizes it.

## Step 9 — Optional automatic startup

After confirming that the daemon operates correctly:

```bash
systemctl --user enable ambios.service
```

This configures the service to start with the user service manager. It does not guarantee operation while the computer is powered off or the user session is unavailable.

---

# 07. Background Daemon Lifecycle

The installer generates the following Systemd user service, substituting the actual installation paths.

```ini
[Unit]
Description=AMBIOS trusted worker daemon

[Service]
Type=simple
ExecStart=/usr/bin/python3 /INSTALL_PATH/packaging/launch.py serve
UMask=0077
Restart=no

[Install]
WantedBy=default.target
```

### Lifecycle separation

```mermaid
flowchart TB
    SESSION[Linux User Session]
    SYSTEMD[Systemd User Manager]
    DAEMON[AMBIOS Daemon]
    HUD[Ambient HUD]
    TASK[Background Assignment]
    DB[(Durable State)]

    SESSION --> SYSTEMD
    SYSTEMD --> DAEMON

    HUD <-->|Local IPC| DAEMON

    DAEMON --> TASK
    TASK --> DB

    CLOSE[Close HUD] --> HUD
    CLOSE -. Does not stop .-> DAEMON
```

| Human action | Intended runtime behavior |
|---|---|
| Open HUD | Connect to existing daemon |
| Close HUD | Daemon continues operating |
| Interrupt speech | Playback stops |
| Cancel assignment | Selected assignment is cancelled |
| Stop service | Daemon process terminates |
| Emergency stop | Persistent execution stop is activated |
| Power off workstation | Local execution stops |

Automatic daemon restart is intentionally disabled for this initial packaging release. Crash recovery and restart policies require further qualification before unattended operation.

---

# 08. Central Runtime Configuration

The launcher reads its optional configuration from:

```text
~/.config/ambios/config.json
```

### Deterministic baseline

```json
{}
```

This is sufficient for manually authorized repository inspections without a language model.

### Optional local intelligence provider

```json
{
  "port": 8080,
  "model": "local",
  "speak": false
}
```

### Optional voice configuration

```json
{
  "port": 8080,
  "model": "local",
  "stt_model": "/absolute/path/to/whisper-model.bin",
  "speak": true
}
```

### Configuration validation

| Field | Validation |
|---|---|
| `port` | Integer between 1 and 65535 |
| `model` | Nonempty string, maximum 200 characters |
| `stt_model` | Existing absolute file path |
| `speak` | Boolean |
| Unknown configuration fields | Rejected |
| Arbitrary provider URL | Rejected |

Configuring a provider does not automatically authorize conversational data transfer.

To explicitly enable conversational inference:

```bash
python3 packaging/launch.py hud --authorize-text-transfer
```

The provider remains restricted to the existing loopback endpoint mechanism. AMBIOS does not automatically start the model server, download weights or fall back to a cloud provider.

---

# 09. Emergency Stop

The original AMBIOS circuit-breaker concept remains a central part of the architecture.

```bash
python3 packaging/launch.py stop --confirm-stop
```

### Emergency stop behavior

```mermaid
flowchart TD
    HUMAN[Human Director]
    STOP[Explicit Emergency Stop]
    DAEMON[Canonical Daemon]
    LATCH[(Persistent Stop Flag)]
    WORKER[Managed Worker]
    FENCE[Authorization Fence]

    HUMAN --> STOP
    STOP --> DAEMON
    DAEMON --> LATCH
    DAEMON --> WORKER
    LATCH --> FENCE

    FENCE --> DENY[Reject Subsequent Execution]
    WORKER --> TERMINATE[Managed Termination]
```

| Operation | Qualification |
|---|---|
| Stop without explicit confirmation | Rejected in launcher test |
| Confirmed emergency stop | Actual IPC test passed |
| Persistent stopped state | Health response verified |
| Subsequent execution restrictions | Existing canonical implementation |
| Independent process containment | Not qualified |
| Provider-side computation termination | Not guaranteed |
| Reversal of completed external effects | Not supported |

**Important:** restarting the daemon is not an emergency-stop reset. R050 does not provide a reset command.

Do not manually modify the database to bypass the stop latch.

---

# 10. Target Workstation Configuration

For your existing hardware, the initial deployment remains deliberately lightweight.

| Component | Target |
|---|---|
| Operating system | Ubuntu 24.04 LTS |
| Processor | AMD Ryzen 7 5700X |
| CPU cores / threads | 8 / 16 |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System memory | 16 GB DDR4 |
| Primary storage | 1 TB NVMe |
| Secondary storage | 500 GB HDD |
| External inference budget | $0 |
| Local inference candidate | llama.cpp Vulkan |
| Speech recognition candidate | whisper.cpp |
| Speech synthesis baseline | eSpeak |
| Organizational memory | SQLite + FTS5 |

### Initial intelligence allocation

| Resource | Proposed baseline |
|---|---|
| Resident LLM | One |
| Concurrent local generation | One |
| Initial model size | 3–4B quantized |
| Secondary model experiment | 7–8B quantized |
| Initial context window | 4,096 tokens |
| Logical specialist identities | Three |
| Concurrent managed specialist workers | One |
| Cloud fallback | Disabled |
| Human desktop priority | Preferred |

These are proposed starting configurations, not measured performance guarantees.

Your GPU should be qualified using actual Vulkan inference before selecting a permanent model or resource allocation strategy.

---

# 11. Actual Automated Test Results

The new packaging tests were executed against real temporary application directories and an actual daemon subprocess.

```text
test_config .......... ok
test_lifecycle ....... ok
test_private ......... ok

----------------------------------------------------------------------
Ran 3 tests in 7.169s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| PKG-T001 | Valid configuration accepted and malformed configuration rejected | PASS |
| PKG-T002 | Actual daemon launch, health IPC and confirmed emergency stop | PASS |
| PKG-T003 | Insecure directory permissions and symbolic-link directories rejected | PASS |
| **Total** | | **3/3 PASS** |

### Qualification summary

| Component | Evidence |
|---|---|
| Configuration validation | Actual execution |
| Private directory validation | Actual filesystem operations |
| Unified daemon launcher | Actual subprocess |
| Health command | Actual Unix socket IPC |
| Emergency stop | Actual Unix socket IPC |
| Stop confirmation requirement | Actual command execution |
| Systemd service installation | Not executed |
| Desktop entry installation | Not executed |
| Physical workstation | Not tested |
| Full consolidated regression | Not rerun |

The previous R049 regression evidence containing 204 recorded passing tests is preserved.

R050 adds three freshly executed passing tests. These should not be interpreted as a fresh consolidated run of 207 tests.

---

# 12. Updated Repository Structure

```text
ambios-r050/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/                       # NEW
│   ├── launch.py
│   ├── install.py
│   ├── test_launch.py
│   ├── results.txt
│   └── README.md
│
├── services/
│   ├── core/
│   │   ├── ambiosd.py
│   │   ├── ambiosctl.py
│   │   ├── conversation.py
│   │   └── intelligence.py
│   │
│   ├── desktop/
│   │   └── ambient_hud.py
│   │
│   ├── voice/
│   │   └── voice_gateway.py
│   │
│   ├── workforce/
│   │   ├── registry.py
│   │   └── profiles.json
│   │
│   ├── memory/
│   │   ├── memory_kernel.py
│   │   └── context_broker.py
│   │
│   └── isolation/
│       └── isolation_probe.py
│
├── qualification/
├── experiments/
└── docs/
```

The canonical runtime and previous subsystem implementations remain unchanged in this release.

---

# 13. Initial Roadmap Completion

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
    style C fill:#854d0e,color:#fff
    style D fill:#166534,color:#fff
    style E fill:#166534,color:#fff
    style F fill:#166534,color:#fff
    style G fill:#166534,color:#fff
    style H fill:#166534,color:#fff
    style I fill:#991b1b,color:#fff
    style J fill:#166534,color:#fff
    style K fill:#166534,color:#fff
```

| Milestone | Outcome |
|---|---|
| R040 | Consolidated regression foundation |
| R041 | Local inference qualification infrastructure |
| R042 | Physical voice adapters |
| R043 | Ambient desktop HUD |
| R044 | Native specialist registry |
| R045 | Operational workforce orchestration |
| R046 | Persistent organizational memory |
| R047 | Governed retrieval and context assembly |
| R048 | Isolation qualification adapter — blocked |
| R049 | Integrated trusted-worker prototype |
| R050 | Linux packaging and alpha preparation |

The initial implementation roadmap has reached its final planned release, but several qualification gates remain open.

---

# 14. Product Readiness Assessment

| Product capability | Readiness |
|---|---|
| Persistent background assignments | 🟢 Functional prototype |
| Human-controlled repository access | 🟢 Functional prototype |
| Durable task state | 🟢 Tested |
| Specialist coordination | 🟢 Deterministic |
| Research and review | 🟢 Deterministic |
| Persistent organizational knowledge | 🟢 Tested |
| Governed context retrieval | 🟢 Operator interface |
| Desktop interaction | 🟢 Prototype |
| Unified application launcher | 🟢 Tested |
| Emergency stop | 🟢 Tested baseline |
| Linux installation | 🟡 Implemented, unqualified |
| Actual local intelligence | 🟡 Unqualified |
| Physical voice interaction | 🟡 Unqualified |
| Reasoning-based Chief of Staff | ⚪ Pending |
| Context-aware autonomous specialists | ⚪ Pending |
| Independent semantic review | ⚪ Pending |
| Independent execution isolation | 🔴 Blocked |
| Global hotkey and system tray | ⚪ Pending |
| Tauri production shell | ⚪ Pending |
| Mobile companion | ⚪ Pending |
| General computer-use capabilities | ⚪ Pending |

### Current product classification

| Classification | Assessment |
|---|---|
| Concept | Passed |
| Architecture foundation | Implemented |
| Executable proof of concept | Established |
| Integrated prototype | Established |
| Private alpha candidate | Prepared |
| Qualified private alpha | Not yet |
| Public beta | Not ready |
| Production release | Not ready |

---

# 15. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Python-based packaging | Avoid introducing an additional build toolchain |
| User-level installation | Avoid unnecessary elevated privileges |
| XDG directory convention | Standard Linux application organization |
| Versioned installation directory | Separate application source from runtime state |
| No automatic service activation | Preserve explicit user control |
| No automatic restart | Recovery behavior requires further qualification |
| Manual uninstallation | Avoid accidentally deleting user data |
| Nontransactional installer | Partial installation files may remain after failure |
| Upgrade mechanism | Not implemented |
| Backup and restore | Documented but not tested |
| Systemd installation | Not actually qualified |
| Physical workstation | Not accessed |
| Actual inference | Not executed |
| Independen
