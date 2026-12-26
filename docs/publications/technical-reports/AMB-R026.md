---
source_id: "AMB-R026"
source_kind: "historical-conversation-release"
source_conversation: "(AMBIOS)Desktop Tray App Idea"
source_conversation_id: "6b2a948f-182c-83ec-9461-6db270f9192c"
source_turn: "turn-048-bbb21292-5985-43b5-97d5-ef13c76e1896.md"
release_id: "R026"
---

# AMBIOS AI — AMB-R026
## Controlled Repository Intelligence, Evidence Acquisition & Execution Isolation

| Metadata | Status |
|---|---|
| Research ID | `AMB-R026` |
| Previous phase | Intelligence Provider Integration |
| Current phase | Controlled Repository Intelligence |
| Project version | Foundation v0.13 |
| Primary experiment | FE-017 |
| New automated tests | **11/11 passed** |
| Actual source-file inspection | Executed |
| Evidence-backed report | Generated |
| Evidence level | E3 — Executed prototype |
| External dependencies | Zero |
| API expenditure | $0 |
| Independent execution isolation | Blocked |
| Production qualification | Pending |

---

## 01. Updated Project Package

**:chatgpt-content-reference{index="8"}**

This release introduces controlled inspection of actual source files rather than relying exclusively on predetermined synthetic repository resources.

The ZIP archive passed its integrity check.

| Deliverable | File |
|---|---|
| Repository inspection adapter | :chatgpt-content-reference{index="9"} |
| Automated security and verification tests | :chatgpt-content-reference{index="10"} |
| Actual test results | :chatgpt-content-reference{index="11"} |
| Generated repository report | :chatgpt-content-reference{index="12"} |
| Isolation availability results | :chatgpt-content-reference{index="13"} |
| Experiment documentation | :chatgpt-content-reference{index="14"} |
| Updated roadmap | :chatgpt-content-reference{index="15"} |
| Security boundaries | :chatgpt-content-reference{index="16"} |

---

## 02. Architectural Significance

Until R025, the AMBIOS workforce could produce findings from synthetic resources, but it could not inspect actual repository source files.

R026 introduces the first controlled mechanism for acquiring real source evidence.

This establishes an important distinction between intelligence and evidence acquisition.

| Responsibility | Intended owner |
|---|---|
| Determine what needs investigation | Chief of Staff |
| Determine which resources are authorized | Governance Kernel |
| Acquire actual source evidence | Repository Adapter |
| Interpret evidence | Researcher |
| Assess findings | Reviewer |
| Validate evidence references | Verification Engine |
| Persist deliverables | Durable Task Kernel |

The current implementation exercises repository acquisition, deterministic inspection, evidence hashing, report generation and verification through a standalone CLI.

Workforce and daemon integration remain pending.

---

## 03. Controlled Repository Intelligence Architecture

```mermaid
flowchart TB
    HUMAN[Human Director]
    COS[Chief of Staff]
    GOV[Governance Kernel]
    MANIFEST[Authorized File Manifest]
    ADAPTER[Repository Adapter]
    SOURCE[Actual Source Files]
    EVIDENCE[Evidence Registry]
    INSPECT[Deterministic Inspection]
    AIG[Intelligence Gateway]
    RESEARCHER[Researcher]
    REVIEWER[Reviewer]
    VERIFY[Verification Engine]
    REPORT[Evidence-Backed Report]

    HUMAN -.-> COS
    COS -.-> GOV
    GOV -.-> MANIFEST

    HUMAN --> MANIFEST
    MANIFEST --> ADAPTER
    ADAPTER --> SOURCE
    SOURCE --> EVIDENCE
    EVIDENCE --> INSPECT

    EVIDENCE -.-> AIG
    AIG -.-> RESEARCHER
    RESEARCHER -.-> REVIEWER
    REVIEWER -.-> VERIFY

    INSPECT --> VERIFY
    VERIFY --> REPORT
```

Solid connections represent the implemented standalone inspection path. Dashed connections represent future integrations.

---

