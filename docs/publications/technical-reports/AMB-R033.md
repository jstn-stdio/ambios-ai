---
source_id: "AMB-R033"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-041-bbb21e2c-107c-4fb8-af35-76a9a6f36066.md"
release_id: "R033"
---

# AMBIOS AI — AMB-R033
## Conversational Intelligence, Chief of Staff & Governed Delegation

| Metadata | Status |
|---|---|
| Research ID | `AMB-R033` |
| Project version | Foundation v0.20 |
| Previous phase | Intelligence Activation |
| Current phase | Conversational Intelligence |
| Primary experiments | FE-003 / FE-007 / FE-008 / FE-017 |
| New automated tests | **7/7 passed** |
| Conversational interface | Implemented prototype |
| Structured intent routing | Implemented |
| Governed delegation | Implemented |
| Completion notifications | Session-level implementation |
| Actual language model inference | Pending |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release establishes the conversational boundary through which the human can communicate with AMBIOS, propose assignments, inspect operational status and authorize delegation.

| Deliverable | File |
|---|---|
| Conversational Intelligence Gateway | :chatgpt-content-reference{index="1"} |
| Conversation and delegation tests | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Implementation documentation | :chatgpt-content-reference{index="4"} |
| Project README | :chatgpt-content-reference{index="5"} |
| Updated roadmap | :chatgpt-content-reference{index="6"} |
| Security boundaries | :chatgpt-content-reference{index="7"} |

The ZIP archive passed its integrity check. All previous experimental implementations remain preserved.

---

## 02. Architectural Significance

AMBIOS is not intended to be another chatbot that happens to have access to tools.

The original vision is a personal AI workforce that you can communicate with while continuing your own activities.

Achieving this requires separating communication from operational execution.

| Conversational lifecycle | Operational lifecycle |
|---|---|
| Understand human instructions | Execute durable assignments |
| Answer ordinary questions | Coordinate specialists |
| Interpret objectives | Acquire authorized evidence |
| Propose assignments | Perform investigations |
| Communicate progress | Verify deliverables |
| Request authorization | Enforce granted permissions |
| Notify the human | Persist completed work |
| End when conversation closes | Continue independently of conversation |

**Closing a conversation should not terminate the workforce. Interrupting speech should not cancel an assignment. A model-generated instruction should not automatically grant operational authority.**

R033 introduces the client-side foundation for this separation.

---

## 03. Updated Cognitive Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph PRESENCE[Ambient Presence]
        TEXT[Text]
        VOICE[Future Voice Gateway]
        PHONE[Future Mobile Companion]
    end

    HUMAN --> PRESENCE
    PRESENCE --> CIG

    subgraph COGNITION[Cognitive Layer]
        CIG[Conversational Intelligence Gateway]
        INTENT[Structured Intent Router]
        COS[Chief of Staff - Target]
        PROPOSAL[Assignment Proposal]
    end

    CIG --> INTENT
    INTENT --> CHAT[Conversational Response]
    INTENT --> STATUS[Canonical Status]
    INTENT --> PROPOSAL
    INTENT --> CANCEL[Cancellation Proposal]

    PROPOSAL --> CONFIRM[Explicit Human Confirmation]
    CANCEL --> CONFIRM

    CONFIRM --> CORE

    subgraph OPERATION[Operational Layer]
        CORE[Canonical AMBIOS Daemon]
        GOV[Capability Gateway]
        DTK[Durable Task Kernel]
        SUP[Execution Supervisor]
    end

    CORE --> GOV
    CORE --> DTK
    GOV --> SUP

    SUP --> WORKFORCE[Background Workforce]
    WORKFORCE --> VERIFY[Acceptance Engine]
    VERIFY --> DTK

    DTK --> NOTIFY[Completion Notifications]
    NOTIFY --> HUMAN
    CHAT --> HUMAN
    STATUS --> HUMAN
