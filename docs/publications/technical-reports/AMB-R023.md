---
source_id: "AMB-R023"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-051-bbb21cee-22e6-47c0-b674-080c7a7538d8.md"
release_id: "R023"
---

# AMBIOS AI — AMB-R023
## Ambient Voice Pipeline, Speech Interaction & Independent Conversation Lifecycle

| Metadata | Status |
|---|---|
| Research ID | `AMB-R023` |
| Previous phase | Desktop Presence |
| Current phase | Ambient Voice Interaction |
| Project version | Foundation v0.10 |
| Experiments | FE-006 / FE-007 |
| New automated tests | **9/9 passed** |
| Speech synthesis | Actual offline audio generated |
| Speech recognition | Mock provider |
| Daemon integration | Tested |
| Evidence level | E3 — Executed prototype |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="9"}**

This release preserves the previous engineering foundation and introduces the first voice-interaction pipeline connected to the AMBIOS background daemon.

| Deliverable | File |
|---|---|
| Voice pipeline | :chatgpt-content-reference{index="10"} |
| Automated test suite | :chatgpt-content-reference{index="11"} |
| Actual test results | :chatgpt-content-reference{index="12"} |
| Generated speech sample | :chatgpt-content-reference{index="13"} |
| Experiment documentation | :chatgpt-content-reference{index="14"} |
| Updated roadmap | :chatgpt-content-reference{index="15"} |
| Security boundaries | :chatgpt-content-reference{index="16"} |

The ZIP archive passed its integrity check.

---

## 02. Architectural Significance

This phase addresses the original motivation behind AMBIOS: being able to communicate with your AI workforce through your microphone while developing software, gaming or performing unrelated activities.

AMBIOS should not require your continuous attention to complete an assignment.

The architecture therefore separates four lifecycles.

| Lifecycle | Responsibility | Independence |
|---|---|---|
| Audio session | Listening and speaking | Temporary |
| Conversation | Human–AI interaction | Independent of assignments |
| Assignment | Human-delegated objective | Durable |
| Execution | Specialist and worker activity | Background managed |

Interrupting AMBIOS while it is speaking should not automatically cancel the assignment it is working on.

Closing the voice interface should not destroy accepted assignments.

---

## 03. Ambient Voice Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    MIC[Microphone]
    PTT[Explicit Activation]
    BUFFER[Volatile Audio Buffer]
    VAD[Voice Activity Detection]
    STT[Speech Recognition]
    INTENT[Intent Router]

    HUMAN -.-> MIC
    MIC -.-> PTT
    PTT --> BUFFER
    BUFFER -.-> VAD
    BUFFER --> STT
    VAD -.-> STT
    STT --> INTENT

    INTENT --> CONV[Conversation Response]
    INTENT --> IPC[Local IPC]
    IPC --> DTK[Durable Task Kernel]
    DTK --> WORKER[Background Worker]

    CONV --> TTS[Speech Synthesis]
    IPC --> TTS
    TTS -.-> SPEAKER[Audio Playback]
    SPEAKER -.-> HUMAN
