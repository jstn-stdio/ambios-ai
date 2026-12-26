---
source_id: "AMB-R024"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-050-bbb21c93-7c3b-4b9f-977d-88bb296f25cf.md"
release_id: "R024"
---

# AMBIOS AI — AMB-R024
## Integrated Workforce Runtime & First End-to-End Vertical Slice

| Metadata | Status |
|---|---|
| Research ID | `AMB-R024` |
| Previous phase | Ambient Voice Pipeline |
| Current phase | Integrated Workforce Runtime |
| Project version | Foundation v0.11 |
| Primary experiment | FE-017 |
| Validation scenario | VS-001 — Partial |
| New automated tests | **4/4 passed** |
| Evidence level | E3 — Executed integration prototype |
| Workforce integration | Implemented |
| External API expenditure | $0 |
| Real model intelligence | Pending |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release connects the previously independent intelligence harness, specialist workforce, execution supervisor, durable task kernel and voice interaction client into a single experimental execution path.

| Deliverable | File |
|---|---|
| Integrated workforce runtime | :chatgpt-content-reference{index="1"} |
| Integration test suite | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Experiment documentation | :chatgpt-content-reference{index="4"} |
| Project roadmap | :chatgpt-content-reference{index="5"} |
| Security boundaries | :chatgpt-content-reference{index="6"} |

The ZIP archive passed its integrity check. Previous experimental implementations remain preserved.

---

## 02. Architectural Significance

Until R023, AMBIOS consisted primarily of individually tested architectural components.

| Previous component | Previous limitation |
|---|---|
| Durable Task Kernel | Executed fixed simulations |
| Execution Supervisor | Managed workers without intelligence |
| Intelligence Gateway | Operated independently |
| Specialist Workforce | Executed outside the daemon |
| Desktop interface | Connected to simulation runtime |
| Voice interface | Submitted simulated assignments |
| Verification | Operated within isolated experiments |

R024 introduces an execution path in which a submitted assignment can trigger the existing workforce inside a managed subprocess and persist its structured findings.

**AMBIOS is beginning to operate as one system rather than a collection of independent experiments.**

The result is still synthetic, but the architectural connections are now executable.

---

## 03. Integrated System Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph PRESENCE[Ambient Presence Layer]
        VOICE[Voice Transcript Gateway]
        DESKTOP[Desktop Client]
        CLI[CLI]
    end

    HUMAN --> PRESENCE
    PRESENCE --> IPC[Local IPC]

    subgraph CORE[AMBIOS Daemon]
        DTK[Durable Task Kernel]
        SCHEDULER[Automatic Scheduler]
        SUP[Workforce Supervisor]
        STOP[Emergency Control]
        GATE[Deterministic Acceptance Gate]
    end

    IPC --> DTK
    DTK --> SCHEDULER
    SCHEDULER --> SUP
    STOP --> SUP

    subgraph WORKER[Managed Workforce Process]
        COS[Chief of Staff]
        RESEARCHER[Researcher]
        HARNESS[Native Agent Harness]
        MOCK[Mock Intelligence Provider]
        SCOPE[Scoped Fixture Reader]
        REVIEWER[Reviewer]

        COS --> RESEARCHER
        RESEARCHER --> HARNESS
        HARNESS --> MOCK
        HARNESS --> SCOPE
        RESEARCHER --> REVIEWER
    end

    SUP --> COS
    REVIEWER --> GATE
    GATE --> ARTIFACT[Structured Artifact]
    ARTIFACT --> DB[(SQLite)]
    DTK <--> DB
    DB --> PRESENCE