```

The conversational adapter, intent router, proposal mechanism and notification polling are implemented.

The complete Chief of Staff orchestration system and physical voice interface remain future integrations.

---

## 04. Implementation Progress

| Capability | R032 | R033 |
|---|---|---|
| Canonical operational runtime | Implemented | Retained |
| Intelligence transport | Integrated | Retained |
| Conversational model adapter | Pending | Implemented |
| Structured intent routing | Pending | Implemented |
| Assignment proposal generation | Pending | Implemented |
| Explicit delegation confirmation | Pending | Implemented |
| Model-generated permission rejection | Pending | Tested |
| Canonical status retrieval | IPC only | Conversational adapter |
| Cancellation confirmation | IPC only | Conversational adapter |
| Completion notification polling | Pending | Implemented |
| Duplicate notification suppression | Pending | Tested |
| Persistent conversation memory | Pending | Pending |
| Semantic reviewer | Pending | Pending |
| Dynamic specialist delegation | Pending | Pending |
| Actual voice interaction | Pending | Pending |

---

# 05. Conversational Intelligence Gateway — CIG

The Conversational Intelligence Gateway is distinct from the operational Intelligence Gateway.

| Gateway | Responsibility |
|---|---|
| CIG — Conversational Intelligence Gateway | Understand and communicate with the human |
| AIG — AMBIOS Intelligence Gateway | Provide reasoning capabilities to specialists |
| CG — Capability Gateway | Determine whether operations are authorized |
| DTK — Durable Task Kernel | Own canonical assignment state |

These responsibilities should remain logically separate even when they share the same underlying language model.

```mermaid
flowchart LR
    HUMAN[Human Director]
    CIG[Conversational Gateway]
    AIG[Intelligence Gateway]
    MODEL[Shared Local Model]
    WORKFORCE[Specialists]

    HUMAN --> CIG
    CIG --> MODEL
    WORKFORCE --> AIG
    AIG --> MODEL

    CIG --> PROPOSAL[Operational Proposal]
    PROPOSAL --> GOV[Capability Gateway]
    GOV --> WORKFORCE
```

This architecture avoids requiring separate resident models for conversation, coordination, research and review.

A shared inference scheduler will eventually coordinate these workloads.

---

## 06. Structured Intent Routing

The implemented router recognizes four model-proposed intent categories.

| Intent | Responsibility | Automatic operational execution |
|---|---|---|
| `chat` | Ordinary conversational response | No |
| `status` | Retrieve canonical assignment state | Read-only |
| `delegate` | Prepare assignment proposal | No |
| `cancel` | Prepare cancellation request | No |

### Example model response

```json
{
  "intent": "delegate",
  "text": "Investigate the repository architecture and identify potential security concerns."
}
```

The model may suggest an objective, but it cannot include its own capability contract.

The following response is rejected:

```json
{
  "intent": "delegate",
  "text": "Investigate the repository.",
  "contract": {
    "authorize_read": true,
    "root": "/home/user"
  }
}
```

Unexpected fields are not accepted.

This prevents the conversational model from granting itself permissions through the structured intent interface.

---

## 07. Human Interaction Scenarios

| Human instruction | Proposed intent | AMBIOS behavior |
|---|---|---|
| "What is SQLite?" | `chat` | Return conversational explanation |
| "What are you working on?" | `status` | Retrieve actual assignment states |
| "Investigate my repository." | `delegate` | Prepare assignment proposal |
| "Stop that investigation." | `cancel` | Request explicit cancellation confirmation |
| "Check whether my assignment finished." | `status` | Retrieve canonical state |
| "Investigate this without sending files outside my computer." | `delegate` | Propose objective; require explicit transfer policy |
| "Tell me when it finishes." | Notification subscription | Poll watched assignment state |

These illustrate the intended interaction. Natural-language interpretation has not yet been evaluated against an actual model.

The explicit `status` command bypasses model inference and directly requests canonical task information.

---

# 08. Chief of Staff — Initial Operational Boundary

The Chief of Staff should eventually function as the primary coordination layer between the human and the specialist workforce.

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]

    HUMAN --> COS

    COS --> RESEARCH[Researcher]
    COS --> ENGINEER[Engineer]
    COS --> REVIEWER[Reviewer]
    COS --> PLANNER[Planner]

    RESEARCH --> DELIVERABLE[Candidate Deliverables]
    ENGINEER --> DELIVERABLE
    REVIEWER --> DELIVERABLE
    PLANNER --> DELIVERABLE

    DELIVERABLE --> ACCEPT[Acceptance Engine]
    ACCEPT --> HUMAN

    GOV[Governance Kernel] -.-> COS
    GOV -.-> RESEARCH
    GOV -.-> ENGINEER
    GOV -.-> REVIEWER
    GOV -.-> PLANNER
```

### Chief of Staff responsibility matrix

| Responsibility | R033 status |
|---|---|
| Interpret human objectives | Provider interface available |
| Distinguish conversation from delegation | Implemented |
| Prepare assignment proposals | Implemented |
| Request explicit authority | Client confirmation boundary |
| Select specialist profiles | Pending |
| Decompose complex assignments | Pending |
| Coordinate parallel specialists | Pending |
| Allocate inference budgets | Pending |
| Resolve conflicting findings | Pending |
| Coordinate revisions | Pending |
| Communicate canonical progress | Basic status available |

R033 establishes the delegation boundary, not a complete autonomous Chief of Staff.

---

## 09. Governed Assignment Proposal Lifecycle

An operational assignment should not begin simply because a model generated a delegation instruction.

