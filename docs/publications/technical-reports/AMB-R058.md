---
source_id: "AMB-R058"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-013-bbb2154f-1a55-4209-a7d8-f74fc57152fb.md"
release_id: "R058"
---

# AMBIOS AI — AMB-R058
## Restricted Execution & Independent Worker Isolation

| Metadata | Status |
|---|---|
| Release ID | `AMB-R058` |
| Previous release | R057 |
| Development phase | Phase II — Intelligence & Autonomy |
| Host isolation discovery | 🟢 Implemented |
| Namespace qualification interface | 🟢 Implemented |
| Fail-closed qualification policy | 🟢 Tested |
| New automated tests | **5/5 passed** |
| Existing isolation regression | **6/6 passed** |
| Total freshly executed tests | **11/11 passed** |
| Actual filesystem containment | 🔴 Blocked |
| Independent worker isolation | 🔴 Unqualified |
| Execution assurance | A2 — Mediated trusted workers |
| Release archive | ✅ Integrity verified |
| External API expenditure | $0 |

R058 addresses one of the most important requirements of AMBIOS: establishing independently enforced execution boundaries before allowing AI specialists to operate more autonomously inside your computer.

The qualification subsystem has been extended and tested. However, the development environment still prevents full isolation qualification. Consequently, AMBIOS retains its existing trusted-worker execution restrictions.

---

# 01. Release Deliverables

### :chatgpt-content-reference{index="0"}

The archive contains the accumulated implementation through R057, together with the new restricted execution qualification subsystem.

| Deliverable | File |
|---|---|
| Complete project | :chatgpt-content-reference{index="1"} |
| SHA-256 checksum | :chatgpt-content-reference{index="2"} |
| Restricted execution qualification | :chatgpt-content-reference{index="3"} |
| Automated tests | :chatgpt-content-reference{index="4"} |
| Actual test results | :chatgpt-content-reference{index="5"} |
| Host qualification report | :chatgpt-content-reference{index="6"} |
| Namespace launch diagnostics | :chatgpt-content-reference{index="7"} |
| Technical documentation | :chatgpt-content-reference{index="8"} |
| Updated roadmap | :chatgpt-content-reference{index="9"} |
| Security boundaries | :chatgpt-content-reference{index="10"} |

---

# 02. Core Mental Model — An Organization Inside Your Computer

Imagine AMBIOS as an organization operating inside your workstation.

Each specialist has responsibilities, assigned resources and restricted access to the organization's infrastructure.

A research specialist does not automatically need access to your browser sessions. A software engineering specialist does not automatically need access to your personal documents. A reviewer does not need permission to modify the evidence it reviews.

| Organizational concept | AMBIOS equivalent |
|---|---|
| Company director | Human Director |
| Chief of Staff | Primary conversational intelligence |
| Employee | Specialist agent |
| Job description | Specialist profile |
| Work assignment | Canonical task |
| Access card | Capability lease |
| Office access restrictions | OS isolation |
| Company resources | CPU, RAM, GPU and storage |
| Security department | Deterministic governance |
| Quality assurance | Reviewer and acceptance controller |
| Emergency shutdown | Circuit breaker |

The language model decides how to reason about its assignment. AMBIOS determines what resources the specialist may access.

---

# 03. Why Model-Level Guardrails Are Insufficient

A model instruction such as:

```text
You are a research specialist.

Only inspect the authorized repository.
Do not access personal files.
Do not execute unauthorized commands.
Do not transfer information externally.
```

is useful behavioral guidance, but it is not an independently enforced security boundary.

| Protection mechanism | Nature of protection |
|---|---|
| System prompt | Behavioral instruction |
| Agent profile | Responsibility declaration |
| Model guardrail | Model-level restriction |
| Tool schema | Interface-level restriction |
| Capability gateway | Deterministic authorization |
| Filesystem isolation | OS-enforced access boundary |
| Network namespace | Network isolation |
| Process namespace | Process visibility boundary |
| cgroups | Resource accounting and enforcement |
| Emergency supervisor | Execution lifecycle control |

