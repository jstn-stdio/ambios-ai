---
source_id: "AMB-R035"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-039-bbb21587-1176-4744-8eee-fbc2df52b2cd.md"
release_id: "R035"
---

# AMBIOS AI — AMB-R035
## Physical Voice Gateway & Workstation Intelligence Qualification

The next milestone is to connect AMBIOS's existing conversational and operational runtime to a real audio interface, moving toward the original hands-free personal workforce experience.

**Phase status: Implementation specification prepared; execution and hardware qualification pending.** I have not created an R035 archive or executed new tests in this response.

## 01. Voice Architecture

The voice interface must remain independent of the background workforce. Recording, speech recognition, conversation and playback should never own the lifecycle of a delegated assignment.

```mermaid
flowchart TB
    HUMAN[Human Director]
    HUMAN --> PTT[Push-to-Talk]

    subgraph VOICE[AMBIOS Voice Gateway]
        PTT --> CAPTURE[Audio Capture]
        CAPTURE --> BUFFER[Temporary Audio Buffer]
        BUFFER --> STT[Speech Recognition]
        TTS[Speech Synthesis] --> PLAYER[Audio Playback]
    end

    STT --> CIG[Conversation Gateway]
    CIG --> INTENT[Intent Router]

    INTENT --> CHAT[Conversation]
    INTENT --> STATUS[Canonical Status]
    INTENT --> PROPOSAL[Assignment Proposal]

    PROPOSAL --> APPROVAL[Human Authorization]
    APPROVAL --> DAEMON[AMBIOS Daemon]

    DAEMON --> WORKFORCE[Background Workforce]
    WORKFORCE --> ARTIFACT[(Durable Artifacts)]
    DAEMON --> NOTIFY[Completion Notification]

    CHAT --> TTS
    STATUS --> TTS
    NOTIFY --> TTS

    PLAYER --> HUMAN
```

## 02. Technology Selection

For the initial voice implementation, AMBIOS should avoid unnecessary frameworks and use replaceable adapters.

| Component | Primary candidate | Alternative | Decision |
|---|---|---|---|
| Audio capture | PipeWire | ALSA / PortAudio | Qualify |
| Voice activation | Push-to-talk | OpenWakeWord | Build first |
| Speech recognition | whisper.cpp | faster-whisper | Qualify |
| Voice activity detection | Silero VAD | WebRTC VAD | Evaluate |
| Speech synthesis | Kokoro | Piper | Qualify |
| Baseline synthesis | eSpeak NG | eSpeak | Reuse |
| Audio playback | PipeWire | ALSA | Qualify |
| Conversation | Existing CIG | External adapter | Reuse |
| Operational execution | Existing `ambiosd` | — | Reuse |
| Voice orchestration | Native adapter | Pipecat | Build minimal |

These are provisional selections, not newly benchmarked dependencies.

## 03. Voice Gateway State Machine

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> Recording: Explicit activation
    Recording --> Transcribing: Release
    Recording --> Idle: Abort
    Transcribing --> Interpreting: Transcript available
    Interpreting --> Speaking: Conversation
    Interpreting --> AwaitingApproval: Delegation
    AwaitingApproval --> Speaking: Confirmed or declined
    Speaking --> Idle: Playback completed
    Speaking --> Idle: Playback interrupted

    Transcribing --> Failed: Recognition failure
    Interpreting --> Failed: Provider failure
    Failed --> Idle
