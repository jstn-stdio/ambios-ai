---
source_id: "AMB-R042"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-032-bbb21eba-dd52-4c08-8caa-50e7757f1b7b.md"
release_id: "R042"
---

# AMBIOS AI — AMB-R042
## Physical Voice Gateway & Conversational Integration

| Metadata | Status |
|---|---|
| Release ID | `AMB-R042` |
| Previous release | R041 |
| Work packages | WP-004 / WP-005 |
| Voice gateway | 🟢 Implemented prototype |
| Speech recognition adapter | 🟢 Implemented |
| Speech synthesis | 🟢 Execution tested |
| Fresh automated tests | **8/8 passed** |
| Initial implementation errors | 1 — resolved |
| Physical microphone qualification | 🟡 Pending |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

This release brings AMBIOS closer to its original intended experience: communicating with your personal AI workforce through a microphone while continuing your other activities.

Unlike the earlier R023 voice experiment, which accepted simulated transcripts, R042 introduces adapters for actual audio capture, local speech recognition, speech synthesis and interruptible playback.

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="4"}

The archive contains the complete R041 foundation alongside the new voice subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="5"} |
| Voice gateway implementation | :chatgpt-content-reference{index="6"} |
| Automated tests | :chatgpt-content-reference{index="7"} |
| Fresh execution evidence | :chatgpt-content-reference{index="8"} |
| Initial implementation failure | :chatgpt-content-reference{index="9"} |
| Setup and operation guide | :chatgpt-content-reference{index="10"} |
| Updated roadmap | :chatgpt-content-reference{index="11"} |
| Security boundaries | :chatgpt-content-reference{index="12"} |

---

## 02. Voice Gateway Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    ACTIVATE[Explicit Activation]
    MIC[Microphone]
    CAPTURE[ALSA Capture Adapter]
    BUFFER[Bounded PCM Audio]
    STT[whisper.cpp Adapter]
    CIG[Conversational Gateway]

    HUMAN --> ACTIVATE
    ACTIVATE --> MIC
    MIC --> CAPTURE
    CAPTURE --> BUFFER
    BUFFER --> STT
    STT --> CIG

    CIG --> CLASSIFY{Intent}

    CLASSIFY --> CHAT[Conversation]
    CLASSIFY --> STATUS[Task Status]
    CLASSIFY --> PROPOSAL[Assignment Proposal]
    CLASSIFY --> CANCEL[Cancellation Proposal]

    CHAT --> TTS[eSpeak Synthesis]
    STATUS --> DAEMON[Canonical Daemon]

    PROPOSAL --> DISPLAY[Human Review]
    CANCEL --> DISPLAY

    TTS --> PLAYBACK[Playback Controller]
    PLAYBACK --> HUMAN

    HUMAN -->|Separate authorization| CLIENT[Canonical Client]
    CLIENT --> DAEMON
    DAEMON --> WORKFORCE[Background Execution]
```

The voice interface remains separate from the canonical daemon. Closing the voice interface or interrupting its playback does not instruct the daemon to terminate assignments.

---

## 03. Implementation Coverage

| Component | R023 | R042 |
|---|---|---|
| Transcript injection | Implemented | Retained |
| Microphone capture adapter | Absent | Implemented |
| Explicit activation | Simulated | Terminal activation |
| Audio format validation | Implemented | Implemented |
| Speech recognition | Simulated | whisper.cpp adapter |
| Speech synthesis | WAV generation | WAV generation |
| Physical playback adapter | Absent | Implemented |
| Playback interruption | Logical flag | Process termination |
| Conversational intelligence | Fixed commands | Canonical provider integration |
| Assignment proposals | Basic delegation | Canonical conversation routing |
| Voice authorization | Restricted | Prohibited |
| Continuous listening | Absent | Disabled |
| Global push-to-talk | Absent | Pending R043 |

R042 implements a fixed-duration, explicitly activated recording interface. It is not yet the final global hold-to-talk experience.

---

# 04. Audio Capture Architecture

The initial audio capture implementation uses ALSA through the `arecord` utility.

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> Recording: Explicit activation
    Recording --> Captured: Recording completed
    Recording --> Failed: Capture failure

    Captured --> Recognizing
    Recognizing --> Routing
    Recognizing --> Failed: STT failure

    Routing --> Responding
    Responding --> Playing
    Responding --> Idle

    Playing --> Idle: Completion or interruption
    Failed --> Idle
```