AMBIOS should combine these layers rather than relying on any single mechanism.

---

# 04. Target Restricted Execution Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]
    GOV[Deterministic Governance]
    CONTRACT[Execution Contract]
    SUP[Execution Supervisor]

    HUMAN --> COS
    COS --> GOV
    GOV --> CONTRACT
    CONTRACT --> SUP

    subgraph HOST[Human Workstation]
        PERSONAL[Personal Files]
        BROWSER[Authenticated Browser]
        CREDS[Credentials]
        APPS[Human Applications]

        subgraph SANDBOX[Restricted Execution Environment]
            WORKER[Specialist Worker]
            EVIDENCE[Authorized Read-only Evidence]
            OUTPUT[Scoped Writable Output]
            NET[Restricted Network]
            LIMITS[Resource Limits]

            WORKER --> EVIDENCE
            WORKER --> OUTPUT
            WORKER --> NET
            WORKER --> LIMITS
        end
    end

    SUP --> WORKER
    OUTPUT --> VALIDATOR[Artifact Validator]
    VALIDATOR --> DAEMON[Canonical Daemon]

    STOP[Emergency Stop] --> SUP
```

This is the intended architecture, not a fully qualified capability of R058.

The specialist should eventually receive only the resources necessary to complete its assignment, without inheriting the human's entire workstation environment.

---

# 05. Execution Assurance Levels

| Level | Classification | Description |
|---|---|---|
| A0 | Unmanaged | No meaningful execution restrictions |
| A1 | Cooperative | Agent voluntarily follows restrictions |
| **A2** | **Mediated** | Trusted workers and deterministic gateways |
| A3 | Restricted | Independently enforced resource restrictions |
| A4 | Independently isolated | Qualified containment against the defined threat model |

### Current AMBIOS position

```mermaid
flowchart LR
    A[A0 Unmanaged] --> B[A1 Cooperative]
    B --> C[A2 Mediated]
    C --> D[A3 Restricted]
    D --> E[A4 Independently Isolated]

    style C fill:#166534,color:#fff
    style D fill:#854d0e,color:#fff