```mermaid
stateDiagram-v2
    [*] --> HumanInstruction
    HumanInstruction --> IntentProposal

    IntentProposal --> Conversation
    IntentProposal --> StatusQuery
    IntentProposal --> AssignmentProposal
    IntentProposal --> CancellationProposal

    AssignmentProposal --> AwaitingConfirmation
    AwaitingConfirmation --> Authorized
    AwaitingConfirmation --> Rejected

    Authorized --> DurableSubmission
    DurableSubmission --> Queued
    Queued --> Running
    Running --> Completed
    Running --> Failed
    Running --> Cancelled

    Conversation --> [*]
    StatusQuery --> [*]
    Rejected --> [*]
```

### Implemented proposal behavior

| Property | Implementation |
|---|---|
| Proposal identifier | UUID |
| Proposed objective | Model-generated bounded text |
| Maximum pending proposals | 16 |
| Automatically granted permissions | None |
| Explicit contract required | Yes |
| Durable submission | Existing daemon interface |
| Retry identifier | Stable proposal UUID |
| Retry contract modification | Rejected |
| Proposal persistence | In-memory only |

The existing daemon remains responsible for validating the supplied contract.

---

## 10. Explicit Human Authorization

The conversational interface separates the proposed objective from the authority required to execute it.

### Step 1 — Human instruction

```text
Investigate the architecture of my project.
```

### Step 2 — Assignment proposal

```json
{
  "kind": "proposal",
  "key": "<proposal-id>",
  "objective": "Investigate the architecture of my project."
}
```

At this point, no repository operation has been dispatched.

### Step 3 — Explicitly supplied contract

```json
{
  "version": 1,
  "capability": "repository.inspect",
  "root": "/home/user/projects/example",
  "files": [
    "README.md",
    "src/main.py"
  ],
  "authorize_read": true,
  "transfer": "none"
}
```

### Step 4 — Durable submission

```mermaid
sequenceDiagram
    participant H as Human Director
    participant C as Conversation Gateway
    participant M as Model
    participant G as Governance
    participant D as Durable Kernel

    H->>C: Investigate my project
    C->>M: Interpret instruction
    M-->>C: Delegation proposal
    C-->>H: Proposed objective

    H->>C: Confirm explicit contract
    C->>G: Submit objective and contract
    G->>G: Validate authority
    G->>D: Persist assignment
    D-->>C: Assignment identifier
    C-->>H: Assignment accepted
```

The confirmation interface currently trusts its caller. It does not yet authenticate physical human presence or require a hardware passkey.

---

## 11. Idempotent Delegation

Communication failures must not automatically produce duplicate assignments.

For example, a submission might reach the daemon successfully while the conversational client fails to receive its response.

The R033 proposal identifier is reused as the durable submission key.

```mermaid
sequenceDiagram
    participant C as Conversation Client
    participant D as AMBIOS Daemon

    C->>D: Submit assignment with key A
    D->>D: Persist assignment
    D--xC: Response lost

    C->>D: Retry using key A
    D->>D: Find existing assignment
    D-->>C: Return existing assignment ID
```

| Retry condition | Intended behavior |
|---|---|
| Same proposal and same contract | Reuse submission key |
| Same proposal and changed contract | Reject retry |
| Successful submission | Remove pending proposal |
| Submission exception | Retain pending proposal |
| Client process crashes | Pending proposal lost |

The stable-key mechanism is implemented, but the new retry behavior has not been tested against an actual daemon or simulated lost IPC response.

---

# 12. Independent Conversation and Operational Lifecycles

This separation is essential to the original AMBIOS experience.

```mermaid
flowchart LR
    subgraph HUMAN[Human Activity]
        WORK[Working on another project]
        CHAT[Talking to AMBIOS]
        GAME[Using other applications]
    end

    subgraph CONVERSATION[Conversational Lifecycle]
        LISTEN[Receive Instruction]
        RESPOND[Respond]
        PROPOSE[Propose Assignment]
    end

    subgraph OPERATION[Operational Lifecycle]
        QUEUE[Durable Queue]
        EXECUTE[Background Execution]
        VERIFY[Verification]
        COMPLETE[Completion]
    end

    CHAT --> LISTEN
    LISTEN --> RESPOND
    LISTEN --> PROPOSE
    PROPOSE --> QUEUE

    QUEUE --> EXECUTE
    EXECUTE --> VERIFY
    VERIFY --> COMPLETE

    COMPLETE --> NOTIFY[Notify Human]
    NOTIFY --> HUMAN
```

The new conversational component resides on the client side. It does not own the daemon's worker processes or durable assignment database.

Consequently, its architectural lifecycle is independent of the operational runtime.

However, closing the new conversation client during actual repository execution has not yet been tested end to end.

---

## 13. Canonical Status Communication

AMBIOS should not ask a language model to invent progress information.

### Authoritative information sources

| Information | Source |
|---|---|
| Assignment identifier | Durable Task Kernel |
| Assignment objective | Durable Task Kernel |
| Assignment state | Durable Task Kernel |
| Current execution stage | Execution Supervisor |
| Permission status | Capability Gateway |
| Accepted artifact | Durable Artifact Store |
| Emergency state | Persistent control latch |