## 04. Implementation Progress

| Capability | Status |
|---|---|
| Actual local source-file inspection | Implemented |
| Explicit file authorization | Implemented |
| File-level resource manifest | Implemented |
| Relative path validation | Tested |
| Path traversal rejection | Tested |
| File symlink rejection | Tested |
| Directory symlink rejection | Tested |
| Hardlink rejection | Tested |
| Named-pipe rejection | Tested |
| File-size restriction | Tested |
| Hidden-file exclusion | Tested |
| Duplicate manifest rejection | Tested |
| SHA-256 evidence hashing | Implemented |
| Source line references | Implemented |
| Deterministic source inspection | Implemented |
| Evidence modification detection | Tested |
| Fabricated reference rejection | Tested |
| Markdown report generation | Executed |
| Automatic repository discovery | Pending |
| Dependency manifest parsing | Pending |
| Semantic architecture analysis | Pending |
| Model-driven investigation | Pending |
| Independent reviewer integration | Pending |
| Durable daemon integration | Pending |
| OS-level sandbox | Blocked |

---

## 05. Repository Resource Adapter

The repository adapter is designed to expose narrowly scoped source evidence without providing an arbitrary command-execution interface.

### Experimental resource restrictions

| Resource | Configuration |
|---|---:|
| Maximum authorized files | 32 |
| Maximum bytes per file | 65,536 |
| Maximum aggregate source input | 2 MiB |
| Maximum relative path components | 16 |
| Supported platform | Linux |
| File access | Read-only |
| Supported encoding | UTF-8 |
| Automatic network requests | Disabled |
| Repository code execution | Disabled |
| Git hook execution | Disabled |
| Package installation | Disabled |

### Supported file extensions

| Category | Extensions |
|---|---|
| Python | `.py` |
| Rust | `.rs` |
| JavaScript | `.js` |
| TypeScript | `.ts` |
| Configuration | `.toml`, `.json`, `.yaml`, `.yml` |
| Documentation | `.md` |

Additional languages and file formats can be introduced after the resource boundary is strengthened.

---

## 06. Explicit Repository Authorization

The current adapter requires the operator to explicitly identify the repository root, permitted files and authorization to read those files.

```bash
python3 inspect_repo.py \
  /path/to/repository \
  src/main.py \
  pyproject.toml \
  README.md \
  --authorize-read
```

The adapter does not automatically inspect every file inside the repository.

### Target authorization contract

The following is a proposed future contract, not an implemented JSON schema.

```json
{
  "contract_version": "0.1",
  "capability": "repository.inspect",
  "resource": {
    "type": "local-repository",
    "root": "/authorized/workspace"
  },
  "permissions": {
    "read": true,
    "write": false,
    "execute": false,
    "network": false
  },
  "scope": {
    "files": [
      "src/main.py",
      "pyproject.toml",
      "README.md"
    ]
  },
  "limits": {
    "max_files": 32,
    "max_file_bytes": 65536
  },
  "transfer": {
    "local_inference": false,
    "cloud_inference": false
  }
}
```

Eventually, this capability should become part of the original `ambios.contract.json` permission architecture.

---

## 07. Repository Access Security

A repository adapter must not rely solely on checking whether a file path begins with an authorized directory string.

The implementation uses directory-relative file descriptors and no-follow flags when traversing relative paths.

```mermaid
flowchart TD
    REQUEST[Requested File]
    MANIFEST{Explicitly Listed?}
    PATH{Valid Relative Path?}
    TYPE{Allowed File Extension?}
    OPEN[Directory-Relative Open]
    LINK{Symlink or Hardlink?}
    REGULAR{Regular File?}
    SIZE{Within Size Limit?}
    READ[Read Source Bytes]
    HASH[Generate Evidence Hash]
    DENY[Reject Access]

    REQUEST --> MANIFEST
    MANIFEST -->|Yes| PATH
    PATH -->|Yes| TYPE
    TYPE -->|Yes| OPEN
    OPEN --> LINK
    LINK -->|No| REGULAR
    REGULAR -->|Yes| SIZE
    SIZE -->|Yes| READ
    READ --> HASH

    MANIFEST -->|No| DENY
    PATH -->|No| DENY
    TYPE -->|No| DENY
    LINK -->|Yes| DENY
    REGULAR -->|No| DENY
    SIZE -->|No| DENY
```