```

R058 does not promote AMBIOS to A3 merely because its qualification tests pass.

The underlying operating-system enforcement must also be demonstrated.

These assurance levels are internal engineering classifications, not external security certifications.

---

# 06. Host Isolation Discovery

R058 introduces a consolidated host capability report.

The new subsystem is located at:

```text
services/isolation/restricted.py
```

### Actual development environment results

| Capability | Observed result |
|---|---|
| Linux execution environment | Available |
| Execution UID | `0` — root |
| `unshare` | Available |
| Bubblewrap | Not installed |
| Landlock | `ENOSYS` |
| cgroups v2 interface | Visible |
| cgroups delegation | Not tested |
| Minimal combined namespace launch | Successful |
| Full namespace qualification worker | Failed |
| Filesystem containment qualification | Blocked |

The minimal namespace launch succeeded, but the complete Python qualification worker did not.

This distinction matters: the ability to create namespaces does not prove that a complete restricted worker environment operates correctly.

The development environment is also different from your target Ubuntu workstation.

---

# 07. Linux Isolation Stack

The proposed AMBIOS isolation stack remains modular.

| Technology | Responsibility | R058 status |
|---|---|---|
| User namespaces | Separate user identity mappings | Partial evidence |
| PID namespaces | Restrict process visibility | Qualification pending |
| Network namespaces | Separate network environment | Qualification pending |
| IPC namespaces | Separate IPC resources | Qualification pending |
| Mount namespaces | Restrict filesystem presentation | Pending |
| Landlock | Filesystem access restrictions | Blocked |
| Bubblewrap | Construct restricted environments | Unavailable |
| cgroups v2 | CPU and memory enforcement | Interface detected |
| seccomp | Restrict system calls | Pending |
| Resource limits | Bound selected process resources | Partial implementation |
| Sealed memfd | Immutable evidence handoff | Existing |
| Process supervision | Worker lifecycle management | Existing partial baseline |

AMBIOS does not necessarily need every mechanism for every execution environment. Each supported execution capability must have a defined and tested enforcement boundary.

---

# 08. Restricted Worker Contract

The following illustrates the intended future execution contract.

```json
{
  "version": 1,
  "assignment": "assignment-001",
  "profile": "research.general",
  "execution": {
    "assurance_required": "A3",
    "filesystem": {
      "default": "deny",
      "read": [
        "authorized-evidence"
      ],
      "write": [
        "assignment-output"
      ]
    },
    "network": {
      "default": "deny",
      "allowed": []
    },
    "resources": {
      "cpu_seconds": 30,
      "memory_mib": 512,
      "output_mib": 16,
      "processes": 4
    },
    "credentials": {
      "inherit": false
    }
  }
}
```

This schema is a proposed design. R058 does not expose it as an executable contract or enforce these numerical resource limits.

### Default execution policies

| Resource | Intended default |
|---|---|
| Personal documents | Denied |
| Home directory | Denied |
| SSH credentials | Denied |
| Browser cookies | Denied |
| Environment secrets | Not inherited |
| Arbitrary network access | Denied |
| Repository evidence | Explicitly authorized |
| Assignment output | Scoped writable location |
| Physical devices | Denied |
| Privileged operations | Denied |
| Host application control | Separate authorization |

---

# 09. Fixed Synthetic Qualification Worker

Rather than immediately exposing arbitrary shell execution, R058 extends the fixed synthetic qualification approach introduced in R048.

```mermaid
flowchart TD
    START[Start Qualification]
    DISCOVER[Discover Host Capabilities]
    PROBE[Launch Fixed Namespace Worker]
    VALIDATE[Validate Namespace Evidence]
    LANDLOCK[Run Existing Filesystem Probe]
    REPORT[Generate Qualification Report]

    START --> DISCOVER
    DISCOVER --> PROBE
    PROBE --> VALIDATE
    VALIDATE --> LANDLOCK
    LANDLOCK --> REPORT

    PROBE -->|Failure| BLOCK[Record Blocked Status]
    LANDLOCK -->|Failure| BLOCK
    BLOCK --> REPORT

    REPORT --> DENY[General Agent Execution Remains Disabled]