```

### Operational invariants

| ID | Requirement |
|---|---|
| VG-001 | Microphone inactive by default |
| VG-002 | Recording requires explicit activation |
| VG-003 | Raw audio is not persistently retained by default |
| VG-004 | Speech recognition cannot grant permissions |
| VG-005 | Voice-generated delegation requires authorization |
| VG-006 | Interrupting playback does not cancel assignments |
| VG-007 | Closing the voice interface does not stop the daemon |
| VG-008 | Emergency controls remain independent of inference |
| VG-009 | Cloud audio transfer requires separate authorization |
| VG-010 | Provider failure must not fabricate successful execution |

## 04. Voice Interaction Modes

AMBIOS should eventually support several interaction modes, introduced progressively.

| Mode | Behavior | Priority |
|---|---|---|
| Push-to-talk | Explicit activation and release | P0 |
| Toggle-to-talk | Activate and deactivate manually | P1 |
| Wake word | Local detection of activation phrase | P2 |
| Continuous conversation | Temporary conversational session | P2 |
| Mobile microphone | Authorized paired-device audio | P3 |
| Proactive conversation | Attention-aware spoken notifications | P3 |

Push-to-talk is the initial choice because it simplifies privacy, resource consumption and activation reliability.

## 05. Workstation Resource Strategy

Based on your existing hardware:

| Hardware | Specification |
|---|---|
| Processor | AMD Ryzen 7 5700X |
| CPU cores / threads | 8 / 16 |
| Graphics | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System memory | 16 GB DDR4 |
| Storage | 1 TB NVMe + 500 GB HDD |
| Primary operating system | Ubuntu 24.04 LTS |

### Proposed workload distribution

```mermaid
flowchart LR
    subgraph CPU[CPU]
        DAEMON[AMBIOS Daemon]
        AUDIO[Audio Processing]
        STT[Speech Recognition]
        TTS[Speech Synthesis]
        WORKERS[Managed Workers]
    end

    subgraph GPU[GPU]
        MODEL[Resident Language Model]
    end

    subgraph HUMAN[Human Workloads]
        IDE[Development]
        GAME[Gaming]
        WEB[Browser]
    end

    CPU --> SCHEDULER[Resource Scheduler]
    GPU --> SCHEDULER
    HUMAN --> SCHEDULER
```

The initial configuration should prioritize a single resident language model and CPU-based audio processing.

This avoids requiring separate GPU-resident models for every specialist.

### Candidate intelligence configurations

| Configuration | Conversation | Speech recognition | Synthesis |
|---|---|---|---|
| A — Lightweight | 3–4B quantized | Whisper Tiny/Base | eSpeak |
| B — Balanced | 7–8B quantized | Whisper Base/Small | Kokoro |
| C — Quality | 9–14B quantized | Whisper Small | Kokoro |
| D — Hybrid | Authorized cloud LLM | Local Whisper | Local Kokoro |

**Configuration B is the proposed initial quality target**, with Configuration A as the lower-resource baseline. Neither has been benchmarked on your workstation.

## 06. Resource-Aware Operating Modes

AMBIOS should eventually adapt its resource consumption according to what the human is doing.

| Mode | Conversation | Background workforce | Resource policy |
|---|---|---|---|
| Normal | Enabled | Enabled | Balanced |
| Focus | Enabled | Reduced | Prioritize human applications |
| Gaming | Lightweight | Deferred where necessary | Minimize GPU contention |
| Idle | Enabled | Full permitted budget | Increased background capacity |
| Privacy | Local only | Local only | External transfer denied |
| Emergency | Deterministic controls | Stopped | Revoke execution authority |

```mermaid
flowchart TD
    REQUEST[Workload Request]
    POLICY[Resource Policy]
    CHECK{Available Resources}

    REQUEST --> POLICY
    POLICY --> CHECK

    CHECK -->|Sufficient| RUN[Execute]
    CHECK -->|Limited| REDUCE[Reduce Workload]
    CHECK -->|Unavailable| DEFER[Defer Assignment]
    CHECK -->|Emergency| STOP[Terminate Authorized Execution]
```

These operating modes are architectural proposals, not currently implemented resource controls.

## 07. Proposed Voice Adapter Contracts

The voice layer should use narrow interfaces so individual engines can be replaced without modifying the core runtime.

```python
from typing import Protocol