```

The transcript client was tested against this integrated runtime. The existing desktop client retains a compatible IPC interface but was not independently retested against R024.

---

## 04. Integrated Subsystem Registry

| Subsystem | Identifier | R024 status |
|---|---|---|
| Ambient Presence Architecture | APA | Partial |
| Voice Interaction Gateway | AVG | Transcript integration |
| Durable Task Kernel | DTK | Integrated |
| Intelligence Gateway | AIG | Mock provider integrated |
| Agent Governance Kernel | AGK | Separate prototype |
| Native Agent Harness | NAH | Integrated |
| Workforce Orchestrator | WO | Integrated |
| Execution Supervisor | ES | Integrated |
| Verification Engine | VE | Deterministic fixture validation |
| Personal Intelligence Engine | PIE | Pending |
| Attention Manager | AM | Pending |
| Ambient Device Gateway | ADG | Deferred |

The general Governance Kernel remains separate. The integrated workforce currently relies on fixed synthetic resources and the existing harness's application-level scope restrictions.

---

## 05. Runtime Execution Lifecycle

```mermaid
sequenceDiagram
    participant H as Human
    participant V as Voice Gateway
    participant D as AMBIOS Daemon
    participant K as Task Kernel
    participant S as Supervisor
    participant C as Chief of Staff
    participant R as Researcher
    participant Q as Reviewer

    H->>V: Delegate assignment transcript
    V->>D: Submit objective
    D->>K: Persist assignment
    K-->>V: Assignment identifier

    Note over H,V: Human can leave the interface

    D->>S: Schedule assignment
    S->>K: Claim execution attempt
    S->>C: Launch workforce subprocess
    C->>R: Delegate scoped fixture investigation
    R->>R: Execute mock intelligence loop
    R->>Q: Submit structured findings
    Q-->>C: Acceptance result
    C-->>S: Workforce artifact
    S->>S: Validate session and expected result
    S->>K: Persist artifact and completion

    H->>D: Inspect completed assignment
    D-->>H: Structured workforce result