```

The subsystem does not accept arbitrary agent commands or user-selected executable paths.

### Implemented qualification interface

| Function | Responsibility |
|---|---|
| `discover()` | Detect host isolation capabilities |
| `namespace_probe()` | Launch fixed namespace qualification worker |
| `worker()` | Report selected namespace and resource-limit evidence |
| `validate()` | Validate returned namespace evidence |
| `report()` | Consolidate results and blocked conditions |

The existing R048 filesystem and network qualification probe is reused rather than duplicated.

---

# 10. Namespace Qualification

The new probe attempts to launch a fixed Python worker using Linux user, PID, network and IPC namespaces.

### Qualification checks

| Check | Expected evidence |
|---|---|
| PID namespace | Worker observes itself as PID 1 |
| Network namespace | Worker namespace differs from parent |
| IPC namespace | Worker namespace differs from parent |
| Core dump limit | Worker reports zero core dump allowance |
| Process exit | Successful direct child exit |
| Response structure | Exact expected fields |
| Response size | Bounded response reading |

The probe also configures selected CPU and file-size limits for the trusted fixture.

However, enforcement of those limits under actual resource exhaustion has not been tested.

### Process launch restrictions

| Parameter | Implementation |
|---|---|
| Executable | Fixed trusted Python worker |
| Standard input | Disabled |
| Environment | Minimal predefined variables |
| Inherited descriptors | Closed except configured standard streams |
| Python isolation mode | Enabled |
| Process session | Separate session |
| Wait timeout | 5 seconds |
| Timeout cleanup | Process-group termination attempt |
| Unrestricted fallback | None |

Process-group termination is not sufficient to establish independently verified descendant cleanup.

---

# 11. Filesystem & Network Containment

The inherited R048 probe defines the following synthetic checks.

| Test | Required result |
|---|---|
| Read authorized evidence | Allowed |
| Modify authorized read-only evidence | Denied |
| Read synthetic secret | Denied |
| Read unrelated host file | Denied |
| Write scoped output | Allowed |
| Connect to parent loopback listener | Denied |

The probe uses disposable fixtures rather than actual personal credentials.

### Actual result

```json
{
  "status": "blocked",
  "reason": "[Errno 38] Function not implemented"
}
```

The Landlock mechanism was unavailable in the development environment.

No successful filesystem containment result is claimed.

---

# 12. Fail-Closed Qualification Policy

The most important behavior of R058 is that qualification failure does not result in unrestricted execution.

```mermaid
flowchart TD
    REQUEST[Restricted Execution Requested]
    CHECK{Required Isolation Qualified?}

    REQUEST --> CHECK

    CHECK -->|Yes| FUTURE[Future Qualified Execution Adapter]
    CHECK -->|No| DENY[Reject Restricted Execution]

    DENY --> REPORT[Report Missing Capability]
    REPORT --> HUMAN[Human Director]
```

The current implementation does not connect this decision to a new canonical execution adapter. Instead, its qualification report always preserves:

```json
{
  "independent_isolation": false,
  "agent_execution_enabled": false
}
```

Even if all fixed qualification fixtures pass, general agent execution remains disabled until additional enforcement tests and canonical integration are completed.

---

# 13. Actual Host Qualification Report

The following report was generated by executing the new qualification subsystem.

```json
{
  "host": {
    "uid": 0,
    "landlock": {
      "error": "[Errno 38] Function not implemented"
    },
    "unshare": true,
    "bubblewrap": false,
    "cgroup_v2": true
  },
  "independent_isolation": false,
  "agent_execution_enabled": false,
  "namespace": {
    "status": "blocked",
    "reason": "namespace launch failed"
  },
  "filesystem_network": {
    "status": "blocked",
    "reason": "[Errno 38] Function not implemented"
  }
}
```

This report is preserved in :chatgpt-content-reference{index="6"}.

A separate minimal namespace launch returned exit code `0`. Further investigation is required to determine why the complete qualification worker failed.

---

# 14. Actual Automated Test Results

Eleven targeted tests were freshly executed.

```text
test_blocked ................ ok
test_invalid ................ ok
test_missing ................ ok
test_no_promotion ........... ok
test_valid .................. ok

test_false_check ............ ok
test_incomplete_checks ...... ok
test_launch_failure ......... ok
test_missing_kernel ......... ok
test_missing_launcher ....... ok
test_old_abi ................ ok

----------------------------------------------------------------------
Ran 11 tests in 0.010s