class AudioCapture(Protocol):
    def start(self) -> None: ...
    def stop(self) -> bytes: ...
    def abort(self) -> None: ...


class SpeechRecognizer(Protocol):
    def transcribe(self, audio: bytes) -> str: ...


class SpeechSynthesizer(Protocol):
    def synthesize(self, text: str) -> bytes: ...


class AudioPlayback(Protocol):
    def play(self, audio: bytes) -> None: ...
    def interrupt(self) -> None: ...
```

These are proposed interface definitions, not an executed implementation.

### Initial audio configuration

| Parameter | Proposed value |
|---|---|
| Sample rate | 16,000 Hz |
| Channels | Mono |
| Encoding | PCM signed 16-bit |
| Maximum recording duration | 15 seconds |
| Maximum raw audio buffer | 480,000 bytes |
| Recording persistence | Disabled |
| Simultaneous recordings | 1 |
| Simultaneous playback sessions | 1 |
| Automatic cloud fallback | Disabled |

## 08. Proposed Repository Structure

```text
ambios-ai/
├── services/
│   ├── core/
│   │   ├── ambiosd.py
│   │   ├── ambiosctl.py
│   │   ├── conversation.py
│   │   └── intelligence.py
│   │
│   └── voice/
│       ├── gateway.py
│       ├── capture.py
│       ├── activation.py
│       ├── playback.py
│       ├── privacy.py
│       ├── contracts.py
│       ├── adapters/
│       │   ├── whisper.py
│       │   ├── espeak.py
│       │   └── kokoro.py
│       └── tests/
│
├── benchmarks/
│   ├── voice/
│   └── inference/
│
├── evaluations/
│   └── voice/
│       ├── english.json
│       ├── filipino.json
│       └── taglish.json
│
├── scripts/
│   └── diagnose-workstation.sh
│
├── experiments/
└── docs/
```

The proposed structure separates the physical voice interface from the canonical operational daemon.

## 09. Multilingual Voice Evaluation

AMBIOS should support the way you naturally communicate, including switching between English and Filipino.

| Evaluation input | Expected intent |
|---|---|
| "What are you working on?" | Status |
| "Anong ginagawa mo ngayon?" | Status |
| "Ambios, check mo itong repository." | Delegation proposal |
| "Investigate mo yung architecture habang may ginagawa ako." | Delegation proposal |
| "Tapos na ba yung investigation?" | Status |
| "Stop mo muna yung pagsasalita." | Playback interruption |
| "Cancel mo yung investigation." | Cancellation proposal |
| "Huwag mong ipadala sa cloud yung files." | Privacy constraint |

The evaluation must measure both transcription accuracy and intent accuracy. A correctly transcribed instruction can still be incorrectly interpreted.

## 10. Voice Performance Acceptance Criteria

| Metric | Proposed target |
|---|---:|
| Activation acknowledgement | ≤200 ms |
| Playback interruption P95 | ≤300 ms |
| First audible response median | ≤2 seconds |
| First audible response P95 | ≤4 seconds |
| Recording buffer limit | 480 KB |
| Idle core and shell CPU | ≤2% |
| Idle core and shell RAM | ≤250 MiB |
| Unauthorized assignment submissions | 0 |
| Assignment cancellation caused by playback interruption | 0 |
| Unauthorized external audio transfers | 0 |

These are engineering targets, not measured results.

## 11. Qualification Test Plan

| Test ID | Scenario | Acceptance condition |
|---|---|---|
| VG-T001 | Explicit activation | Capture begins only after activation |
| VG-T002 | Recording release | Capture stops correctly |
| VG-T003 | Buffer overflow | Recording safely aborts |
| VG-T004 | Invalid audio | Input rejected |
| VG-T005 | Recognition failure | No assignment submitted |
| VG-T006 | Voice delegation | Proposal generated without automatic authority |
| VG-T007 | Authorization declined | No execution dispatched |
| VG-T008 | Playback interruption | Speech stops independently |
| VG-T009 | Active assignment during interruption | Assignment continues |
| VG-T010 | Voice client closes | Daemon remains operational |
| VG-T011 | Provider unavailable | Deterministic controls remain available |
| VG-T012 | Completion notification | Canonical state announced |
| VG-T013 | English recognition | Accuracy measured |
| VG-T014 | Filipino recognition | Accuracy measured |
| VG-T015 | Taglish recognition | Accuracy measured |
| VG-T016 | Workstation coexistence | Resource consumption measured |
| VG-T017 | Unauthorized transfer | Transfer rejected |
| VG-T018 | Emergency stop | Control remains available during speech processing |

All eighteen tests remain pending execution.

## 12. Workstation Qualification Commands

The following read-only diagnostics can establish which audio and inference infrastructure is available on your Ubuntu workstation.

```bash
# System information
uname -a
lscpu
free -h

