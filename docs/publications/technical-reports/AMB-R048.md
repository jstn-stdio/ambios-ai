---
source_id: "AMB-R048"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-025-bbb21487-2968-48ac-a263-95ede5b9abfb.md"
release_id: "R048"
---

# AMBIOS AI — AMB-R048
## Independent Execution Isolation & Runtime Containment

| Metadata | Status |
|---|---|
| Release ID | `AMB-R048` |
| Previous release | R047 |
| Work package | WP-013 |
| Isolation diagnostics | 🟢 Executed |
| Linux namespace availability | 🟢 Basic launch passed |
| Landlock isolation adapter | 🟡 Implemented, unqualified |
| Fail-closed qualification | 🟢 Unit tested |
| Bubblewrap availability | 🔴 Unavailable |
| Independent filesystem isolation | 🔴 Blocked |
| Canonical runtime integration | ⚪ Deferred |
| Fresh automated tests | **6/6 passed** |
| Release archive | ✅ Integrity checked |
| External API expenditure | $0 |

R048 addresses one of the most important architectural requirements of AMBIOS: establishing independently enforced boundaries between autonomous AI workers and the human workstation.

The isolation qualification infrastructure has been implemented. However, the available execution environment does not support the required Landlock system calls, preventing actual filesystem containment qualification.

**This release is an engineering qualification milestone, not a production security milestone.**

---

## 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the complete R047 foundation alongside the new isolation qualification subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| Isolation implementation | :chatgpt-content-reference{index="2"} |
| Automated tests | :chatgpt-content-reference{index="3"} |
| Test execution evidence | :chatgpt-content-reference{index="4"} |
| Environment diagnostics | :chatgpt-content-reference{index="5"} |
| Qualification results | :chatgpt-content-reference{index="6"} |
| Technical documentation | :chatgpt-content-reference{index="7"} |
| Updated roadmap | :chatgpt-content-reference{index="8"} |
| Security boundaries | :chatgpt-content-reference{index="9"} |

---

## 02. The Execution Isolation Mental Model

The original AMBIOS concept was a local workstation switchboard and circuit breaker. That principle becomes even more important now that AMBIOS is evolving into an ambient AI workforce.

Imagine talking to AMBIOS through your microphone while working inside your IDE, playing a game or browsing the internet.

AMBIOS delegates assignments to specialists without requiring those specialists to inherit unrestricted access to your computer.

| Human environment | Agent environment |
|---|---|
| Personal desktop | Restricted execution workspace |
| Personal documents | Explicitly authorized evidence |
| SSH credentials | Denied by default |
| Authenticated browser | Separately authorized session |
| Password manager | Unavailable by default |
| Internet connection | Governed network access |
| GPU and CPU | Managed resource allocation |
| Operating system | Independently enforced boundaries |
| Human identity | Scoped specialist identity |

The architectural objective is **autonomy without unrestricted access**.

---

## 03. Target Execution Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]

    subgraph HOST[Human Workstation]
        IDE[IDE]
        BROWSER[Personal Browser]
        FILES[Personal Files]
        CREDS[Credentials]
        APPS[Other Applications]
    end

    subgraph CONTROL[Trusted AMBIOS Control Plane]
        HUD[Ambient Interface]
        COS[Chief of Staff]
        GOV[Capability Gateway]
        SUP[Execution Supervisor]
        BROKER[Resource Broker]
    end

    subgraph SANDBOX[Target Restricted Environment]
        WORKER[Specialist Worker]
        INPUT[Read-only Evidence]
        OUTPUT[Writable Output]
        NET[Restricted Network]
        LIMIT[Resource Limits]
    end

    HUMAN --> HOST
    HUMAN --> HUD
    HUD --> COS
    COS --> GOV
    GOV --> SUP
    SUP --> WORKER

    BROKER --> INPUT
    INPUT --> WORKER
    WORKER --> OUTPUT
    LIMIT --> WORKER

    WORKER -. Target Denial .-> CREDS
    WORKER -. Target Denial .-> FILES
    WORKER -. Target Denial .-> BROWSER
