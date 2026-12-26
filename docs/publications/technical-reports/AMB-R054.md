---
source_id: "AMB-R054"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-019-bbb2145a-7c4e-4e49-88b5-e9bb1a346d84.md"
release_id: "R054"
---

# AMBIOS AI — AMB-R054
## Voice Intelligence & Ambient Conversational Interaction

| Metadata | Status |
|---|---|
| Release ID | `AMB-R054` |
| Previous release | R053 |
| Development phase | Phase II — Intelligence & Autonomy |
| Voice interaction lifecycle | 🟢 Implemented |
| Desktop voice integration | 🟢 Implemented |
| Speech interruption protection | 🟢 Tested |
| Spoken completion notifications | 🟢 Implemented |
| Background assignment independence | 🟢 Regression passed |
| New automated tests | **7/7 passed** |
| Existing regression tests | **15/15 passed** |
| Total freshly executed tests | **22/22 passed** |
| Physical microphone qualification | 🟡 Pending |
| Actual LLM inference | 🟡 Pending |
| Global inference scheduling | 🟡 Pending |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

R054 brings AMBIOS closer to the original experience that motivated this project: **communicating with your personal AI workforce through a microphone while continuing your other activities.**

This release connects the voice interaction lifecycle to the desktop HUD, improves speech interruption behavior and introduces optional spoken background-task notifications.

---

# 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the accumulated implementation through R053 and the new voice integration components.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Voice session controller | :chatgpt-content-reference{index="3"} |
| Updated ambient HUD | :chatgpt-content-reference{index="4"} |
| Voice session tests | :chatgpt-content-reference{index="5"} |
| Desktop voice tests | :chatgpt-content-reference{index="6"} |
| Voice regression results | :chatgpt-content-reference{index="7"} |
| Desktop regression results | :chatgpt-content-reference{index="8"} |
| Desktop voice test results | :chatgpt-content-reference{index="9"} |
| Technical documentation | :chatgpt-content-reference{index="10"} |

---

# 02. Core Mental Model — Ambient Collaboration

AMBIOS should eventually behave more like a colleague available in your workstation than a conventional chatbot that requires your continuous attention.

Consider the following intended interaction.

| Human interaction | Intended AMBIOS behavior |
|---|---|
| “Ambios, what are you working on?” | Retrieve canonical assignment status |
| “Check mo yung repository habang naglalaro ako.” | Prepare an investigation proposal |
| “Tell me when you're finished.” | Arrange a completion notification |
| “Stop talking for now.” | Interrupt speech without cancelling assignments |
| “Ano na status ng investigation?” | Retrieve progress |
| “Cancel the investigation.” | Present an explicit cancellation confirmation |
| “I'm going to play a game.” | Offer to change resource operating mode |

These are target interactions, not all currently supported natural-language commands.

The fundamental distinction is that AMBIOS maintains three separate lifecycles.

```mermaid
flowchart TB
    HUMAN[Human Director]

    HUMAN --> VOICE
    HUMAN --> TASK

    subgraph INTERACTION[Interaction Lifecycle]
        VOICE[Voice Session]
        CHAT[Conversation]
        SPEECH[Speech Playback]
        VOICE --> CHAT
        CHAT --> SPEECH
    end

    subgraph OPERATIONS[Operational Lifecycle]
        TASK[Authorized Assignment]
        COS[Chief of Staff]
        WORKER[Specialist]
        REVIEW[Reviewer]
        RESULT[Accepted Artifact]

        TASK --> COS
        COS --> WORKER
        WORKER --> REVIEW
        REVIEW --> RESULT
    end

    RESULT --> NOTIFY[Completion Notification]
    NOTIFY --> SPEECH

    CHAT -->|Proposal only| TASK
```

Stopping one lifecycle must not unintentionally terminate another.

---