```

Solid connections represent components exercised by the current prototype, including mock transcription. Dashed connections represent pending physical audio and speech-processing integrations.

---

## 04. Implementation Progress

| Capability | Status |
|---|---|
| Explicit listening activation | Implemented |
| Volatile audio buffer | Implemented |
| PCM audio input contract | Implemented |
| Audio-size restriction | Tested |
| Listening cancellation | Tested |
| Speech recognition interface | Implemented |
| Deterministic transcription provider | Tested |
| Intent routing | Implemented |
| Voice-originated assignment submission | Tested with injected transcript |
| Durable acknowledgement | Tested |
| Assignment status retrieval | Implemented |
| Idempotent submission retry | Tested |
| Offline speech synthesis | Tested |
| Actual WAV generation | Tested |
| Logical speech interruption | Tested |
| Independent assignment lifecycle | Tested |
| Physical microphone capture | Pending |
| Actual speech recognition | Pending |
| Voice activity detection | Pending |
| Audio playback | Pending |
| Acoustic interruption | Pending |
| Desktop voice integration | Pending |
| Wake-word detection | Deferred |
| Mobile voice interaction | Deferred |

---

## 05. AMBIOS Voice Interaction Gateway — AVG

The proposed Voice Interaction Gateway is responsible for converting human speech into controlled interactions with AMBIOS.

It should not become another independent agent runtime.

```mermaid
flowchart LR
    AUDIO[Audio Input]
    AVG[Voice Interaction Gateway]
    STT[STT Provider]
    ROUTER[Intent Router]
    CONV[Conversation Engine]
    DTK[Task Kernel]
    TTS[TTS Provider]

    AUDIO --> AVG
    AVG --> STT
    STT --> ROUTER
    ROUTER --> CONV
    ROUTER --> DTK
    CONV --> TTS
    DTK --> TTS
```

### Subsystem responsibilities

| Component | Responsibility |
|---|---|
| Activation Controller | Determines when listening is permitted |
| Audio Buffer | Temporarily holds captured audio |
| STT Adapter | Converts speech into text |
| Intent Router | Determines interaction category |
| Conversation Engine | Handles conversational responses |
| Assignment Bridge | Submits durable objectives |
| TTS Adapter | Converts responses into speech |
| Playback Controller | Manages audible output |
| Attention Manager | Determines when to interrupt the human |
| Privacy Controller | Controls audio retention and transfer |

The current implementation covers a narrow subset of these responsibilities.

---

## 06. Voice Technology Candidate Registry

| Candidate ID | Technology | Intended role | Decision |
|---|---|---|---|
| AMB-C007 | openWakeWord | Wake-word detection | Evaluate later |
| AMB-C008 | Silero VAD | Speech boundary detection | Leading candidate |
| AMB-C009 | whisper.cpp | Local speech recognition | Leading candidate |
| AMB-C010 | faster-whisper | Alternative STT | Benchmark |
| AMB-C011 | sherpa-onnx | Lightweight speech processing | Evaluate |
| AMB-C012 | Kokoro | Natural speech synthesis | Leading candidate |
| AMB-C013 | Piper | Lightweight synthesis | Alternative |
| AMB-C014 | Pipecat | Realtime voice orchestration | Leading candidate |
| AMB-C015 | LiveKit Agents | Realtime voice framework | Comparative candidate |
| AMB-C049 | CPAL | Native audio integration | Future integration |
| R023 baseline | eSpeak | Offline synthesis testing | Temporary |

### Candidate repositories

| Technology | Repository |
|---|---|
| openWakeWord | [dscripka/openWakeWord](https://github.com/dscripka/openWakeWord?utm_source=chatgpt.com) |
| Silero VAD | [snakers4/silero-vad](https://github.com/snakers4/silero-vad?utm_source=chatgpt.com) |
| whisper.cpp | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp?utm_source=chatgpt.com) |
| faster-whisper | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper?utm_source=chatgpt.com) |
| sherpa-onnx | [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx?utm_source=chatgpt.com) |
| Kokoro | [hexgrad/Kokoro](https://github.com/hexgrad/Kokoro?utm_source=chatgpt.com) |
| Pipecat | [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat?utm_source=chatgpt.com) |
| LiveKit Agents | [livekit/agents](https://github.com/livekit/agents?utm_source=chatgpt.com) |
| CPAL | [RustAudio/cpal](https://github.com/RustAudio/cpal?utm_source=chatgpt.com) |

These are retained research candidates. No new source audit or comparative framework benchmark was performed during R023.

---

## 07. Voice Activation Lifecycle

The first implementation uses explicit activation rather than continuous microphone monitoring.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Listening: Explicit activation
    Listening --> Transcribing: Release
    Listening --> Idle: Abort
    Listening --> Idle: Audio limit exceeded
    Transcribing --> Routing
    Routing --> Conversation
    Routing --> AssignmentSubmission
    Conversation --> Response
    AssignmentSubmission --> Response
    Response --> Idle
```