```

Unlike R019, the managed subprocess now executes the R021 workforce rather than simply returning a fixed simulation message.

However, the underlying intelligence remains predetermined.

---

## 06. Implementation Progress

| Capability | R023 | R024 |
|---|---|---|
| Durable assignment acceptance | Implemented | Retained |
| Background scheduling | Implemented | Retained |
| Managed subprocess | Fixed worker | Workforce worker |
| Native agent harness | Separate | Integrated |
| Chief of Staff | Separate | Integrated |
| Researcher | Separate | Integrated |
| Reviewer | Separate | Integrated |
| Structured workforce findings | In memory | Persisted |
| Role execution trace | In memory | Persisted |
| Attempt-bound acceptance | Partial | Implemented |
| Voice-originated delegation | Simulation | Workforce fixture |
| Cancellation fencing | Implemented | Retested |
| Persistent emergency stop | Implemented | Retested |
| Real repository investigation | Pending | Pending |
| Real LLM inference | Pending | Pending |
| Independent OS isolation | Pending | Pending |
| Live specialist progress | Pending | Pending |

---

## 07. Managed Workforce Execution

The new `WorkforceSupervisor` extends the existing execution supervisor.

Its responsibilities include claiming an assignment, recording preparation, launching the trusted workforce subprocess, correlating its response with the current execution attempt and accepting the resulting artifact.

### Experimental execution configuration

| Parameter | Setting |
|---|---:|
| Concurrent workforce processes | 1 |
| Worker execution deadline | 3 seconds |
| Attempt lease | 60 seconds |
| Worker CPU time limit | 2 seconds |
| Worker address-space limit | 128 MiB |
| Maximum result size | 4,096 bytes |
| Workforce roles | 3 |
| Default revision allowance | 1 |
| Real model calls | 0 |
| Arbitrary commands | Disabled |
| External execution providers | Disabled |

These are experimental configuration values, not measured production resource requirements.

The fixed three-second worker deadline is substantially shorter than the lease duration. Heartbeat renewal was therefore omitted from this narrow integration; daemon stalls and lease-expiration behavior still require qualification.

---

## 08. Workforce Execution Contract

The current execution scope is deliberately restricted.

```python
SCOPE = frozenset({
    "repository.source"
})
```

The workforce executes the existing deterministic assignment:

```python
Workforce().execute(
    Assignment(
        task,
        "Inspect synthetic fixture",
        SCOPE,
        SCOPE
    ),
    SCOPE
)
```

### Effective authority

| Resource | Access |
|---|---|
| Synthetic repository source | Allowed |
| Synthetic repository metadata | Not granted |
| Personal files | Not exposed |
| Host credentials | Not exposed |
| Browser sessions | Not exposed |
| Terminal commands | Not exposed |
| External APIs | Not exposed |
| Physical desktop | Not exposed |

These are restrictions of the exposed application interface. They do not constitute independently enforced filesystem or network isolation.

The human's objective is persisted, but it does not dynamically determine the workforce's actions yet.

---

## 09. Durable Workforce Artifacts

The runtime now persists the structured output produced by the workforce.

### Artifact structure

```json
{
  "task": "<assignment-id>",
  "kind": "verified-synthetic-fixture",
  "findings": [
    {
      "resource": "repository.source",
      "quote": "fixture uses SQLite"
    }
  ],
  "calls": 2,
  "trace": [
    {
      "role": "chief-of-staff",
      "event": "delegate",
      "revision": 0
    },
    {
      "role": "researcher",
      "event": "findings",
      "revision": 0
    },
    {
      "role": "reviewer",
      "event": "accepted",
      "revision": 0
    }
  ]
}
```

This is the deterministic artifact structure exercised by the integration tests.

| Artifact property | Responsibility |
|---|---|
| Task identifier | Associates output with canonical assignment |
| Artifact kind | Explicitly identifies synthetic verification |
| Findings | Structured fixture evidence |
| Calls | Mock provider invocation count |
| Trace | Recorded specialist activity |
| Revision | Workforce review iteration |

The artifact no longer consists solely of a generic simulation-completion message.

---

## 10. Deterministic Completion Gate

The worker cannot declare its assignment complete merely by returning a successful exit code.

```mermaid
flowchart TD
    RESULT[Worker Result]
    SIZE{Within Result Limit?}
    SESSION{Matching Session?}
    EXPECTED{Expected Fixture Result?}
    ATTEMPT{Active Execution Attempt?}
    STOP{Emergency Stop Active?}
    COMMIT[Atomic Completion Transaction]
    REJECT[Reject Result]

    RESULT --> SIZE
    SIZE -->|Yes| SESSION
    SESSION -->|Yes| EXPECTED
    EXPECTED -->|Yes| ATTEMPT
    ATTEMPT -->|Yes| STOP
    STOP -->|No| COMMIT

    SIZE -->|No| REJECT
    SESSION -->|No| REJECT
    EXPECTED -->|No| REJECT
    ATTEMPT -->|No| REJECT
    STOP -->|Yes| REJECT
```

The trusted controller independently recomputes the expected deterministic fixture result and compares it with the subprocess response.

### Acceptance requirements

| Requirement | Status |
|---|---|
| Successful worker exit | Enforced |
| Bounded result size | Enforced |
| Session correlation | Enforced |
| Exact expected fixture result | Enforced |
| Active execution attempt | Enforced |
| Correct task association | Enforced |
| Emergency authorization check | Enforced |
| Atomic artifact persistence | Implemented |
| Atomic completion event | Implemented |
| Semantic correctness | Pending |
| Real-world evidence verification | Pending |

Recomputing the expected fixture is appropriate for this deterministic experiment. Real intelligence will require objective-specific acceptance contracts rather than exact reproduction of model output.

---

## 11. Atomic Artifact and Completion Persistence

The runtime persists successful workforce results inside one SQLite transaction.

```mermaid
flowchart LR
    BEGIN[Begin Transaction]
    FENCE[Validate Attempt]
    TRACE[Persist Role Trace]
    ARTIFACT[Persist Artifact]
    VERIFY[Record Verification]
    STATE[Update Task State]
    EVENT[Record Completion]
    COMMIT[Commit]

    BEGIN --> FENCE
    FENCE --> TRACE
    TRACE --> ARTIFACT
    ARTIFACT --> VERIFY
    VERIFY --> STATE
    STATE --> EVENT
    EVENT --> COMMIT