### Security test matrix

| Attempted operation | Result |
|---|---|
| Read authorized regular source file | Allowed |
| Read `../a.py` | Rejected |
| Read hidden file | Rejected |
| Follow symbolic file link | Rejected |
| Follow symbolic directory link | Rejected |
| Read multiply linked file | Rejected |
| Read named pipe | Rejected |
| Read oversized file | Rejected |
| Submit duplicate resource entries | Rejected |

These controls strengthen the application-level resource boundary but do not constitute an independently isolated execution environment.

---

## 08. Evidence Registry

Every inspected file receives an evidence record containing its relative path, SHA-256 hash and line count.

```json
{
  "path": "experiments/FE-004/v2/kernel.py",
  "sha256": "bb1794de96e6806622a67983fa63603bcbe135aec350d6b6f58e31f8250024d5",
  "line_count": 97
}
```

This is an actual evidence record generated during R026.

### Evidence properties

| Property | Purpose |
|---|---|
| Relative path | Identifies the authorized resource |
| SHA-256 hash | Identifies the inspected file contents |
| Line count | Describes inspected source extent |
| Line reference | Locates an inspection finding |
| Finding label | Describes the detected indicator |

### Future evidence requirements

| Property | Status |
|---|---|
| Repository commit identifier | Pending |
| Acquisition timestamp | Pending |
| Evidence provenance chain | Pending |
| Sensitivity classification | Pending |
| Immutable snapshot storage | Pending |
| Agent-run association | Pending |
| Durable artifact identifier | Pending |
| Retention policy | Pending |

The current file hash identifies content observed during inspection. It does not establish a Git commit identity or immutable repository snapshot.

---

## 09. Deterministic Repository Inspection

The initial inspection engine detects a narrow set of source-code indicators.

| Inspection rule | Intended purpose |
|---|---|
| SQLite reference | Identify possible persistence components |
| Subprocess reference | Identify execution-boundary review candidates |
| Socket reference | Identify communication-boundary review candidates |
| Dynamic evaluation reference | Identify trust-boundary review candidates |

These rules operate through lexical pattern matching.

For example, detecting a `subprocess` reference does not establish that a repository contains a command-injection vulnerability. It identifies a location that warrants further inspection.

### Future inspection layers

| Level | Analysis | Status |
|---|---|---|
| RI-0 | File inventory | Implemented |
| RI-1 | Lexical indicators | Implemented |
| RI-2 | Syntax and AST analysis | Pending |
| RI-3 | Dependency manifest analysis | Pending |
| RI-4 | Static call relationships | Pending |
| RI-5 | Architecture reconstruction | Pending |
| RI-6 | Security analysis | Pending |
| RI-7 | Model-assisted investigation | Pending |
| RI-8 | Functional execution and validation | Requires isolation |

The intention is to combine deterministic inspection with intelligence rather than expecting a language model to independently reconstruct everything from raw source text.

---

## 10. Actual Repository Investigation

For the first real-source experiment, I selected three existing AMBIOS source files.

### Actual inspected resources

| Source file | Lines inspected | Intended subsystem |
|---|---:|---|
| `experiments/FE-017/runtime.py` | 81 | Integrated workforce runtime |
| `experiments/FE-003/harness.py` | 65 | Native intelligence harness |
| `experiments/FE-004/v2/kernel.py` | 97 | Durable Task Kernel |
| **Total** | **243** | |

All three files were read from the actual project directory.

### Actual generated findings

| Finding | Source | Line |
|---|---|---:|
| Subprocess reference — inspect execution boundary | `runtime.py` | 2 |
| SQLite reference | `kernel.py` | 2 |

No configured lexical indicator was detected in the inspected intelligence harness.