# 03. Voice Interaction Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    ACTIVATE[Explicit Record Action]
    CAPTURE[Microphone Capture]
    STT[Speech Recognition]
    SESSION[Voice Session Controller]
    ROUTER[Conversation Router]

    HUMAN --> ACTIVATE
    ACTIVATE --> SESSION
    SESSION --> CAPTURE
    CAPTURE --> STT
    STT --> ROUTER

    ROUTER --> STATUS[Canonical Status]
    ROUTER --> CHAT[Conversational Response]
    ROUTER --> PROPOSAL[Assignment Proposal]
    ROUTER --> CONFIRM[Cancellation Confirmation Required]

    PROPOSAL --> AUTH[Human Authorization]
    AUTH --> DAEMON[Canonical Daemon]

    CHAT --> TTS[Speech Synthesis]
    DAEMON --> NOTIFY[Completion Notification]
    NOTIFY --> TTS

    TTS --> FENCE[Speech Generation Fence]
    FENCE --> PLAYBACK[Audio Playback]
    PLAYBACK --> HUMAN

    MUTE[Mute or Escape] --> FENCE
```

### Component responsibilities

| Component | Responsibility | Status |
|---|---|---|
| Microphone adapter | Capture bounded audio | Existing implementation |
| Speech recognition | Convert audio into text | Existing whisper.cpp adapter |
| Voice session | Manage interaction lifecycle | New |
| Conversation router | Classify and route requests | Existing |
| Governance | Authorize operational actions | Existing |
| Speech synthesis | Generate spoken responses | Existing eSpeak adapter |
| Speech generation fence | Reject obsolete speech output | New |
| Completion announcements | Notify human of terminal assignments | New |
| Resource scheduler | Coordinate inference admission | Integration pending |

---

# 04. Voice Interaction State Machine

The new `VoiceSession` controller introduces an explicit lifecycle for voice interaction.

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> Recording: Explicit activation
    Recording --> Transcribing: Valid audio captured
    Transcribing --> Routing: Transcript available
    Routing --> Idle: Result returned

    Recording --> Idle: Capture failure
    Transcribing --> Idle: Recognition failure
    Routing --> Idle: Routing failure
```

| State | Responsibility |
|---|---|
| `idle` | Await explicit human activation |
| `recording` | Capture bounded microphone input |
| `transcribing` | Convert captured audio into text |
| `routing` | Interpret the transcript |
| Return to `idle` | Release the interaction lifecycle |

The session returns to its idle state even when capture, transcription or routing raises an exception.

### Example implementation usage

```python
from session import VoiceSession

session = VoiceSession(
    conversation=conversation,
    record=record_audio,
    stt=recognize_audio,
)

result = session.activate(confirmed=True)
```

The activation flag represents explicit interaction through a trusted local client. It is not independent authentication of the human's identity.

---

# 05. Audio Capture & Privacy

The voice session continues using the existing bounded audio adapters.

| Parameter | Current baseline |
|---|---|
| Sample rate | 16,000 Hz |
| Channels | Mono |
| Sample format | Signed PCM 16-bit |
| Default HUD recording | 5 seconds |
| Maximum recording duration | 15 seconds |
| Maximum accepted PCM payload | 480,000 bytes |
| Speech recognition | whisper.cpp |
| Language selection | Automatic |
| Speech synthesis | eSpeak |
| Continuous listening | Disabled |
| Wake-word detection | Not implemented |

### Audio lifecycle

```mermaid
flowchart LR
    MIC[Microphone] --> PCM[Temporary PCM]
    PCM --> VALIDATE[Validate Audio Bounds]
    VALIDATE --> STT[Speech Recognition]
    STT --> TEXT[Temporary Transcript]
    TEXT --> ROUTER[Conversation Router]

    PCM --> RELEASE[Release Audio Reference]
```

The existing speech recognition adapter uses temporary RAM-backed WAV storage.

This reduces unnecessary persistent storage but does not guarantee secure erasure or prevent operating-system swapping.

---

# 06. Speech Interruption Protection

## The problem

Consider this sequence:

1. AMBIOS begins synthesizing a spoken response.
2. You press Mute or Escape.
3. Speech synthesis finishes after the interruption.
4. The outdated response unexpectedly starts playing.

Simply stopping the currently active audio process is insufficient because a pending synthesis operation may produce new audio afterward.

R054 introduces a **speech generation fence** to address this behavior.

```mermaid
sequenceDiagram
    participant H as Human
    participant HUD as Desktop HUD
    participant TTS as Speech Synthesis
    participant F as Speech Fence
    participant P as Playback

    HUD->>F: Request generation ticket
    F-->>HUD: Ticket 0
    HUD->>TTS: Synthesize response

    H->>HUD: Press Mute
    HUD->>F: Invalidate generation
    F->>P: Interrupt playback

    TTS-->>HUD: Audio ready
    HUD->>F: Deliver with ticket 0
    F-->>HUD: Reject obsolete audio
```

### Implemented behavior

| Event | Result |
|---|---|
| Mute | Interrupt playback and invalidate pending speech |
| Escape | Same interruption behavior |
| Start new recording | Invalidate previous speech |
| Close HUD | Invalidate speech and interrupt playback |
| Obsolete synthesis finishes | Discard audio |
| Current synthesis finishes | Permit playback |

Mute does not cancel the underlying assignment or guarantee termination of the synthesis subprocess itself. It also does not permanently disable future announcements.

---

# 07. Spoken Background Assignment Notifications

AMBIOS can now optionally announce when background assignments reach terminal states.

### Example

You submit an investigation, minimize AMBIOS and continue working.

When the HUD observes the assignment's terminal state, it displays the notification and can announce:

> One background assignment reached a terminal state. Check the display.

The current implementation deliberately uses generic announcements rather than reading potentially sensitive repository findings aloud.

| Assignment state | Visual notification | Optional speech |
|---|---|---|
| Completed | Yes | Yes |
| Failed | Yes | Yes |
| Cancelled | Yes | Yes |
| Historical terminal assignment | Suppressed on initial poll | No |
| Previously announced assignment | Session-deduplicated | No repeat |

### Notification architecture

```mermaid
flowchart LR
    DAEMON[Canonical Daemon]
    STATE[Persistent Task State]
    HUD[HUD Polling]
    DEDUP[Session Deduplication]
    DISPLAY[Visual Notification]
    OPT{Speech Enabled?}
    TTS[Generic Announcement]
    PLAY[Playback]

    DAEMON --> STATE
    STATE --> HUD
    HUD --> DEDUP
    DEDUP --> DISPLAY
    DEDUP --> OPT
    OPT -->|Yes| TTS
    TTS --> PLAY
```

Notifications remain best-effort and session-scoped. Spoken notifications are not durable, and the HUD must remain running to announce them.

---

# 08. Voice Is Not Operational Authority

The original AMBIOS permission-boundary concept remains intact.

| Spoken request | Permitted behavior |
|---|---|
| Request task status | Retrieve status |
| Request investigation | Generate proposal |
| Request cancellation | Return confirmation-required result |
| Request unrestricted filesystem access | Cannot grant permissions |
| Request arbitrary execution | Cannot create new capabilities |
| Request emergency stop | Requires a separate trusted interaction |
| Request permission expansion | Cannot authorize expansion |

```mermaid
flowchart TD
    VOICE[Voice Transcript]
    INTENT[Intent Classification]
    DECISION{Intent}

    VOICE --> INTENT
    INTENT --> DECISION

    DECISION --> CHAT[Conversational Response]
    DECISION --> STATUS[Status Retrieval]
    DECISION --> PROPOSAL[Assignment Proposal]
    DECISION --> CANCEL[Cancellation Proposal]

    PROPOSAL --> HUMAN[Explicit Human Interaction]
    CANCEL --> HUMAN

    HUMAN --> GOV[Deterministic Governance]
    GOV --> EXEC[Authorized Operation]
```

**Speech recognition identifies what was said. It does not establish who is authorized to perform the requested operation.**

---