### Activation strategy

| Mode | Intended behavior | Status |
|---|---|---|
| Push-to-talk | Listen only during explicit activation | Logical baseline |
| Toggle listening | Start and stop manually | Future |
| Wake word | Activate through local detection | Deferred |
| Continuous conversation | Maintain an active conversational session | Deferred |
| Silent mode | Text-only interaction | Existing desktop baseline |
| Remote voice | Receive speech from paired phone | Deferred |

Starting with explicit activation reduces privacy risks and implementation complexity before introducing always-available listening.

---

## 08. Audio Processing Contract

The initial voice interface accepts supplied PCM audio bytes.

| Property | Experimental configuration |
|---|---|
| Sample rate | 16 kHz assumed |
| Channels | Mono assumed |
| Sample format | PCM signed 16-bit assumed |
| Maximum buffered samples | 240,000 |
| Maximum audio bytes | 480,000 |
| Equivalent audio duration | 15 seconds |
| Input storage | In-memory buffer |
| Raw input persistence | Not implemented |
| Cloud audio transfer | Not exposed |

### Audio processing lifecycle

```mermaid
flowchart TD
    INPUT[Supplied Audio]
    ACTIVE{Listening Activated?}
    VALID{Valid Size and Format Alignment?}
    BUFFER[Temporary Buffer]
    RELEASE[Release Activation]
    STT[Transcription Adapter]
    CLEAR[Clear Input Buffer]
    ROUTE[Intent Router]
    REJECT[Reject Input]

    INPUT --> ACTIVE
    ACTIVE -->|No| REJECT
    ACTIVE -->|Yes| VALID
    VALID -->|No| REJECT
    VALID -->|Yes| BUFFER
    BUFFER --> RELEASE
    RELEASE --> STT
    STT --> CLEAR
    CLEAR --> ROUTE
```

The prototype checks byte alignment and size. It cannot independently verify that supplied audio actually uses the declared sample rate or channel configuration.

The 15-second restriction is a sample-count limit, not an enforced wall-clock listening deadline.

---

## 09. Voice Intent Routing

AMBIOS should distinguish conversational interaction from instructions that create durable work.

### Target intent categories

| Intent | Example | Intended action |
|---|---|---|
| Conversation | “What is WebMCP?” | Answer directly |
| Delegation | “Investigate this repository.” | Create assignment |
| Status inquiry | “What are you working on?” | Retrieve canonical status |
| Clarification | “What information do you need?” | Resolve missing context |
| Modification | “Focus on the security architecture.” | Update authorized assignment |
| Cancellation | “Cancel the repository investigation.” | Identify task and authorize cancellation |
| Approval | “Allow that operation.” | Require appropriate human confirmation |
| Interruption | “Wait, stop talking.” | Interrupt speech |
| Emergency | “Stop everything.” | Invoke qualified emergency control |

### Current implemented routing

| Transcript | Actual behavior |
|---|---|
| `delegate: inspect fixture` | Submit durable simulated assignment |
| `status` | Retrieve assignment-state counts |
| Other text | Return fixed conversational help |
| `stop` | No privileged operation |
| `approve` | No privileged operation |

Natural-language intent classification is not yet implemented.

The explicit `delegate:` prefix establishes a deterministic baseline and prevents ordinary conversation from accidentally becoming a task.

---

## 10. Durable Voice Delegation

One of the most important requirements is that AMBIOS acknowledges work only after the daemon accepts it.

```mermaid
sequenceDiagram
    participant H as Human
    participant V as Voice Gateway
    participant D as AMBIOS Daemon
    participant K as Task Kernel
    participant W as Worker

    H->>V: Delegation transcript
    V->>V: Validate intent
    V->>D: Submit objective and request key
    D->>K: Persist assignment
    K-->>D: Assignment identifier
    D-->>V: Accepted
    V-->>H: Prepare acknowledgement

    Note over H,V: Voice session can close

    D->>W: Dispatch trusted fixture
    W-->>D: Return simulation result
    D->>K: Persist artifact
```