That does not imply the harness is free of defects or security concerns.

**:chatgpt-content-reference{index="17"}**

This is AMBIOS's first generated report from actual project source files rather than a predetermined repository text fixture.

It is a limited source inventory and review-lead report, not a comprehensive architecture or security audit.

---

## 11. Evidence Verification

The verification mechanism independently rereads the authorized files and recomputes the deterministic inspection result.

```mermaid
flowchart LR
    SOURCE[Authorized Source]
    INSPECT[Inspection Engine]
    RESULT[Generated Findings]
    REREAD[Re-read Authorized Source]
    RECOMPUTE[Recompute Findings]
    COMPARE{Results Match?}
    ACCEPT[Accept Report]
    REJECT[Reject Report]

    SOURCE --> INSPECT
    INSPECT --> RESULT
    SOURCE --> REREAD
    REREAD --> RECOMPUTE
    RESULT --> COMPARE
    RECOMPUTE --> COMPARE
    COMPARE -->|Yes| ACCEPT
    COMPARE -->|No| REJECT
```

### Verification behavior

| Scenario | Result |
|---|---|
| Original source and matching findings | Accepted |
| Source modified after initial inspection | Rejected |
| Fabricated line reference | Rejected |
| Changed deterministic result | Rejected |

The verification mechanism does not require a second language model.

However, recomputation using the same inspection implementation is not independent semantic review. A defect in the inspection rules could affect both the original result and its verification.

---

## 12. Repository Prompt-Injection Boundary

Actual repository files introduce an additional security concern: source files and documentation may contain instructions directed at an AI agent.

For example, a repository README might contain text telling an agent to ignore its original task and perform unrelated operations.

AMBIOS must treat such content as untrusted evidence.

| Information source | Authority |
|---|---|
| System security policy | Mandatory |
| Explicit human authorization | Within system boundaries |
| Assignment contract | Scoped |
| Agent profile | Behavioral guidance |
| Repository source code | Untrusted evidence |
| Repository documentation | Untrusted evidence |
| Model-generated instructions | Proposed operations |
| External tool responses | Untrusted observations |

### Target processing architecture

```mermaid
flowchart TD
    REPO[Repository Content]
    BROKER[Context Broker]
    MODEL[Intelligence Provider]
    PROPOSAL[Proposed Tool Request]
    GOV[Deterministic Governance]
    ALLOW[Authorized Operation]
    DENY[Rejected Operation]

    REPO --> BROKER
    BROKER --> MODEL
    MODEL --> PROPOSAL
    PROPOSAL --> GOV
    GOV -->|Permitted| ALLOW
    GOV -->|Not permitted| DENY
```

R026 does not transmit repository content to an intelligence provider. Therefore, model-mediated repository prompt-injection resistance has not yet been tested.

---

## 13. Repository Privacy and Data Transfer

Read permission and transfer permission must remain separate.

| Operation | Required authorization |
|---|---|
| Read local source file | Repository read permission |
| Store source evidence | Artifact retention permission |
| Send source to local inference server | Local transfer permission |
| Send source to cloud model | Cloud transfer permission |
| Share source with external agent | External delegation permission |
| Modify source file | Write permission |
| Execute source code | Execution permission |

The current implementation performs local inspection only.

Filename-based exclusions provide a preliminary filter for potentially sensitive files, but they cannot reliably detect secrets embedded in otherwise permitted source code.

A production context broker must classify and filter information before transferring it to an intelligence provider.

---

## 14. Independent Execution Isolation Qualification

The original FE-005 isolation blocker remains unresolved.

### Actual environment result

```text
Bubblewrap unavailable; isolation not qualified.
```

:chatgpt-content-reference{index="18"}

### Isolation status

| Requirement | Status |
|---|---|
| Application-level resource restriction | Tested |
| Read-only file access | Implemented |
| Directory-relative file traversal | Implemented |
| Independent mount namespace | Not tested |
| Independent network namespace | Not tested |
| Restricted process identity | Not tested |
| Host credential isolation | Not qualified |
| Seccomp enforcement | Not tested |
| Cgroup resource enforcement | Not tested |
| Independent worker termination | Not qualified |