# 09. Actual Automated Test Results

Twenty-two targeted tests were executed across three separate test runs.

## Voice session and gateway

```text
----------------------------------------------------------------------
Ran 13 tests in 0.015s

OK
```

## Desktop and canonical daemon integration

```text
----------------------------------------------------------------------
Ran 7 tests in 5.220s

OK
```

## New desktop voice integration

```text
----------------------------------------------------------------------
Ran 2 tests in 0.301s

OK
```

### New qualification coverage

| Test | Verified behavior | Result |
|---|---|---|
| `test_lifecycle` | Recording and transcription state transitions | PASS |
| `test_denied` | Explicit activation required | PASS |
| `test_failure` | Return to idle following failure | PASS |
| `test_cancel_proposal` | Voice cancellation does not dispatch cancellation | PASS |
| `test_mute_fence` | Obsolete audio rejected | PASS |
| `test_late_synthesis` | HUD rejects synthesis completed after mute | PASS |
| `test_notification` | Historical suppression and notification deduplication | PASS |
| **Total new tests** | | **7/7** |

### Consolidated targeted results

| Subsystem | Tests passed |
|---|---:|
| New voice session | 5 |
| Existing voice gateway | 8 |
| Existing ambient HUD | 6 |
| Actual daemon/HUD integration | 1 |
| New desktop voice integration | 2 |
| **Total** | **22** |

### Evidence boundaries

| Qualification | Evidence |
|---|---|
| Voice lifecycle | Actual unit tests |
| Speech generation fence | Actual unit tests |
| Desktop integration | Actual Tkinter under Xvfb |
| Background assignment independence | Actual daemon subprocess |
| Speech synthesis | Actual eSpeak WAV generation |
| Microphone capture | Mocked or unqualified |
| Speech recognition | Mocked |
| Physical audio playback | Unqualified |
| Actual LLM reasoning | Not executed |
| Full project regression | Not rerun |

---

# 10. Target Workstation Voice Stack

For your existing AMD-based workstation and zero-cost requirement, the proposed voice stack remains lightweight.

| Layer | Technology candidate | Status |
|---|---|---|
| Operating system | Ubuntu 24.04 LTS | Target |
| Audio capture | ALSA | Implemented adapter |
| Future audio integration | PipeWire | Pending |
| Speech recognition | whisper.cpp | Implemented adapter |
| Conversation intelligence | Local quantized LLM | Unqualified |
| Inference acceleration | llama.cpp Vulkan | Unqualified |
| Speech synthesis | eSpeak | Tested baseline |
| Natural speech synthesis | Kokoro | Future candidate |
| Voice activity detection | Silero VAD | Future candidate |
| Wake-word detection | Undecided | Deferred |
| Desktop interface | Tkinter | Tested prototype |
| Production interface | Tauri | Planned |

The intention is to avoid loading multiple large models unnecessarily, particularly when your RX 6700 XT is already being used for gaming, rendering or ComfyUI.

---

# 11. Running R054

Download :chatgpt-content-reference{index="1"}.

```bash
unzip ambios-r054.zip
cd ambios-r054
```

### Execute voice tests

```bash
cd services/voice

python3 -m unittest -v \
  test_session \
  test_voice_gateway
```

### Execute desktop integration tests

```bash
cd ../desktop

xvfb-run -a python3 -m unittest -v \
  test_ambient_hud \
  test_mvp_hud \
  test_voice_hud
```

### Start the canonical daemon

From the project root:

```bash
python3 packaging/launch.py serve
```

### Launch the HUD

In a separate terminal:

```bash
python3 packaging/launch.py hud
```

### Optional voice configuration

Configure the existing runtime settings at:

```text
~/.config/ambios/config.json
```

```json
{
  "port": 8080,
  "model": "local",
  "stt_model": "/absolute/path/to/whisper-model.bin",
  "speak": true
}
```

This assumes that a compatible local inference server, whisper.cpp executable, speech recognition model and audio dependencies are already installed.