### Audio configuration

| Parameter | Configuration |
|---|---|
| Encoding | PCM16 |
| Sample rate | 16,000 Hz |
| Channels | Mono |
| Byte order | Little-endian |
| Default recording duration | 5 seconds |
| Maximum recording duration | 15 seconds |
| Maximum accepted audio size | 480,000 bytes |
| Capture timeout | Recording duration + 3 seconds |
| Continuous recording | Disabled |
| Automatic microphone activation | Disabled |

The accepted audio size is calculated as:

```text
16,000 samples × 2 bytes × 15 seconds
= 480,000 bytes
```

Audio exceeding this limit is rejected after capture. A streaming memory cap remains a future improvement.

### Capture implementation

```python
def capture(seconds=5):
    if type(seconds) is not int or not 1 <= seconds <= 15:
        raise ValueError("duration")

    if not shutil.which("arecord"):
        raise RuntimeError("ALSA arecord unavailable")

    p = subprocess.run(
        [
            "arecord",
            "-q",
            "-t", "raw",
            "-f", "S16_LE",
            "-r", "16000",
            "-c", "1",
            "-d", str(seconds),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        timeout=seconds + 3,
        check=True,
    )

    return validate(p.stdout)
```

The adapter uses fixed command arguments rather than constructing arbitrary shell commands.

---

## 05. Speech Recognition Integration

### Selected initial engine