The integration test exercises this flow using an injected transcript and an actual daemon subprocess.

### Implemented acknowledgement

> Assignment accepted in simulation mode.

This wording deliberately avoids claiming that an intelligent specialist is already performing real research.

---

## 11. Independent Conversation and Assignment Lifecycles

This architectural separation is essential to the ambient experience.

| Human interaction | Conversation effect | Assignment effect |
|---|---|---|
| Stop listening | End audio capture | None |
| Close voice interface | End current session | Continue |
| Ask for status | Create response | Continue |
| Interrupt speech | Stop output | Continue |
| Submit another objective | New interaction | New assignment |
| Cancel selected task | Confirm intention | Cancel selected assignment |
| Emergency stop | Critical notification | Stop governed execution |

The last two operations remain outside the current voice interface.

### FE-007 qualification

| Behavior | Evidence |
|---|---|
| Assignment survives voice-client destruction | Tested |
| Conversation does not automatically create tasks | Tested |
| Logical speech interruption does not cancel tasks | Tested |
| Assignment persists through daemon | Tested |
| Multiple independent conversations | Pending |
| Real acoustic barge-in | Pending |
| Simultaneous listening and workforce execution | Pending physical audio testing |

---

## 12. Speech Synthesis

Actual offline speech synthesis was performed using the available eSpeak executable.

**:chatgpt-content-reference{index="17"}**

The generated speech says:

> Assignment accepted in simulation mode.

### Synthesis implementation

| Property | Status |
|---|---|
| Actual synthesized audio | Generated |
| External API | Not used |
| Internet requirement | None for installed synthesizer |
| Output format | WAV |
| Audio validation | WAV parser and nonempty audio |
| Synthesis timeout | 10 seconds |
| Maximum text length | 500 characters |
| Audio playback | Not implemented |
| Streaming synthesis | Pending |
| Natural conversational voice | Pending |

eSpeak is a temporary engineering fixture, not the intended final AMBIOS voice.

Kokoro and Piper remain candidates for more natural and lightweight speech synthesis.

---

## 13. Speech Interruption and Barge-In

The production voice interface should allow the human to interrupt AMBIOS without destroying the underlying operational workflow.

```mermaid
flowchart LR
    SPEAK[AMBIOS Speaking]
    INTERRUPT[Human Interrupts]
    PLAYBACK[Stop Audio Playback]
    LISTEN[Return to Listening]
    TASK[Background Assignment]

    SPEAK --> INTERRUPT
    INTERRUPT --> PLAYBACK
    PLAYBACK --> LISTEN

    TASK --> CONTINUE[Continue Execution]
```

### Proposed interruption categories

| Interruption | Intended effect |
|---|---|
| Speech interruption | Stop audio playback |
| Listening interruption | Discard current capture |
| Conversation interruption | Stop conversational generation |
| Assignment cancellation | Revoke selected task execution |
| Emergency interruption | Revoke and terminate managed execution |

The current prototype only changes a logical speaking-state flag. It does not control an actual audio playback device.

Real barge-in latency therefore remains unmeasured.

---

## 14. Voice Privacy and Security

Voice interaction introduces additional trust boundaries.

| Requirement | Current status |
|---|---|
| Explicit listening activation | Implemented |
| Reject audio before activation | Tested |
| Bounded audio buffer | Tested |
| Clear buffer after transcription | Tested |
| Discard aborted audio | Tested |
| No raw input audio files created | Implemented |
| No cloud audio transmission | Implemented for fixture |
| No voice-based privileged approvals | Implemented |
| No voice-based emergency reset | Not exposed |
| Secure memory erasure | Not guaranteed |
| Microphone permission management | Pending |
| Visible recording indicator | Pending |
| Hardware-backed authorization | Pending |
| Audio replay resistance | Pending |