Enable conversational text transfer explicitly:

```bash
python3 packaging/launch.py hud \
  --authorize-text-transfer
```

AMBIOS does not automatically download models, start an inference server or enable cloud fallback.

---

# 12. Updated Repository Structure

```text
ambios-r054/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
│   ├── launch.py
│   └── install.py                    # Version updated
│
├── services/
│   ├── core/
│   ├── workforce/
│   ├── memory/
│   ├── isolation/
│   ├── scheduler/
│   │
│   ├── voice/
│   │   ├── voice_gateway.py
│   │   ├── session.py                # NEW
│   │   ├── test_session.py           # NEW
│   │   ├── test_voice_gateway.py
│   │   ├── r054-results.txt          # NEW
│   │   └── R054.md                   # NEW
│   │
│   └── desktop/
│       ├── ambient_hud.py            # UPDATED
│       ├── test_ambient_hud.py
│       ├── test_mvp_hud.py
│       ├── test_voice_hud.py         # NEW
│       ├── r054-results.txt          # NEW
│       └── r054-voice-hud-results.txt
│
├── qualification/
├── experiments/
└── docs/
```

---

# 13. Implementation Coverage

| ID | Component | R054 status |
|---|---|---|
| VOI-001 | Voice interaction state machine | 🟢 Implemented |
| VOI-002 | Explicit microphone activation | 🟢 Integrated |
| VOI-003 | Speech recognition integration | 🟢 Adapter integrated |
| VOI-004 | Speech synthesis lifecycle | 🟢 Implemented |
| VOI-005 | Playback interruption | 🟢 Tested |
| VOI-006 | Conversational session history | ⚪ Pending |
| VOI-007 | Multilingual voice evaluation | ⚪ Physical evaluation pending |
| VOI-008 | Voice inference admission | ⚪ Pending |
| VOI-009 | Background task independence | 🟢 Regression passed |
| VOI-010 | Completion notification speech | 🟢 Tested |
| VOI-011 | Audio privacy controls | 🟡 Partial |
| VOI-012 | Physical audio qualification | ⚪ Pending |
| VOI-013 | Speech latency measurement | ⚪ Pending |
| VOI-014 | Voice activity detection | ⚪ Pending |
| VOI-015 | Wake-word activation | Deferred |

---

# 14. Engineering Decisions & Remaining Limitations

| Decision or limitation | Explanation |
|---|---|
| Explicit recording instead of continuous listening | Preserve privacy and reduce resource consumption |
| Generation-based speech interruption | Prevent outdated synthesis from starting playback |
| Generic completion announcements | Avoid unnecessarily speaking sensitive findings |
| Session-scoped notifications | No durable notification delivery yet |
| Serialized voice session | Assumes a single HUD interaction worker |
| Existing CLI voice gateway | Unchanged |
| Recording interruption | Not implemented |
| Conversational history | Not implemented |
| Natural speech quality | eSpeak baseline only |
| Resource scheduler | Not integrated into inference paths |
| HUD responsiveness | Single worker can delay polling during inference |
| Provider termination | Not independently enforced |
| Installer | Version updated, installation not tested |
| Physical workstation | Not accessed |
| Full regression | Not rerun |
| Independent isolation | Still unqualified |
| GitHub repository changes | None |

I selected the voice state transitions, generation-fence mechanism, generic announcement wording and HUD integration strategy without requesting individual approval.

The primary blocker remains physical workstation qualification. Actual microphone recognition, natural conversation quality, inference latency and resource coexistence have not yet been demonstrated.

---

# Next Phase — AMB-R055
## Intelligent Chief of Staff & Objective Decomposition

This is one of the most important upcoming milestones because it begins transitioning AMBIOS from a collection of deterministic services into a reasoning-based workforce.

The existing Chief of Staff follows a predefined research-and-review sequence. R055 should introduce the ability to interpret objectives and propose structured delegation plans.

## 15. Target Organizational Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Intelligent Chief of Staff]

    HUMAN --> COS