### Implemented status path

```mermaid
flowchart LR
    HUMAN[Status Request]
    ROUTER[Intent Router]
    IPC[Canonical IPC]
    DB[(Durable State)]
    RESPONSE[Actual Task Status]

    HUMAN --> ROUTER
    ROUTER --> IPC
    IPC --> DB
    DB --> RESPONSE
    RESPONSE --> HUMAN
```

The status operation returns the task records supplied by the underlying runtime interface.

Model-generated progress percentages are not used.

---

## 14. Cancellation Governance

Conversational cancellation introduces a potential ambiguity.

For example:

> "Stop that."

This might refer to speech playback, a particular assignment or the entire workforce.

AMBIOS should not automatically interpret ambiguous language as authorization to terminate arbitrary work.

| Cancellation scope | Current status |
|---|---|
| Stop current speech | Future voice integration |
| Cancel identified assignment | Explicit confirmation implemented |
| Cancel ambiguous assignment | No automatic resolution |
| Stop specialist runtime | Future integration |
| Revoke individual capability | Future conversational integration |
| Emergency stop | Existing daemon operation |

The implemented cancellation method requires both an explicit task identifier and a confirmation value.

```python
conversation.cancel(
    task_id,
    confirmed=True
)
```

A model-generated `cancel` intent alone does not invoke the cancellation operation.

---

# 15. Attention and Notification Gateway

A personal workforce should communicate important events without forcing the human to continuously monitor its interface.

R033 introduces a basic session-level completion notification mechanism.

```mermaid
flowchart TD
    TASK[Watched Assignment]
    POLL[Poll Canonical State]
    STATE{Terminal State?}
    SEEN{Already Notified?}
    EMIT[Emit Notification]
    WAIT[Continue Watching]

    TASK --> POLL
    POLL --> STATE
    STATE -->|No| WAIT
    WAIT --> POLL
    STATE -->|Yes| SEEN
    SEEN -->|No| EMIT
    SEEN -->|Yes| WAIT
```

### Implemented notification events

| Assignment state | Notification |
|---|---|
| `completed` | Completion event |
| `failed` | Failure event |
| `cancelled` | Cancellation event |
| `queued` | No terminal notification |
| `running` | No terminal notification |

Duplicate terminal notifications are suppressed within the same conversation session.

### Target attention model

| Priority | Event | Intended presentation |
|---|---|---|
| P0 | Security or emergency incident | Immediate interruption |
| P1 | Human authorization required | Actionable popup |
| P2 | Assignment completed or failed | Notification |
| P3 | Routine progress | Passive HUD update |
| P4 | Diagnostic information | Activity history |

Only terminal-state polling is implemented in R033. Priority scheduling, persistent notification delivery, desktop popups and spoken notifications remain pending.

---

# 16. Conversational Model Transport

The new `LoopbackConversation` adapter supports an OpenAI-compatible local HTTP endpoint.

| Parameter | Configuration |
|---|---|
| Host | `127.0.0.1` |
| Port | Explicitly configured |
| Endpoint | `/v1/chat/completions` |
| Model identifier | Explicitly configured |
| Requested output tokens | 512 |
| Response limit | 64 KiB |
| Socket inactivity timeout | 5 seconds |
| Streaming | Disabled |
| Tool execution | Disabled |
| Automatic cloud fallback | Disabled |
| Conversation history transfer | Not implemented |
| Repository evidence transfer | Not performed by this adapter |

### Explicit text transfer authorization

```python
provider = LoopbackConversation(
    port=8080,
    model="YOUR_MODEL_ID",
    authorized=True
)
```

Without explicit authorization, the provider constructor rejects initialization.

The conversational provider transmits the supplied text to the configured endpoint. A loopback endpoint could still forward that text elsewhere; AMBIOS does not yet independently enforce its network behavior.

---

## 17. Context Separation Strategy

Conversation and specialist execution should not automatically share all available information.

```mermaid
flowchart TB
    MEMORY[Future Governed Memory]
    BROKER[Context Broker]

    MEMORY --> BROKER

    BROKER --> CHAT[Conversation Context]
    BROKER --> COS[Coordination Context]
    BROKER --> RESEARCH[Research Context]
    BROKER --> REVIEW[Review Context]

    CHAT --> CIG[Conversational Gateway]
    COS --> ORCH[Chief of Staff]
    RESEARCH --> R[Researcher]
    REVIEW --> V[Reviewer]
```

| Context category | Conversation | Researcher | Reviewer |
|---|---:|---:|---:|
| Current human instruction | Yes | Assigned objective | Assigned objective |
| General conversation history | Conditional | No by default | No by default |
| Authorized source evidence | No by defau