**Voice is an interaction mechanism, not proof of identity.**

A recording, synthetic voice or another person speaking near the microphone must not automatically obtain access to sensitive operations.

Python buffer clearing also does not guarantee secure erasure of every temporary memory copy.

---

## 15. Actual Automated Test Results

All nine new tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_activation` | Reject audio before explicit activation | PASS |
| `test_release` | Transcribe fixture and clear buffer | PASS |
| `test_overflow` | Reject excessive audio input | PASS |
| `test_abort` | Discard audio without submitting work | PASS |
| `test_conversation` | Ordinary text cannot invoke privileged operations | PASS |
| `test_retry` | Preserve submission key after uncertain response | PASS |
| `test_interrupt` | Logical interruption does not invoke cancellation | PASS |
| `test_synthesis` | Generate actual offline WAV audio | PASS |
| `test_daemon` | Assignment completes after voice-client destruction | PASS |

Actual execution output:

```text
test_abort ... ok
test_activation ... ok
test_conversation ... ok
test_daemon ... ok
test_interrupt ... ok
test_overflow ... ok
test_release ... ok
test_retry ... ok
test_synthesis ... ok

----------------------------------------------------------------------
Ran 9 tests in 2.700s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 9 |
| Tests passed | 9 |
| Tests failed | 0 |
| Test duration | 2.700 seconds |
| Real daemon subprocess | Yes |
| Actual speech synthesis | Yes |
| Actual microphone capture | No |
| Real speech recognition | No |
| API expenditure | $0 |

:chatgpt-content-reference{index="18"}

---

## 16. Workstation-Aware Voice Strategy

Considering your existing workstation configuration:

| Hardware | Configuration |
|---|---|
| Processor | AMD Ryzen 7 5700X |
| CPU cores / threads | 8 / 16 |
| GPU | AMD Radeon RX 6700 XT |
| VRAM | 12 GB |
| System RAM | 16 GB DDR4 |
| Primary OS | Ubuntu 24.04 LTS |

AMBIOS should avoid allocating all voice and intelligence workloads to the GPU simultaneously.

### Proposed workload distribution

| Workload | Preferred initial execution |
|---|---|
| Wake-word detection | CPU |
| Voice activity detection | CPU |
| Audio capture | CPU |
| Speech recognition | CPU or Vulkan, benchmark dependent |
| Speech synthesis | CPU initially |
| Conversational intelligence | Local or authorized cloud |
| Specialist intelligence | Configurable provider |
| Governance | CPU |
| Durable persistence | CPU |
| Desktop interface | Lightweight native shell |

### Candidate voice configurations

| Configuration | STT | Intelligence | TTS |
|---|---|---|---|
| A — Hybrid | Local | Authorized cloud | Local |
| B — Fully local | Local | Local | Local |
| C — Cloud recognition | Cloud | Cloud | Local |
| D — Cloud synthesis | Local | Cloud | Cloud |

**Configuration A remains the leading initial experiment**, subject to actual latency, privacy, availability and resource measurements.

The fully local configuration should remain supported as an architectural objective rather than an immediate hardware-performance guarantee.

---

## 17. Voice Performance Qualification Targets

| Metric | Proposed target | Measured |
|---|---:|---|
| Push-to-talk activation | P95 ≤100 ms | No |
| First audible response | Median ≤2 seconds | No |
| First audible response | P95 ≤4 seconds | No |
| Speech interruption | P95 ≤300 ms | No |
| Validated assignment acknowledgement | P95 ≤500 ms | No |
| Wake-word recognition | ≥95% | No |
| False wake-word activation | ≤1 per 8 hours | No |
| Idle system CPU | ≤2% target | No |
| Raw input audio persistence | Disabled by default | Fixture only |

The automated test duration must not be interpreted as speech-to-response latency.

### Future language evaluation

| Language | Qualification objective |
|---|---|
| English |