[whisper.cpp](https://github.com/ggml-org/whisper.cpp?utm_source=chatgpt.com)

The adapter invokes a separately installed, trusted `whisper-cli` executable with a locally supplied model.

```mermaid
flowchart LR
    PCM[PCM Audio]
    VALIDATE[Audio Validation]
    WAV[Temporary WAV]
    WHISPER[whisper-cli]
    TEXT[Transcript]
    CIG[Conversational Gateway]

    PCM --> VALIDATE
    VALIDATE --> WAV
    WAV --> WHISPER
    WHISPER --> TEXT
    TEXT --> CIG
```

### Recognition configuration

| Property | Implementation |
|---|---|
| Recognition engine | whisper.cpp CLI |
| Model selection | Explicit local model path |
| Language | Automatic detection |
| Recognition timeout | 60 seconds |
| Maximum accepted transcript | 2,000 characters |
| Temporary audio location | `/dev/shm` |
| Normal temporary-file cleanup | Implemented |
| Automatic model downloads | Disabled |
| Cloud recognition fallback | Disabled |

### Language qualification targets

| Language | Example |
|---|---|
| English | Investigate this repository. |
| Filipino | Suriin mo ang repository na ito. |
| Taglish | Check mo yung architecture habang may ginagawa ako. |
| Technical vocabulary | Inspect the Docker configuration and API gateway. |

Actual recognition accuracy for these languages has not yet been measured.

---

# 06. Speech Synthesis

The initial speech synthesis engine is eSpeak, selected as a lightweight functional baseline rather than a final natural-sounding voice.

| Candidate | Intended role | Status |
|---|---|---|
| [eSpeak NG](https://github.com/espeak-ng/espeak-ng?utm_source=chatgpt.com) | Lightweight synthesis baseline | Existing eSpeak tested |
| [Kokoro](https://github.com/hexgrad/kokoro?utm_source=chatgpt.com) | Natural conversational speech | Future qualification |
| [Piper](https://github.com/OHF-Voice/piper1-gpl?utm_source=chatgpt.com) | Local neural speech synthesis | Alternative candidate |

### Implemented synthesis pipeline

```mermaid
flowchart LR
    TEXT[Response Text]
    LIMIT[Length Validation]
    TTS[eSpeak]
    WAV[Generated WAV]
    PLAYER[Playback Controller]
    SPEAKER[Audio Output]

    TEXT --> LIMIT
    LIMIT --> TTS
    TTS --> WAV
    WAV --> PLAYER
    PLAYER --> SPEAKER
```

| Parameter | Configuration |
|---|---|
| Maximum synthesis input | 500 characters |
| Synthesis timeout | 10 seconds |
| Output format | WAV |
| External service | None |
| Physical playback | Adapter implemented |
| Actual WAV generation | PASS |
| Natural voice quality | Not qualified |

The automated test successfully invoked the installed eSpeak executable and validated the generated WAV header.

---

## 07. Playback Interruption

R042 introduces a playback controller that owns its audio playback subprocess.

```mermaid
sequenceDiagram
    participant H as Human
    participant V as Voice Gateway
    participant P as Playback Process
    participant D as Canonical Daemon

    V->>P: Start spoken response
    Note over D: Background assignment continues

    H->>V: Activate interface again
    V->>P: Terminate owned playback
    P-->>V: Process terminated

    Note over D: Assignment remains independent
    V->>V: Begin next interaction
```

### Separation of interruption and cancellation

| Human operation | Speech effect | Assignment effect |
|---|---|---|
| Activate another interaction | Interrupt playback | None |
| Exit voice client | Stop owned playback | None |
| Speak a cancellation request | Produce confirmation requirement | None automatically |
| Confirm cancellation through authorized client | Independent | Request cancellation |
| Emergency stop | Separate control | Governed runtime stop |

Playback interruption was tested using a controlled process mock. Physical playback latency and microphone barge-in remain unqualified.

---

# 08. Conversational Gateway Integration

The new voice subsystem reuses the canonical R033 conversational gateway rather than creating a separate agent framework.

```python
class Gateway:
    def __init__(self, conversation, record, stt):
        self.conversation = conversation
        self.record = record
        self.stt = stt

    def activate(self, confirmed=False):
        if confirmed is not True:
            raise PermissionError(
                "explicit activation required"
            )

        pcm = validate(self.record())

        try:
            text = self.stt(pcm)
        finally:
            del pcm

        return self.conversation.route(text)
```

### Supported conversational intents

| Intent | Result | Operational authority |
|---|---|---|
| `chat` | Generate conversational response | None |
| `status` | Query canonical task state | Read-only |
| `delegate` | Produce assignment proposal | No execution |
| `cancel` | Produce confirmation requirement | No cancellation |
| Invalid intent | Reject | None |

The current terminal voice client displays delegation proposals and discards them. Actual submission must be performed separately through the canonical interactive client.

This is a deliberate temporary restriction until the desktop interface provides a suitable visual authorization mechanism.

---

## 09. Voice Security & Privacy

Voice interaction introduces additional privacy risks that are absent from ordinary text input.

| Threat | R042 mitigation |
|---|---|
| Unwanted recording | Explicit terminal activation |
| Excessive recording duration | Maximum duration and timeout |
| Oversized accepted audio | PCM size validation |
| Automatic cloud transmission | No cloud fallback |
| Voice impersonation | Voice cannot authorize privileged operations |
| Malicious spoken instructions | Canonical intent validation |
| Unapproved task submission | Proposal-only voice interface |
| Unapproved cancellation | Separate confirmation required |
| Persistent recording accumulation | Temporary RAM-backed workspace |
| Shell command injection | Fixed subprocess argument lists |

### Audio retention lifecycle

```mermaid
flowchart TD
    CAPTURE[Capture Audio]
    PCM[Temporary PCM Bytes]
    WAV[Private Temporary WAV]
    STT[Local Recognition]
    CLEAN[Temporary File Cleanup]
    TEXT[Recognized Text]

    CAPTURE --> PCM
    PCM --> WAV
    WAV --> STT
    STT --> CLEAN
    STT --> TEXT

    TEXT --> POLICY{Provider Transfer Authorized?}
    POLICY -->|Yes| PROVIDER[Configured Loopback Provider]
    POLICY -->|No| LOCAL[Deterministic Local Commands]
```

Important limitations:

- Temporary files under `/dev/shm` may be swapped to storage.
- Abrupt process termination may leave temporary files behind.
- Deleting Python audio references does not guarantee secure erasure.
- Loopback connectivity does not prevent a provider from forwarding information elsewhere.

AMBIOS must not advertise stronger privacy guarantees than its implementation can enforce.

---

# 10. Actual Automated Test Results

```text
test_activation ........... ok
test_bounds ............... ok
test_cancel ............... ok
test_capture_duration ..... ok
test_playback_interrupt ... ok
test_proposal ............. ok
test_status ............... ok
test_synthesis ............ ok

----------------------------------------------------------------------
Ran 8 tests in 0.015s

OK
```

| Test | Verified behavior | Result |
|---|---|---|
| VG-T001 | Recording requires explicit activation | PASS |
| VG-T002 | Invalid and oversized PCM rejected | PASS |
| VG-T003 | Voice cancellation cannot execute cancellation | PASS |
| VG-T004 | Invalid capture duration rejected | PASS |
| VG-T005 | Owned playback process interrupted | PASS — mock |
| VG-T006 | Delegation produces proposal without execution | PASS |
| VG-T007 | Status routes through canonical conversation | PASS — mock |
| VG-T008 | Actual eSpeak WAV generation | PASS |
| **Total** | | **8/8 PASS** |

### Evidence accounting

| Release | Recorded passing tests |
|---|---:|
| R040 consolidated regression | 141 |
| R041 intelligence qualification | 6 |
| R042 voice gateway | 8 |
| **Combined recorded passing tests** | **155** |

The 155 tests represent recorded evidence across releases. Only the eight R042 tests were freshly executed in this phase.

---

## 11. Implementation Defect Investigation

### DEF-002 — Python module namespace collision

The initial implementation used the filename:

```text
services/voice/gateway.py
```

However, the existing repository already contains:

```text
experiments/FE-017/governed/gateway.py
```

Importing the canonical daemon caused Python to resolve the wrong gateway module.

### Initial error

```text
ImportError: cannot import name 'Gateway' from 'gateway'
```

### Resolution

| Original | Corrected |
|---|---|
| `gateway.py` | `voice_gateway.py` |
| `test_gateway.py` | `test_voice_gateway.py` |

After renaming the modules, all eight tests passed.

The original failure is preserved in the release archive.

This also exposes an existing architectural weakness: historical experiments and canonical components rely on Python path manipulation and generic module names. A proper package namespace should eventually replace these imports.

---

# 12. Workstation Integration Guide

For your Ubuntu workstation, the initial voice pipeline requires the following dependencies.

| Dependency | Purpose |
|---|---|
| Python 3 | AMBIOS runtime |
| ALSA utilities | Microphone capture and playback |
| whisper.cpp | Local speech recognition |
| Compatible Whisper model | Recognition weights |
| eSpeak | Speech synthesis |
| llama.cpp or compatible provider | Optional conversational intelligence |

### Step 1 — Extract the release

```bash
unzip ambios-r042.zip
cd ambios-r042
```

### Step 2 — Inspect workstation capabilities

```bash
python3 qualification/inference/probe.py diagnose
```

### Step 3 — Install basic audio utilities if missing

```bash
sudo apt install alsa-utils espeak
```

Whisper.cpp and its model must be obtained separately from trusted sources.

### Step 4 — Check available audio devices

```bash
arecord -l
aplay -l
```

### Step 5 — Start the canonical daemon

```bash
python3 services/core/ambiosd.py \
  serve /tmp/ambios-r042-private
```

### Step 6 — Start the voice interface

In another terminal:

```bash
python3 services/voice/voice_gateway.py \
  /tmp/ambios-r042-private \
  --stt-model /path/to/ggml-model.bin \
  --seconds 5 \
  --speak
```

Press Enter to begin a five-second recording.

Without an intelligence provider, only the exact recognized command `status` is supported.

### Step 7 — Enable conversational intelligence

With a separately running, trusted local model server:

```bash
python3 services/voice/voice_gateway.py \
  /tmp/ambios-r042-private \
  --stt-model /path/to/ggml-model.bin \
  --seconds 5 \
  --port 8080 \
  --model YOUR_MODEL_ID \
  --authorize-text-transfer \
  --speak
```

This explicitly authorizes recognized conversational text to be transferred to the selected loopback provider.

These workstation instructions have not been physically executed on your computer.

---

## 13. Workstation Resource Allocation

For your Ryzen 7 5700X, RX 6700 XT with 12 GB VRAM and 16 GB RAM, the proposed initial allocation remains CPU-first for audio and GPU-first for conversational intelligence.

```mermaid
flowchart TB
    subgraph CPU[AMD Ryzen 7 5700X]
        DAEMON[AMBIOS Daemon]
        CAPTURE[Audio Capture]
        STT[Speech Recognition]
        TTS[Speech Synthesis]
        GOV[Governance]
        MEMORY[Future Memory Kernel]
    end

    subgraph GPU[AMD RX 6700 XT]
        LLM[Shared Resident Language Model]
    end

    subgraph HUMAN[Human Workload]
        IDE[Development]
        BROWSER[Browser]
        APPS[Other Applications]
    end

    STT --> LLM
    LLM --> TTS
    DAEMON --> GOV
```

| Resource policy | Proposed baseline |
|---|---|
| Audio processing | CPU-first |
| Speech recognition | Small local model initially |
| Speech synthesis | Lightweight CPU engine |
| Resident language models | One |
| Concurrent local generation | One |
| Continuous microphone listening | Disabled |
| External API budget | $0 |
| Human workload priority | Higher than background optimization |

CPU/GPU allocation and resource consumption remain unbenchmarked.

---

# 14. Updated Repository Structure

```text
ambios-r042/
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
│   └── voice/                     # NEW
│       ├── voice_gateway.py
│       ├── test_voice_gateway.py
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

The canonical runtime remains unchanged. The voice gateway acts as another interface to the existing application.

---

## 15. Product Readiness Dashboard

| Subsystem | Status |
|---|---|
| Durable Task Kernel | 🟢 Tested |
| Capability Gateway | 🟢 Tested |
| Execution Supervisor | 🟢 Tested |
| Canonical daemon | 🟢 Tested |
| Evidence validation | 🟢 Tested |
| Conversational Gateway | 🟢 Fixture tested |
| Intelligence qualification harness | 🟢 Implemented |
| Microphone capture adapter | 🟡 Implemented, hardware pending |
| Speech recognition adapter | 🟡 Implemented, engine pending |
| Speech synthesis | 🟢 Execution tested |
| Playback controller | 🟡 Mock tested |
| Global push-to-talk | ⚪ Pending |
| Ambient desktop HUD | ⚪ Next |
| Specialist Registry | ⚪ Pending |
| Governed Memory | ⚪ Pending |
| Context Broker | ⚪ Pending |
| Independent OS isolation | 🔴 Blocked |
| Private alpha | ⚪ Pending |

---

# 16. Engineering Decisions & Remaining Blockers

| Decision or limitation | Explanation |
|---|---|
| ALSA-first implementation | Simpler initial adapter; PipeWire deferred |
| Five-second default recording | Provisional interaction duration |
| Terminal activation | Global shortcuts require desktop integration |
| whisper.cpp CLI | Reuses an external recognition engine |
| RAM-backed temporary WAV | Avoids ordinary persistent recording files, but does not guarantee erasure |
| eSpeak baseline | Available lightweight synthesis engine |
| Syn