```

This diagram represents the target architecture. R048 has not yet established every illustrated security boundary.

---

# 04. Execution Assurance Classification

AMBIOS must distinguish between different levels of execution containment rather than treating every managed subprocess as a sandbox.

| Level | Classification | Description | Status |
|---|---|---|---|
| A0 | Unmanaged | External execution without AMBIOS enforcement | Not approved |
| A1 | Cooperative | Worker voluntarily follows restrictions | Historical prototype |
| A2 | Mediated | Application-level authorization and resource mediation | Current baseline |
| A3 | Restricted | Operating-system-enforced resource restrictions | Qualification pending |
| A4 | Independently isolated | Explicitly tested isolation against a defined threat model | Future |

The existing canonical repository runtime remains an **A2 architectural baseline**, not a certified security boundary.

R048 does not promote it to A3 or A4.

### Execution policy

| Assignment type | Intended minimum assurance |
|---|---|
| Deterministic conversation | A1 |
| Trusted repository inventory | A2 |
| Trusted structured analysis | A2 |
| Generated code execution | A3 |
| Third-party agent execution | A3 or stronger |
| Untrusted software execution | A4 candidate |
| Sensitive credential operations | Additional dedicated controls |

These are proposed policy classifications, not currently enforced runtime rules.

---

## 05. Isolation Technology Selection

| Technology | Responsibility | R048 status |
|---|---|---|
| Linux user namespace | Identity separation | Basic launch passed |
| Linux PID namespace | Process separation | Basic launch passed |
| Linux network namespace | Network separation | Basic launch passed |
| Landlock | Filesystem access restrictions | Kernel support unavailable |
| Bubblewrap | Filesystem and namespace sandbox | Executable unavailable |
| Linux resource limits | Process resource constraints | Existing baseline |
| Seccomp | System-call restrictions | Pending |
| cgroups v2 | Resource accounting and limits | Pending |
| Rootless Podman | Alternative container execution | Deferred |
| NVIDIA NOCA / OpenShell | External execution environment | Deferred |
| MicroVM | Stronger isolation boundary | Deferred |

### Why Landlock was selected for this experiment

Landlock provides a Linux kernel mechanism through which a process can restrict its own filesystem access.

Combined with namespaces and resource limits, it offers a candidate lightweight isolation approach without requiring an entire container-management stack.

For the AMBIOS workstation architecture, this is worth qualifying before introducing heavier execution infrastructure.

However, Landlock alone is not a comprehensive sandbox.

---

# 06. Actual Environment Diagnostics

The development environment was inspected before attempting containment qualification.

| Property | Observed result |
|---|---|
| Operating system | Linux |
| Kernel | `6.18.64` |
| Architecture | `x86_64` |
| Execution identity | Root |
| `unshare` executable | Available |
| Bubblewrap executable | Unavailable |
| Landlock ABI query | Failed |
| Combined namespace launch | Exit code `0` |
| Actual filesystem containment | Not established |

### Actual namespace launch

```bash
unshare \
  --user \
  --map-root-user \
  --net \
  --pid \
  --fork \
  --kill-child \
  true
