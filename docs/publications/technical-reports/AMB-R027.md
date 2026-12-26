---
source_id: "AMB-R027"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-047-bbb217d8-755a-47e3-928d-6ccaa5b636da.md"
release_id: "R027"
---

# AMBIOS AI — AMB-R027
## Unified Capability Governance & Durable Repository Intelligence

| Metadata | Status |
|---|---|
| Research ID | `AMB-R027` |
| Previous phase | Controlled Repository Intelligence |
| Current phase | Unified Capability Governance |
| Project version | Foundation v0.14 |
| Primary experiments | FE-005 / FE-017 |
| New automated tests | **8/8 passed** |
| Regression tests | **21/22 passed** |
| Task-bound capability contracts | Implemented |
| Durable repository inspection | Implemented |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="0"}**

This release reconnects the expanded AMBIOS workforce architecture with its original concept: a permission-controlled capability switchboard and circuit breaker.

| Deliverable | File |
|---|---|
| Capability gateway | :chatgpt-content-reference{index="1"} |
| Governance tests | :chatgpt-content-reference{index="2"} |
| Actual test results | :chatgpt-content-reference{index="3"} |
| Regression results | :chatgpt-content-reference{index="4"} |
| Experiment documentation | :chatgpt-content-reference{index="5"} |
| Updated roadmap | :chatgpt-content-reference{index="6"} |
| Security boundaries | :chatgpt-content-reference{index="7"} |

The ZIP archive passed its integrity check. Previous experiments remain preserved.

---

## 02. Architectural Significance

The original AMBIOS concept revolved around three architectural elements:

- **The contract:** Defines what an agent is permitted to access.
- **The switchboard:** Connects authorized agents to available capabilities.
- **The circuit breaker:** Revokes authority and stops governed operations.

These concepts remain relevant even as AMBIOS evolves beyond WebMCP into an ambient personal AI workforce.

The major difference is that WebMCP becomes one capability provider rather than the entire product.

| Original AMBIOS | Expanded AMBIOS |
|---|---|
| WebMCP permission switchboard | Universal capability gateway |
| Browser-based runtime | Multiple execution providers |
| Browser-origin permissions | Task-bound resource contracts |
| Floating approval popup | Ambient human control interface |
| WebMCP session termination | Capability revocation and execution control |
| Individual agent access | Governed specialist workforce |
| Temporary execution sessions | Durable background assignments |

**The original architecture is being generalized rather than discarded.**

---

## 03. Universal Capability Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    CONTRACT[Capability Contract]
    GATEWAY[Universal Capability Gateway]
    STOP[Emergency Circuit Breaker]

    HUMAN --> CONTRACT
    CONTRACT --> GATEWAY
    HUMAN --> STOP
    STOP --> GATEWAY

    subgraph WORKFORCE[Personal AI Workforce]
        COS[Chief of Staff]
        RESEARCHER[Researcher]
        ENGINEER[Engineer]
        REVIEWER[Reviewer]

        COS --> RESEARCHER
        COS --> ENGINEER
        COS --> REVIEWER
    end

    WORKFORCE --> GATEWAY

    GATEWAY --> REPO[Repository Inspection]
    GATEWAY -.-> MCP[MCP]
    GATEWAY -.-> WEBMCP[WebMCP]
    GATEWAY -.-> MODEL[Intelligence Providers]
    GATEWAY -.-> MEMORY[Persistent Memory]
    GATEWAY -.-> BROWSER[Browser Execution]
    GATEWAY -.-> TERMINAL[Terminal Execution]
    GATEWAY -.-> COMPUTER[Computer Execution]

    REPO --> EVIDENCE[Evidence Verification]
    EVIDENCE --> DTK[Durable Task Kernel]
    DTK --> DB[(SQLite)]