```

This prevents normal transaction failure from leaving a successfully completed assignment without its corresponding artifact.

| Stored entity | Persistence |
|---|---|
| Assignment | Durable |
| Execution attempt | Durable |
| Workforce artifact | Durable |
| Specialist trace | Durable after acceptance |
| Verification event | Durable |
| Completion event | Durable |
| Intermediate agent context | Not durable |
| Live specialist checkpoints | Not implemented |
| Model conversation history | Not durable |

The specialist trace is retrospective. It is persisted when the final artifact is accepted, rather than streamed live during execution.

---

## 12. Cancellation and Stale Result Protection

Cancellation must prevent a late worker response from incorrectly completing an assignment.

```mermaid
sequenceDiagram
    participant H as Human
    participant D as Daemon
    participant K as Task Kernel
    participant W as Worker

    H->>D: Cancel assignment
    D->>K: Mark task and attempt cancelled
    D->>W: Terminate managed process

    Note over W: Hypothetical late result

    W-->>D: Completion result
    D->>K: Validate execution attempt
    K-->>D: Attempt no longer active
    D->>D: Reject completion
```

The integration test explicitly attempted to submit a previously valid fixture result after cancellation.

| Verification | Result |
|---|---|
| Assignment cancellation | PASS |
| Execution attempt invalidation | PASS |
| Late result rejection | PASS |
| No artifact accepted after cancellation | PASS |

This establishes application-level completion fencing for the trusted workforce experiment.

---

## 13. Emergency Control

R024 retains the persistent emergency latch and managed-process termination behavior.

| Emergency behavior | Status |
|---|---|
| Persist stopped state | Implemented |
| Reject subsequent assignments | Tested |
| Block workforce scheduling | Implemented |
| Terminate managed worker | Inherited |
| Preserve stop after restart | Tested |
| Cancel outstanding assignments on stopped startup | Implemented |
| Revoke external credentials | Pending |
| Confirm arbitrary descendant termination | Pending |
| Independently block network access | Pending |
| Crash-atomic stop and process termination | Pending |

Emergency stop remains a permanent latch for the selected experimental database. No reset operation is exposed.

---

## 14. VS-001 — First Integrated Vertical Slice

The flagship AMBIOS scenario remains:

> “Ambios, investigate this repository, identify its architecture and major security concerns, assign a reviewer, and prepare a report. Let me know when it is finished.”

The current implementation demonstrates a restricted synthetic version of this workflow.

| Acceptance ID | Requirement | R024 evidence |
|---|---|---|
| VS-A001 | Persist before acknowledgement | Demonstrated |
| VS-A002 | Human continues unrelated work | Partial lifecycle evidence |
| VS-A003 | Interface closes without cancelling work | Demonstrated previously |
| VS-A004 | Scoped repository access | Synthetic resources only |
| VS-A005 | Host files independently inaccessible | Pending |
| VS-A006 | Traceable source evidence | Synthetic evidence |
| VS-A007 | Bounded reviewer workflow | Integrated |
| VS-A008 | No delegation authority expansion | Application-level |
| VS-A009 | Reject incomplete deliverables | Deterministic fixture |
| VS-A010 | Canonical execution progress | Partial |
| VS-A011 | Cancellation blocks subsequent completion | Tested |
| VS-A012 | Worker failure recovery | Partial historical evidence |
| VS-A013 | Restart reconciliation | Partial |
| VS-A014 | Emergency revocation | Trusted-worker baseline |
| VS-A015 | Local artifact persistence | Tested |
| VS-A016 | Completion notification | Pending |
| VS-A017 | Speech interruption independent of task | Logical baseline |
| VS-A018 | Explicit cloud transfer authorization | Pending |
| VS-A019 | Resource observability | Pending |
| VS-A020 | Zero unauthorized operations | Not fully qualified |

**VS-001 is partially demonstrated, not fully passed.**

The runtime proves that several previously separate architectural components can operate together, but it does not yet perform the actual repository investigation requested in the flagship scenario.

---

## 15. Actual Automated Test Results

All four new integration tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_cancel_fence` | Reject workforce completion after cancellation | PASS |
| `test_invalid_result` | Reject incorrect session-correlated result | PASS |
| `test_ipc_voice` | Transcript submission through real daemon to persisted workforce artifact | PASS |
| `test_restart_stop` | Preserve emergency latch across restart | PASS |

