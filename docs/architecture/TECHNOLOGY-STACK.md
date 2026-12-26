# AMBIOS Technology Stack

Status: canonical direction, not a qualification report.

This document records the smallest stack intended to support the AMBIOS architecture. A technology marked `REQUIRED` is an architectural requirement; `CANDIDATE` and `PROPOSED` items are not adopted or qualified. The repository currently contains no executable AMBIOS implementation, so no component below should be read as production-ready.

## Architecture boundaries

```text
Human -> Application -> SDK / Protocol -> ambiosd -> Governance
      -> Workforce / Intelligence -> Supervisor -> Runtime
      -> Verification -> Artifact
```

The canonical daemon name is `ambiosd`. The application is a client, the model is not an authority, the SDK is not a security boundary, and the registry is not authorization. OS controls enforce capabilities. Emergency control must not depend on inference.

## Canonical choices

| Area | Decision | Status | Version / constraint | Qualification state |
|---|---|---|---|---|
| Core | Python | REQUIRED | 3.12+; repository evidence: 3.12.3 available | Not implemented |
| Native/security-critical components | Rust | CANDIDATE | Stable; introduce only with an ADR | Not adopted |
| Desktop shell | Tauri 2 | PROPOSED | Adopt only when desktop implementation begins | Not adopted |
| Desktop UI | React + TypeScript | PROPOSED | TypeScript strict mode; Vite and pnpm proposed | Not adopted |
| CLI | Python CLI | REQUIRED | Must call daemon protocol; no direct privileged bypass | Not implemented |
| Local IPC | Unix domain sockets | REQUIRED | Same-user protection, peer authentication, bounded messages, timeouts, cancellation | Not implemented |
| Wire format | Versioned JSON + JSON Schema | REQUIRED | No silent contract changes; request/assignment/attempt/event IDs | Not implemented |
| State | SQLite | REQUIRED | WAL; operational state, memory, and audit logically separated | Not implemented |
| Search | SQLite FTS5 | REQUIRED for memory search | Must be migration-backed and tested | Not implemented |
| Process execution | Python subprocess/asyncio | REQUIRED | Supervisor verifies process state externally | Not implemented |
| Local inference | llama.cpp | CANDIDATE | One resident model initially; CPU fallback and Vulkan measured | Not qualified |
| Remote inference | Adapter boundary | REQUIRED | OpenAI-compatible HTTP first; cloud fallback explicitly disabled by default | Not implemented |
| Policy | AMBIOS policy model; Cedar adapter under evaluation | REQUIRED / CANDIDATE | Cedar requires source, license, semantic, reference, and property-test review | Not adopted |
| Isolation | Linux namespaces, Landlock, bubblewrap, cgroups v2, seccomp, systemd | CANDIDATE | Never enable arbitrary execution before qualification | Not qualified |
| Tests | `unittest` compatibility baseline | REQUIRED | Do not migrate historical tests without an ADR; Hypothesis/mutmut candidates | No tests present |
| Quality | Ruff; mypy or pyright after evaluation | REQUIRED / CANDIDATE | Select one type checker through an ADR | Not configured |
| Security | Gitleaks; Trivy; Syft/Grype and signing/provenance candidates | REQUIRED / CANDIDATE | Minimum necessary tooling; no PR production credentials | Partial config only |
| CI | GitHub Actions | REQUIRED | Format, lint, type check, tests, security, build, qualification | No workflow present |
| Docs | Markdown + Mermaid; MkDocs/equivalent evaluate | REQUIRED / CANDIDATE | Git-reviewed source of truth | Markdown present |

## Resource constraints

The initial workstation target is Ubuntu 24.04 LTS, AMD Ryzen 7 5700X, 16 GiB RAM, RX 6700 XT with 12 GiB VRAM, and local NVMe/HDD storage. Initial engineering targets are one managed generation, one resident local model, three background assignments, and at least 2 GiB RAM headroom. These are measurement targets, not benchmark claims.

## Adoption rule

Every new dependency must document the problem solved, why existing code or a suitable OSS project is insufficient, license, maintenance, security model, resource cost, and removal path. Material choices require an ADR. No dependency is qualified from documentation alone.