```

Solid capability connections represent the implemented repository path. Dashed connections represent future integrations.

The gateway is not yet universal in implementation. R027 establishes its first real-resource integration.

---

## 04. Implementation Progress

| Capability | R026 | R027 |
|---|---|---|
| Actual repository inspection | Standalone | Governed runtime |
| Explicit file authorization | CLI flag | Task-bound contract |
| Resource manifest | Temporary | Durable |
| Assignment persistence | Separate | Integrated |
| Contract persistence | Pending | Implemented |
| Idempotent submission | Separate | Integrated |
| Resource scope validation | Implemented | Integrated |
| Delegation scope attenuation | Separate | Basic subset validation |
| Data-transfer authorization | Not exposed | Explicitly denied |
| Action journaling | Pending | Implemented |
| Evidence verification | Standalone | Integrated |
| Report persistence | CLI output | Durable artifact |
| Cancellation fencing | Separate | Retested before execution |
| Emergency stop | Separate | Integrated |
| Independent semantic reviewer | Pending | Pending |
| Independent OS isolation | Blocked | Blocked |
| Real model intelligence | Pending | Pending |

---

## 05. AMBIOS Universal Capability Registry

The following registry establishes the intended capability namespace.

| Capability identifier | Responsibility | Status |
|---|---|---|
| `repository.inspect` | Inspect authorized repository files | 🟢 Integrated prototype |
| `repository.read` | Retrieve scoped source evidence | 🟡 Adapter available |
| `repository.write` | Modify authorized source files | 🔴 Disabled |
| `intelligence.generate` | Request model inference | 🟡 Separate adapter |
| `memory.retrieve` | Retrieve authorized memory | ⚪ Pending |
| `memory.store` | Persist authorized memory | ⚪ Pending |
| `mcp.invoke` | Invoke authorized MCP tools | ⚪ Pending |
| `webmcp.invoke` | Invoke browser-origin tools | ⚪ Pending |
| `browser.navigate` | Navigate isolated browser | ⚪ Pending |
| `browser.interact` | Perform browser operations | ⚪ Pending |
| `terminal.execute` | Execute restricted commands | 🔴 Disabled |
| `computer.observe` | Observe authorized desktop | ⚪ Pending |
| `computer.interact` | Interact with desktop | 🔴 Disabled |
| `artifact.persist` | Persist assignment deliverables | 🟡 Internal implementation |
| `notification.emit` | Notify the human | ⚪ Pending |
| `device.communicate` | Communicate with paired devices | ⚪ Deferred |

Only `repository.inspect` is implemented through the new R027 gateway. The remaining identifiers are architectural specifications, not callable capabilities.

---

## 06. Capability Contract v1

The first implemented contract binds a durable assignment to explicitly authorized repository resources.

```json
{
  "version": 1,
  "capability": "repository.inspect",
  "root": "/absolute/path/to/repository",
  "files": [
    "README.md",
    "src/main.py",
    "pyproject.toml"
  ],
  "authorize_read": true,
  "transfer": "none"
}
```

### Contract properties

| Property | Responsibility |
|---|---|
| `version` | Contract representation version |
| `capability` | Exact permitted operation |
| `root` | Authorized repository location |
| `files` | Explicit resource allowlist |
| `authorize_read` | Required read authorization |
| `transfer` | Data-transfer restriction |

### Implemented restrictions

| Restriction | Value |
|---|---|
| Maximum authorized files | 32 |
| Maximum bytes per file | 64 KiB |
| Maximum aggregate source input | 2 MiB |
| Maximum file-path string length | 512 characters |
| Repository root | Absolute path required |
| Cloud transfer | Disabled |
| Local inference transfer | Disabled |
| Repository modification | Disabled |
| Repository execution | Disabled |

The current contract uses strict application-level field validation. A standalone JSON Schema and cryptographically authenticated human authorization are not yet implemented.

---

## 07. Contract-Bound Assignment Submission

Previously, AMBIOS could accept an objective without associating it with real resource permissions.

R027 introduces a dedicated submission operation.

```json
{
  "op": "submit_repository",
  "key": "repository-inventory-001",
  "objective": "Inspect the selected repository source files",
  "contract": {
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
}
```

The objective and its resource contract are persisted together in one database transaction.

```mermaid
sequenceDiagram
    participant H as Human Controller
    participant G as Capability Gateway
    participant K as Durable Task Kernel
    participant DB as SQLite

    H->>G: Submit objective and contract
    G->>G: Validate contract fields
    G->>G: Validate capability and transfer policy
    G->>K: Accept assignment
    K->>DB: Begin transaction
    K->>DB: Persist objective
    K->>DB: Persist contract
    K->>DB: Record queued event
    K->>DB: Commit
    K-->>H: Assignment identifier
```

Ordinary unscoped submission is deliberately rejected by this runtime.

---

## 08. Idempotency and Contract Integrity

An assignment submission may be retried after an uncertain response. Such retries must not silently change the assignment's authority.

| Repeated submission | Result |
|---|---|
| Same key, objective and contract | Return existing assignment |
| Same key, different objective | Reject |
| Same key, different file manifest | Reject |
| Same key, different repository root | Reject |
| Same key, different transfer policy | Reject |
| Missing contract | Reject |

The contract is serialized into a canonical key-sorted JSON representation for comparison.

This prevents an existing request key from being reused to expand the original assignment's resource scope.

It does not protect against a trusted administrator directly modifying the underlying database.

---

## 09. Capability Authorization Pipeline

```mermaid
flowchart TD
    REQUEST[Capability Request]
    STOP{Emergency Stop Active?}
    ATTEMPT{Active Execution Attempt?}
    TASK{Matching Assignment?}
    CAP{Exact Capability Allowed?}
    CONTRACT{Stored Contract Exists?}
    SCOPE{Requested Files Within Scope?}
    EXECUTE[Authorized Repository Inspection]
    DENY[Reject Operation]

    REQUEST --> STOP
    STOP -->|Yes| DENY
    STOP -->|No| ATTEMPT
    ATTEMPT -->|No| DENY
    ATTEMPT -->|Yes| TASK
    TASK -->|No| DENY
    TASK -->|Yes| CAP
    CAP -->|No| DENY
    CAP -->|Yes| CONTRACT
    CONTRACT -->|No| DENY
    CONTRACT -->|Yes| SCOPE
    SCOPE -->|No| DENY
    SCOPE -->|Yes| EXECUTE
```

### Current authorization requirements

| Check | Enforcement |
|---|---|
| Emergency latch | Required |
| Active execution attempt | Required |
| Matching task identifier | Required |
| Expected worker label | Required |
| Exact capability identifier | Required |
| Persisted resource contract | Required |
| Requested resource subset | Required |

The worker label is an application identifier, not an independently authenticated process identity.

---

## 10. Delegation Authority Attenuation

A central principle of AMBIOS is that specialist agents must never acquire more authority than the assignment permits.

The intended authority model is:

```text
Effective Authority =
    System Policy
    ∩ Human Authorization
    ∩ Assignment Contract
    ∩ Parent Delegation
    ∩ Specialist Scope
    ∩ Runtime Restrictions
```

### Example

| Principal | Authorized resources |
|---|---|
| Human Director | A.py, B.py, C.py |
| Chief of Staff | A.py, B.py |
| Researcher | A.py |
| Reviewer | A.py |

The Researcher cannot authorize itself to read `B.py`, `C.py` or unrelated personal files.

R027 implements a basic resource-subset check against the stored assignment contract.

Full hierarchical delegation, expiring specialist leases and parent-child revocation remain pending.

---

## 11. Durable Action Journal

A durable task and a durable action are not the same thing.

An assignment may contain multiple actions, each with its own authorization, execution and outcome.

### Target action lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Denied
    Proposed --> Authorized
    Authorized --> Prepared
    Prepared --> Dispatched
    Dispatched --> Confirmed
    Dispatched --> Failed
    Dispatched --> OutcomeUnknown
    OutcomeUnknown --> Reconciling
    Reconciling --> Confirmed
    Reconciling --> Failed
    Reconciling --> InterventionRequired
```

### R027 implemented action states

| State | Implementation |
|---|---|
| Dispatched | Persisted before repository inspection |
| Confirmed | Persisted with accepted artifact |
| Failed | Persisted when inspection fails |
| Outcome unknown | Inherited startup handling |
| Proposed | Not integrated |
| Authorized | Checked but not separately journaled |
| Prepared | Not separately journaled |
| Reconciling | Pending |

The complete target action lifecycle is not yet implemented.

---

## 12. Durable Repository Execution

The new runtime connects the actual repository adapter to the existing Durable Task Kernel.

```mermaid
flowchart LR
    SUBMIT[Submit Contract]
    QUEUE[Durable Queue]
    CLAIM[Claim Attempt]
    AUTH[Authorize Capability]
    JOURNAL[Persist Action]
    INSPECT[Read Source Files]
    VERIFY[Verify Evidence]
    REPORT[Generate Report]
    COMMIT[Atomic Completion]

    SUBMIT --> QUEUE
    QUEUE --> CLAIM
    CLAIM --> AUTH
    AUTH --> JOURNAL
    JOURNAL --> INSPECT
    INSPECT --> VERIFY
    VERIFY --> REPORT
    REPORT --> COMMIT
```

The current execution path performs real source inspection rather than returning a fixed repository fixture.

However, it performs a predetermined inventory operation. The natural-language objective is stored but does not yet dynamically determine the investigation strategy.

---

## 13. Durable Evidence Artifacts

A completed repository assignment now produces a persistent artifact containing:

| Artifact component | Content |
|---|---|
| Evidence inventory | Authorized file paths |
| Content identity | SHA-256 hashes |
| Source extent | Line counts |
| Review leads | Detected lexical indicators |
| Evidence references | Source file and line |
| Human-readable deliverable | Markdown report |

### Illustrative artifact structure

```json
{
  "evidence": {
    "kind": "deterministic-source-inventory",
    "files": [
      {
        "path": "src/main.py",
        "sha256": "<content-hash>",
        "line_count": 120
      }
    ],
    "findings": [
      {
        "label": "SQLite reference",
        "path": "src/main.py",
        "line": 4,
        "sha256": "<content-hash>"
      }
    ]
  },
  "report": "# Scoped repository inspection..."
}
```

The completion transaction persists the artifact, confirms the action and updates the task and attempt states together.

The generated report remains a deterministic source inventory, not a comprehensive security assessment.

---

## 14. Data-Transfer Governance

Repository access does not imply permission to disclose repository content.

```mermaid
flowchart TD
    RESOURCE[Authorized Repository]
    READ[Read Permission]
    DATA[Source Evidence]
    TRANSFER{Transfer Permission?}

    RESOURCE --> READ
    READ --> DATA
    DATA --> TRANSFER

    TRANSFER -->|None| LOCAL[Local Processing Only]
    TRANSFER -.->|Authorized Local| MODEL[Local Inference]
    TRANSFER -.->|Authorized Cloud| CLOUD[Cloud Inference]
    TRANSFER -->|Unauthorized| DENY[Reject]
```

| Operation | R027 policy |
|---|---|
| Read explicitly listed source files | Allowed |
| Persist deterministic evidence | Allowed |
| Send source to local inference | Denied |
| Send source to cloud inference | Denied |
| Send source to external agent | Not exposed |
| Upload source to external storage | Not exposed |
| Execute repository instructions | Not exposed |

Only `transfer: none` is accepted.

This creates a conservative baseline before introducing real model intelligence into the repository workflow.

---

## 15. Governance and Human Control

The future AMBIOS interface should expose understandable permission requests rather than raw technical contracts.

### Proposed approval interface

| Field | Example |
|---|---|
| Requesting agent | Researcher |
| Assignment | Investigate repository architecture |
| Requested capability | Read source files |
| Resource | Selected project directory |
| Authorized files | 12 |
| Write permission | No |
| Command execution | No |
| External data transfer | No |
| Approval duration | Current assignment |

The human should be able to inspect the requested scope before authorizing it.

This interface is a proposed design. R027 does not yet implement the approval popup or hardware-backed confirmation.

---

## 16. Cancellation and Emergency Stop

| Control | R027 behavior |
|---|---|
| Cancel queued assignment | Prevent inspection |
| Cancel active assignment | Existing task-state control |
| Reject stale execution attempt | Enforced during authorization |
| Emergency stop | Persistent latch |
| Submit after emergency stop | Rejected |
| Schedule after emergency stop | Blocked |
| Interrupt active filesystem read | Not implemented |
| Revoke independent worker process | Not applicable to synchronous inspection |
| Emergency reset | Not exposed |

### Important architectural flaw discovered

The new repository inspection currently executes synchronously inside the trusted controller.

```mermaid
flowchart LR
    IPC[IPC Request]
    CORE[Controller]
    READ[Repository Inspection]
    STOP[Emergency Request]
    WAIT[Wait for Controller]

    IPC --> CORE
    CORE --> READ
    STOP --> WAIT
    WAIT --> CORE
```

While inspection is executing, the controller cannot simultaneously process another IPC request.

Therefore, the emergency stop cannot immediately interrupt an in-progress filesystem operation.

**This is a significant limitation for an ambient agentic system.**

The next implementation must separate capability execution from the control plane.

---

## 17. Actual Automated Test Results

All eight new governance tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_complete` | Inspect actual file and persist verified artifact | PASS |
| `test_idempotency` | Reject changes to existing contract | PASS |
| `test_transfer` | Reject cloud-transfer contract | PASS |
| `test_scope` | Reject resource scope expansion | PASS |
| `test_cancel` | Prevent cancelled assignment from executing | PASS |
| `test_stop` | Reject submission after emergency stop | PASS |
| `test_missing_file` | Fail without accepting artifact | PASS |
| `test_unscoped` | Reject ordinary unscoped submission | PASS |

Actual execution output:

```text
test_cancel ... ok
test_complete ... ok
test_idempotency ... ok
test_missing_file ... ok
test_scope ... ok
test_stop ... ok
test_transfer ... ok
test_unscoped ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.319s

OK
```

:chatgpt-content-reference{index="8"}

---

## 18. Cross-Subsystem Regression Results

Unlike several previous releases, R027 also reran selected historical experiment suites.

| Experiment | Passed | Failed or errored |
|---|---:|---:|
| FE-017 — Repository adapter | 11 | 0 |
| FE-017 — Synthetic integrated runtime | 3 | 1 |
| FE-012 — Intelligence provider | 7 | 0 |
| **Regression total** | **21** | **1** |
| R027 — New governance tests | 8 | 0 |
| **Total executed this phase** | **29** | **1** |

### Regression failure

The existing `test_ipc_voice` test encountered:

```text
FileNotFoundError: [Errno 2] No such file or directory
```

The voice client attempted to connect to a Unix socket that was unavailable.

| Investigation | Status |
|---|---|
| Failure reproduced during regression | Yes |
| Affected component | Voice-to-daemon IPC |
| Immediate symptom | Missing control socket |
| Root cause established | No |
| Corrective implementation | Pending |
| Regression qualification | Not passed |

This could involve daemon startup, readiness synchronization or another initialization failure. The precise cause has not been established.

:chatgpt-content-reference{index="9"}

The failure should b