Actual execution output:

```text
test_cancel_fence ... ok
test_invalid_result ... ok
test_ipc_voice ... ok
test_restart_stop ... ok

----------------------------------------------------------------------
Ran 4 tests in 3.179s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 4 |
| Tests passed | 4 |
| Tests failed | 0 |
| Execution duration | 3.179 seconds |
| Actual daemon subprocess | Yes |
| Actual workforce subprocess | Yes |
| Actual SQLite persistence | Yes |
| Real intelligence inference | No |
| API expenditure | $0 |

:chatgpt-content-reference{index="7"}

---

## 16. Running the Integrated AMBIOS Runtime

Extract the R024 package on Ubuntu.

### Terminal 1 — Start AMBIOS

```bash
cd ambios-r024

python3 experiments/FE-017/runtime.py \
  serve /tmp/ambios-r024-private
```

Use a fresh private runtime directory. Do not reuse databases from previous experiments.

### Terminal 2 — Delegate through the voice transcript interface

```bash
python3 experiments/FE-006/voice.py \
  /tmp/ambios-r024-private \
  'delegate: investigate repository architecture'
```

The command injects a transcript rather than activating a microphone.

### Inspect assignments

```bash
python3 experiments/FE-017/runtime.py \
  request /tmp/ambios-r024-private \
  '{"op":"tasks"}'
```

### Retrieve workforce artifacts

Replace `TASK_ID` with the returned assignment identifier.

```bash
python3 experiments/FE-017/runtime.py \
  request /tmp/ambios-r024-private \
  '{"op":"artifacts","task":"TASK_ID"}'
```

### Inspect specialist execution events

```bash
python3 experiments/FE-017/runtime.py \
  request /tmp/ambios-r024-private \
  '{"op":"events","task":"TASK_ID"}'
```

### Launch the existing desktop interface

```bash
python3 experiments/FE-002/desktop.py \
  /tmp/ambios-r024-private
```

The desktop client retains its simulation-mode labels. Its compatibility with R024 is based on the retained IPC contract, not a fresh GUI integration test.

### Run integration tests

```bash
python3 -m unittest discover \
  -s experiments/FE-017 -v
```

### Emergency stop

```bash
python3 experiments/FE-017/runtime.py \
  request /tmp/ambios-r024-private \
  '{"op":"stop"}'
```

No API keys or model downloads are required for the integrated synthetic runtime.

---

## 17. Updated Repository Structure

```text
ambios-r024/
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
    ├── FE-001/
    │   └── Hardware diagnostics
    ├── FE-002/
    │   └── Desktop interaction
    ├── FE-003/
    │   └── Native intelligence
    ├── FE-004/
    │   └── Durable Task Kernel
    ├── FE-005/
    │   └── Governance and execution
    ├── FE-006/
    │   └── Voice interaction
    ├── FE-008/
    │   └── Workforce coordination
    └── FE-017/
        ├── README.md
        ├── runtime.py
        ├── test_runtime.py
        └── results.txt
```

---

## 18. Cumulative Experimental Evidence

| Release | Experiment | Historical passing tests |
|---|---|---:|
| R014 | Initial Durable Kernel | 5 |
| R015 | Durable Kernel v2 | 1
