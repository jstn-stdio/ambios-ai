# Desktop Tray Continuity Record

Status: context reconciled; source recovery pending.

## Product boundary

The AMBIOS desktop tray/HUD is a client of the canonical daemon. It may present status, assignments, workforce state, approvals, notifications, voice/text interaction, resource state, connection state, and emergency controls. It must not own canonical task, governance, memory, assignment, release, policy, or execution state.

## Historical context

The `(AMBIOS)Desktop Tray App Idea` conversation was read in full: 114 turns across 12 pages. It describes a historical R061 archive with 333 files and names likely source paths under `services/`, `experiments/`, and `qualification/`. The archive itself is not attached to the conversation and is not present on disk.

The conversation is therefore retained as continuity context only. Its path lists and generated explanations are not substitutes for source files, checksums, tests, or qualification logs.

## Recoverable implementation map

| Historical path named in chat | Canonical destination discussed | Current evidence | Action |
|---|---|---|---|
| `services/desktop/ambient_hud.py` | `apps/desktop/src/ambient_hud.py` | Chat path only | Await archive |
| `services/core/ambiosctl.py` | `apps/cli/src/ambiosctl.py` | Chat path only | Await archive |
| `services/core/ambiosd.py` | `core/daemon/src/ambiosd.py` | Chat path only | Await archive |
| `services/core/intelligence.py` | `core/intelligence/src/intelligence.py` | Chat path only | Await archive |
| `services/memory/memory_kernel.py` | `core/memory/kernel/memory_kernel.py` | Chat path only | Await archive |
| `services/memory/context_broker.py` | `core/context/broker/context_broker.py` | Chat path only | Await archive |
| `services/workforce/*.py` | `core/workforce/*` | Chat path only | Await archive |
| `services/scheduler/admission.py` | `core/scheduler/src/admission.py` | Chat path only | Await archive |
| `services/isolation/restricted.py` | `core/isolation/src/restricted.py` | Chat path only | Await archive |
| `services/voice/*.py` | Core voice/intelligence boundary | Chat path only | Await archive |

## Continuation rule

Do not create these implementation files from names alone. Once the archive is recovered, preserve the original file contents, record a source-to-canonical mapping, and verify before moving or copying.