```

Result:

```text
namespace launch exit=0
```

This confirms that the requested namespace launch completed successfully in the current environment.

It does not independently establish that every intended resource boundary is effective.

### Actual Landlock qualification

```json
{
  "status": "blocked",
  "reason": "[Errno 38] Function not implemented"
}
```

The Landlock ABI system call returned `ENOSYS`.

The probe therefore refused to proceed with its restricted worker execution.

The development environment also runs as root, so these observations cannot establish compatibility with your normal unprivileged Ubuntu workstation account.

---

# 07. Restricted Worker Qualification Adapter

The new adapter implements a fixed synthetic qualification worker.

It does not accept arbitrary shell commands, model-generated code or external agent programs.

```mermaid
flowchart TD
    REQUEST[Isolation Qualification]
    PLATFORM{Supported Linux Platform?}
    TOOL{Namespace Launcher Available?}
    ABI{Landlock ABI >= 3?}
    FIXTURE[Prepare Synthetic Evidence]
    LAUNCH[Launch Restricted Worker]
    VERIFY{All Containment Checks Passed?}
    PASS[Record Fixture Qualification]
    BLOCK[Reject Qualification]

    REQUEST --> PLATFORM
    PLATFORM -->|No| BLOCK
    PLATFORM -->|Yes| TOOL

    TOOL -->|No| BLOCK
    TOOL -->|Yes| ABI

    ABI -->|No| BLOCK
    ABI -->|Yes| FIXTURE

    FIXTURE --> LAUNCH
    LAUNCH --> VERIFY

    VERIFY -->|No| BLOCK
    VERIFY -->|Yes| PASS
```

### Intended worker restrictions

| Resource | Intended policy |
|---|---|
| Synthetic evidence | Read-only |
| Synthetic output directory | Scoped read/write |
| Synthetic credential file | Denied |
| Unrelated host files | Denied |
| Parent loopback service | Unreachable |
| CPU time | Two seconds |
| Individual output file size | 64 KiB |
| Core dumps | Disabled |
| Privilege escalation | `no_new_privs` |
| Execution deadline | Ten-second subprocess timeout |

The actual effectiveness of the filesystem and network restrictions remains unqualified.

---

## 08. Qualification Fixture

The adapter creates a temporary environment containing synthetic evidence and credentials.

```text
qualification-fixture/
├── evidence
├── secret
└── output/
    └── result
```

| Resource | Expected worker behavior |
|---|---|
| `evidence` | Successfully read |
| `evidence` modification | Rejected |
| `secret` | Access rejected |
| `/etc/passwd` | Access rejected |
| `output/result` | Successfully created |
| Parent loopback listener | Connection rejected |

No real credentials or private user files are used in the qualification fixture.

### Expected successful result

The following is the expected output on a compatible system, **not an observed successful result**.

```json
{
  "abi": 3,
  "checks": {
    "read_evidence": true,
    "write_evidence_denied": true,
    "secret_denied": true,
    "host_denied": true,
    "write_output": true,
    "parent_network_denied": true
  },
  "assurance": "fixed-fixture-only"
}
```

Even if all six checks pass on the target workstation, that result would qualify only this defined fixture and threat model.

---

# 09. Fail-Closed Execution Principle

The most important behavior introduced by R048 is the qualification adapter's refusal to fall back to unrestricted execution.

```mermaid
flowchart LR
    A[Isolation Required]
    B{Isolation Available?}
    C[Restricted Execution]
    D[Reject Execution]

    A --> B
    B -->|Yes| C
    B -->|No| D

    style D fill:#991b1b,color:#fff