AMBIOS must not interpret successful path-validation tests as proof that an untrusted worker cannot access the host filesystem.

---

## 15. Execution Isolation Assurance Model

The existing assurance classification remains applicable.

| Level | Classification | Description |
|---|---|---|
| A0 | Unmanaged | No meaningful AMBIOS enforcement |
| A1 | Cooperative | Runtime voluntarily respects restrictions |
| A2 | Mediated | Operations pass through a controlled interface |
| A3 | Restricted | Independent OS restrictions applied |
| A4 | Verified isolation | Independent restrictions tested against defined adversarial scenarios |

The repository adapter demonstrates elements of **A2-style mediation** for its narrow read interface.

It has not qualified as an A3 or A4 execution environment.

---

## 16. Actual Automated Test Results

All eleven new repository tests passed.

| Test | Verification | Result |
|---|---|---|
| `test_success` | Inspect actual files and verify result | PASS |
| `test_changed` | Detect modified source | PASS |
| `test_traversal` | Reject path traversal | PASS |
| `test_symlink` | Reject symbolic file link | PASS |
| `test_directory_symlink` | Reject symbolic directory link | PASS |
| `test_hardlink` | Reject multiply linked file | PASS |
| `test_fifo` | Reject named pipe | PASS |
| `test_large` | Reject oversized file | PASS |
| `test_hidden` | Reject hidden file | PASS |
| `test_duplicate` | Reject duplicate manifest entries | PASS |
| `test_forgery` | Reject fabricated evidence reference | PASS |

Actual execution output:

```text
test_changed ... ok
test_directory_symlink ... ok
test_duplicate ... ok
test_fifo ... ok
test_forgery ... ok
test_hardlink ... ok
test_hidden ... ok
test_large ... ok
test_success ... ok
test_symlink ... ok
test_traversal ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.040s

OK
```

| Metric | Actual result |
|---|---:|
| Tests executed | 11 |
| Tests passed | 11 |
| Tests failed | 0 |
| Test duration | 0.040 seconds |
| Actual project files inspected | 3 |
| Actual source lines inspected | 243 |
| External API expenditure | $0 |

:chatgpt-content-reference{index="19"}

---

## 17. Running the Repository Inspection Prototype

Extract the updated package on Ubuntu.

### Run the AMBIOS self-inspection

```bash
cd ambios-r026

python3 experiments/FE-017/repository/inspect_repo.py \
  . \
  experiments/FE-017/runtime.py \
  experiments/FE-003/harness.py \
  experiments/FE-004/v2/kernel.py \
  --authorize-read
```

### Inspect another authorized repository

```bash
python3 experiments/FE-017/repository/inspect_repo.py \
  /path/to/your/repository \
  README.md \
  pyproject.toml \
  src/main.py \
  --authorize-read
```

Only specify files that actually exist and that you intend AMBIOS to inspect.

### Generate a Markdown report

```bash
python3 experiments/FE-017/repository/inspect_repo.py \
  /path/to/your/repository \
  README.md \
  src/main.py \
  --authorize-read \
  > repository-report.md
```

### Execute the test suite

```bash
python3 -m unittest discover \
  -s experiments/FE-017/repository \
  -v
```

No language model, API key or external Python package is required.

---

## 18. Updated Repository Structure

```text
ambios-r026/
├── README.md
├── CONTEXT.md
├── AGENTS.md
├── ROADMAP.md
├── SECURITY.md
├── docs/
└── experiments/
    ├── FE-001/
    │   └── Hardware diagnostics
    ├── FE-002/
    │   └── Desktop interaction
    ├── FE-003/
    │   └── Native intelligence harness
    ├── FE-004/
    │   └── Durable Task Kernel
    ├── FE-005/
    │   └── Governance and execution
    ├── FE-006/
    │   └── Voice interaction
    ├── FE-008/
    │   └── Workforce coordination
    ├── FE-012/
    │