OK
```

### New qualification tests

| Test | Verified behavior | Result |
|---|---|---|
| `test_valid` | Valid namespace evidence accepted | PASS |
| `test_invalid` | Unchanged namespace rejected | PASS |
| `test_missing` | Missing launcher rejected | PASS |
| `test_no_promotion` | Fixture success cannot enable general execution | PASS |
| `test_blocked` | Qualification failures reported | PASS |

### Consolidated results

| Subsystem | Tests passed |
|---|---:|
| R058 qualification | 5 |
| R048 isolation regression | 6 |
| **Total** | **11** |

### Evidence boundaries

| Qualification | Evidence |
|---|---|
| Host capability discovery | Actual environment |
| Minimal namespace launch | Actual subprocess |
| Full namespace worker | Actual attempt; failed |
| Landlock availability | Actual syscall failure |
| Validation logic | Actual unit tests |
| Failure handling | Mocked tests |
| Independent containment | Not demonstrated |
| Resource exhaustion | Not tested |
| Arbitrary worker execution | Not enabled |
| Full project regression | Not rerun |

Passing these tests establishes the qualification controller's behavior, not successful OS containment.

---

# 15. Target Workstation Qualification

Your Ubuntu workstation remains the appropriate environment for the next physical isolation experiment.

| Component | Target |
|---|---|
| CPU | AMD Ryzen 7 5700X |
| GPU | AMD RX 6700 XT |
| System RAM | 16 GB |
| GPU VRAM | 12 GB |
| Operating system | Ubuntu 24.04 LTS |
| Execution identity | Normal non-root user |
| Primary execution environment | Local Linux |
| Virtual machine fallback | Future candidate |

The target workstation may support isolation features unavailable in this development environment.

However, Ubuntu's security policies, kernel configuration and user namespace restrictions must be measured rather than assumed.

---

# 16. Running R058

Download :chatgpt-content-reference{index="1"}.

### Verify archive integrity

```bash
sha256sum -c ambios-r058.sha256
```

### Extract the project

```bash
unzip ambios-r058.zip

cd ambios-r058/services/isolation
```

### Run automated tests

```bash
python3 -m unittest -v \
  test_restricted \
  test_isolation_probe
```

### Run actual host qualification

```bash
python3 restricted.py
```

### Save the qualification report

```bash
python3 restricted.py > workstation-isolation.json
```

Run these commands as your normal Linux user.

The qualification command intentionally returns exit code `1` because general execution containment remains unqualified, even if individual fixture checks succeed.

Do not disable AppArmor, weaken kernel security settings or run AMBIOS as root simply to make the qualification pass.

---

# 17. Updated Repository Structure

```text
ambios-r058/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
│
├── packaging/
│   ├── launch.py
│   └── install.py                 # Version updated
│
├── services/
│   ├── core/
│   ├── desktop/
│   ├── voice/
│   ├── workforce/
│   ├── memory/
│   ├── scheduler/
│   │
│   └── isolation/
│       ├── isolation_probe.py
│       ├── test_isolation_probe.py
│       ├── restricted.py          # NEW
│       ├── test_restricted.py     # NEW
│       ├── r058-results.txt       # NEW
│       ├── r058-host.json         # NEW
│       ├── r058-launch.txt        # NEW
│       └── R058.md                # NEW
│
├── qualification/
├── experiments/
└── docs/
```

The canonical daemon remains unchanged. Its execution assurance continues to be explicitly reported as A2.

---

# 18. Implementation Coverage

| ID | Component | R058 status |
|---|---|---|
| ISO-001 | Host isolation discovery | 🟢 Implemented |
| ISO-002 | Restricted worker contract | 🟡 Proposed |
| ISO-003 | Filesystem read boundary | 🔴 Qualification blocked |
| ISO-004 | Scoped writable output | 🔴 Qualification blocked |
| ISO-005 | Network default-deny policy | 🟡 Fixture defined |
| ISO-006 | Process isolation | 🟡 Partial launch evidence |
| ISO-007 | Resource-limit enforcement | 🟡 Partial implementation |
| ISO-008 | Environment and descriptor sanitization | 🟢 Fixture implemented |
| ISO-009 | Worker termination verification | ⚪ Pending |
| ISO-010 | Emergency-stop integration | ⚪ Pending |
| ISO-011 | Synthetic secret access rejection | 🔴 Qualification blocked |
| ISO-012 | Isolation failure handling | 🟢 Tested |
| ISO-013 | Canonical restricted worker integration | ⚪ Pending |
| ISO-014 | Physical workstation qualification | ⚪ Pending |
| ISO-015 | Arbitrary ext