```

### Qualification rejection conditions

| Condition | Adapter behavior |
|---|---|
| Unsupported operating system | Reject |
| Unsupported architecture | Reject |
| Missing namespace launcher | Reject |
| Landlock system call unavailable | Reject |
| Landlock ABI below minimum | Reject |
| Restricted worker launch failure | Reject |
| Missing containment result | Reject |
| Failed containment check | Reject |

There is no unrestricted fallback in this adapter.

**Important distinction:** this fail-closed behavior applies to the new qualification subsystem. It has not yet been integrated into the canonical assignment dispatcher.

The existing daemon must remain restricted to its trusted built-in workers.

---

## 10. Resource Containment

Execution isolation and resource management are related but separate responsibilities.

A worker that cannot read private files could still interfere with the human workstation through excessive CPU, memory or storage consumption.

| Resource | Existing or proposed mechanism | Qualification |
|---|---|---|
| CPU time | `RLIMIT_CPU` | Existing baseline |
| Individual file size | `RLIMIT_FSIZE` | Existing baseline |
| Core dumps | `RLIMIT_CORE` | Implemented in probe |
| Address space | `RLIMIT_AS` | Existing canonical workers |
| Aggregate memory | cgroups v2 | Pending |
| Process count | cgroups PID controller | Pending |
| Disk capacity | Workspace quota | Pending |
| GPU memory | Inference scheduler | Pending |
| GPU execution | Provider lifecycle management | Pending |
| Descendant termination | Supervisor and namespace lifecycle | Pending qualification |

### Target workstation allocation

For your Ryzen 7 5700X, RX 6700 XT and 16 GB RAM workstation, the initial resource strategy remains conservative.

| Resource | Proposed MVP policy |
|---|---|
| Resident language models | One |
| Concurrent local inference | One |
| Concurrent specialist workers | One initially |
| Logical specialist identities | Three |
| External inference expenditure | $0 by default |
| Human application priority | Preferred |
| Background resource exhaustion | Defer or reject assignment |

These limits remain engineering targets rather than measured workstation guarantees.

---

# 11. Actual Automated Test Results

Six new automated tests were executed.

```text
test_false_check ............. ok
test_incomplete_checks ...... ok
test_launch_failure ......... ok
test_missing_kernel ......... ok
test_missing_launcher ....... ok
test_old_abi ................ ok

----------------------------------------------------------------------
Ran 6 tests in 0.007s

OK
```

| Test ID | Verified behavior | Result |
|---|---|---|
| ISO-T001 | Missing namespace launcher rejected | PASS |
| ISO-T002 | Missing kernel support prevents worker launch | PASS |
| ISO-T003 | Unsupported Landlock ABI rejected | PASS |
| ISO-T004 | Failed restricted launch does not trigger fallback | PASS |
| ISO-T005 | Incomplete containment evidence rejected | PASS |
| ISO-T006 | Failed containment check rejects qualification | PASS |
| **Total** | | **6/6 PASS** |

### Evidence distinction

| Qualification | Result |
|---|---|
| Automated rejection logic | 6/6 passed |
| Actual namespace launch | Passed |
| Actual Landlock availability | Blocked |
| Actual restricted evidence access | Not executed |
| Actual credential denial | Not executed |
| Actual host-file denial | Not executed |
| Actual network isolation | Not executed |
| Emergency stop propagation | Not executed |
| Canonical integration | Not implemented |

The six automated tests use mocked prerequisite and subprocess responses. They verify rejection logic, not actual operating-system containment.

---

# 12. Threat Model & Security Coverage

| Threat | Candidate mitigation | Status |
|---|---|---|
| Unauthorized host-file reads | Landlock | Blocked |
| Unauthorized evidence modification | Landlock | Blocked |
| Credential exposure | Restricted filesystem | Blocked |
| Unauthorized network connection | Network namespace | Unqualified |
| Worker process visibility | PID namespace | Unqualified |
| Privilege escalation | `no_new_privs` | Implemented, unqualified |
| Excessive CPU consumption | Resource limits | Partial |
| Excessive memory consumption | Resource limits and cgroups | Partial |
| Fork-based resource exhaustion | PID limits | Pending |
| Unauthorized device access | Mount and device policy | Pending |
| Inherited file descriptor abuse | Descriptor allowlist | Pending |
| Host IPC access | Namespace and IPC policy | Pending |
| Malicious third-party runtime | Independent isolation | Pending |
| Kernel vulnerability | Stronger isolation or VM | Out of current scope |

Landlock does not independently address every metadata operation, device, inherited descriptor, IPC channel or system call.

The isolation architecture must therefore remain layered.

---

## 13. Relationship to the Original AMBIOS Architecture

R048 reinforces the original AMBIOS concept instead of replacing it.

```mermaid
flowchart TB
    CONTRACT[ambios.contract.json]
    POLICY[Deterministic Governance]
    GATEWAY[Capability Gateway]
    BROKER[Resource Broker]
    SANDBOX[Independent Isolation]
    WORKER[Specialist Worker]
    AUDIT[Execution Evidence]

    CONTRACT --> POLICY
    POLICY --> GATEWAY
    GATEWAY --> BROKER
    BROKER --> SANDBOX
    SANDBOX --> WORKER
    WORKER --> AUDIT
