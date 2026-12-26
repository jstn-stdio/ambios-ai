# Technology Matrix

This matrix separates repository evidence from target intent.

| Technology / tool | Current evidence | Target role | Status | Qualification evidence required |
|---|---|---|---|---|
| Python 3.12.3 | Interpreter available; no package manifest | Core daemon, governance, workforce, intelligence, memory, context, scheduler, supervisor, verification, lifecycle, audit, CLI | REQUIRED | Installable package, imports, tests, resource checks |
| Rust 1.75.0 / Cargo | Toolchain available; no workspace | Selective security-critical component only | CANDIDATE | ADR, benchmark, threat model, maintenance and removal path |
| Tauri 2 / React / TypeScript | No manifests or source | Desktop client | PROPOSED | Daemon connection, approval flow, emergency control, build |
| Unix sockets / JSON Schema | No protocol files | Local daemon IPC | REQUIRED | Schema validation, peer protection, timeout/cancel and malformed-input tests |
| SQLite / WAL / FTS5 | No database or migrations | Operational state, memory, audit metadata/search | REQUIRED | Initialization, migration, rollback, concurrency and recovery tests |
| llama.cpp | No binary, model, or benchmark | Local inference adapter | CANDIDATE | Workstation benchmark, CPU fallback, Vulkan result, RAM/VRAM record |
| OpenAI-compatible HTTP | No adapter | Remote provider adapter | CANDIDATE | Secret handling, timeout, normalization, accounting, disabled-by-default fallback |
| Cedar | No source, policy, or adapter | Policy evaluation mechanism only | CANDIDATE | License/source review, semantic comparison, reference/property tests, ADR |
| Linux isolation primitives | No qualified sandbox | Runtime restriction | CANDIDATE | Isolation test suite and A2/A3/A4 evidence |
| unittest | No test modules found | Historical compatibility baseline | REQUIRED | R061 tests recovered or replacement explicitly documented |
| Ruff | Not installed in current shell | Python formatting/lint | REQUIRED | CI and local execution |
| mypy or pyright | Not selected/configured | Selective static typing | CANDIDATE | Evaluation against package boundaries and ADR |
| GitHub Actions | No workflow present | CI gates | REQUIRED | PR workflow executes without production credentials |
| Gitleaks | `.gitleaks.toml` exists | Secret scanning | REQUIRED | CI invocation and test fixture |
| Trivy / Syft / Grype / Cosign / in-toto | No workflow or artifact evidence | Supply-chain assurance | CANDIDATE | Need assessment before adding each tool |

## Status meanings

`REQUIRED` is an architectural requirement, not proof of implementation. `IMPLEMENTED` requires executable repository evidence. `QUALIFIED` requires successful evidence-based checks. `CANDIDATE`, `PROPOSED`, and `DEFERRED` are not adoption claims. `BLOCKED` means a prerequisite is absent.