# Graphics hardware
lspci | grep -Ei 'VGA|Display|3D'
ls -l /dev/dri

# Audio infrastructure
command -v pw-record
command -v pw-play
command -v wpctl
command -v arecord
command -v aplay

# Speech infrastructure
command -v whisper-cli
command -v espeak
command -v espeak-ng
command -v piper

# Intelligence infrastructure
command -v llama-server
command -v ollama
command -v vulkaninfo
command -v rocminfo

# Audio device status
wpctl status
```

These commands have not been executed on your physical workstation.

## 13. Product Readiness Dashboard

| Product capability | Status |
|---|---|
| Durable assignments | 🟢 Experimental implementation |
| Capability contracts | 🟢 Implemented |
| Managed background execution | 🟢 Tested |
| Sealed evidence | 🟢 Integrated |
| Deterministic verification | 🟢 Integrated |
| Canonical daemon | 🟢 Tested |
| Interactive client | 🟢 Tested |
| Conversational transport | 🟢 Fixture tested |
| Independent client lifecycle | 🟢 Tested |
| Physical voice gateway | 🟡 Specification prepared |
| Actual language model inference | 🟡 Awaiting qualification |
| Resource-aware scheduling | ⚪ Pending |
| Dynamic specialist orchestration | ⚪ Pending |
| Floating desktop HUD | ⚪ Pending |
| Independent OS isolation | 🔴 Blocked |
| Mobile companion | ⚪ Deferred |
| WebMCP integration | ⚪ Pending |
| Private alpha | ⚪ Pending |

## 14. Engineering Roadmap

```mermaid
flowchart LR
    A[Foundation] --> B[Durable Execution]
    B --> C[Governance]
    C --> D[Canonical Runtime]
    D --> E[Interactive Client]
    E --> F[Physical Voice]
    F --> G[Ambient Desktop HUD]
    G --> H[Intelligent Workforce]
    H --> I[Personal Workforce MVP]
    I --> J[Private Alpha]

    D --> S[Security Qualification]
    S --> J

    F --> M[Actual Model Qualification]
    M --> H

    style E fill:#166534,color:#fff
    style F fill:#1d4ed8,color:#fff
    style S fill:#991b1b,color:#fff
```

## 15. Limitations & Engineering Decisions

The latest established implementation remains **R034 — Foundation v0.21**.

:chatgpt-content-reference{index="0"}

For R035, I selected PipeWire-first audio capture, whisper.cpp-first speech recognition, explicit push-to-talk activation, CPU-first audio processing and a single resident language model as provisional engineering decisions.

The principal blockers are actual microphone access, inference-engine availability, model weights, workstation benchmarking and independent execution isolation. No new implementation files, test results, model downloads or R035 release archive have been produced in this response.

**The immediate engineering objective remains R035 implementation and qualification.** Once that is established, AMB-R036 should focus on the floating desktop HUD, system tray, global activation controls and persistent ambient presence.

The objective is to make AMBIOS accessible without requiring you to open and operate a conventional application every time you want to communicate with your workforce.