```

| Architectural layer | Responsibility |
|---|---|
| Contract | Declare permitted operations |
| Governance | Decide whether operations are authorized |
| Capability Gateway | Mediate operational access |
| Resource Broker | Supply scoped resources |
| Isolation environment | Independently enforce selected boundaries |
| Specialist | Perform assigned work |
| Audit system | Record execution evidence |

A contract describes what an agent is allowed to do. An isolation environment helps enforce what it can actually do.

Both are necessary for the long-term AMBIOS architecture.

---

# 14. Reproducing R048 on Your Ubuntu Workstation

### Step 1 — Extract the release

```bash
unzip ambios-r048.zip
cd ambios-r048
```

### Step 2 — Navigate to the isolation subsystem

```bash
cd services/isolation
```

### Step 3 — Execute the automated tests

```bash
python3 -m unittest -v test_isolation_probe
```

### Step 4 — Check your workstation environment

```bash
uname -a

id

command -v unshare

command -v bwrap

cat /sys/kernel/security/lsm
```

The last command may be unavailable depending on your kernel configuration and permissions.

### Step 5 — Execute actual isolation qualification

```bash
python3 isolation_probe.py
```

Run this under your normal workstation user account.

| Possible result | Meaning |
|---|---|
| All checks true | Fixed-fixture containment passed |
| `ENOSYS` | Required system call unavailable |
| `EPERM` | Required operation not permitted |
| Unsupported ABI | Kernel interface insufficient |
| Restricted launch failed | Namespace or execution prerequisite failed |
| Containment check failed | Expected boundary was not demonstrated |

Do not disable AppArmor, weaken system-wide namespace restrictions or run AMBIOS with elevated privileges simply to make the qualification pass.

A failed qualification should lead to a different isolation strategy, not weaker host security.

---

## 15. Updated Repository Structure

```text
ambios-r048/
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
│   ├── voice/
│   │   └── voice_gateway.py
│   │
│   ├── desktop/
│   │   └── ambient_hud.py
│   │
│   ├── workforce/
│   │   ├── registry.py
│   │   └── profiles.json
│   │
│   ├── memory/
│   │   ├── memory_kernel.py
│   │   └── context_broker.py
│   │
│   └── isolation/                  # NEW
│       ├── isolation_probe.py
│       ├── test_isolation_probe.py
│       ├── results.txt
│       ├── diagnostics.txt
│       ├── environment.json
│       └── README.md
│
├── qualification/
├── experiments/
└── docs/
```

The canonical daemon and previous subsystem implementations remain unchanged.

---

# 16. Implementation Coverage

| ID | Component | R048 status |
|---|---|---|
| ISO-001 | Isolation environment diagnostics | 🟢 Executed |
| ISO-002 | Execution assurance classification | 🟡 Architectural definition |
| ISO-003 | Restricted worker qualification adapter | 🟡 Implemented |
| ISO-004 | Fail-closed prerequisite checks | 🟢 Unit tested |
| ISO-005 | Read-only evidence restriction | 🟡 Implemented, unqualified |
| ISO-006 | Scoped writable output | 🟡 Implemented, unqualified |
| ISO-007 | Unauthorized host-file denial | 🔴 Blocked |
| ISO-008 | Credential access rejection | 🔴 Blocked |
| ISO-009 | Network isolation | 🟡 Qualification pending |
| ISO-010 | Process termination | ⚪ Pending |
| ISO-011 | Emergency stop propagation | ⚪ Pending |
