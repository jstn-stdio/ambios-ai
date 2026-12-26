# ADR-003: Canonical Technology Stack and Adoption Boundaries

Status: accepted as the target architecture; implementation and qualification remain pending.

## Context

The repository contains historical release and architecture records but no recoverable R061 executable implementation, package manifests, tests, build entry point, or CI workflow. A technology list without status boundaries would create false implementation and production-readiness claims.

## Decision

AMBIOS will use the smallest local-first stack capable of preserving human authority:

- Python 3.12+ for the core daemon and application services.
- SQLite with WAL and FTS5 for local state, memory, and search.
- Unix domain sockets with versioned JSON and JSON Schema for local daemon IPC.
- Adapter boundaries for providers, runtimes, and policy evaluation.
- Tauri 2 with React and TypeScript as the planned desktop client.
- GitHub Actions and repository-reviewed documentation as the delivery baseline.

Rust, llama.cpp, Cedar, Linux isolation tools, frontend tooling, property testing, and supply-chain signing tools remain candidates or proposals until their individual evidence gates and ADR requirements are satisfied. No candidate is qualified from documentation alone.

## Consequences

The daemon is the source of truth; GUI, SDK, provider, runtime, and model implementations cannot bypass governance. Local development remains lightweight and constrained to the target 16 GiB workstation. Recovery of R061 remains a prerequisite for claiming preservation or beginning dependent implementation work.

Constraint: The actual checkout lacks executable R061 source, tests, manifests, and CI.
Rejected: Installing every named candidate immediately | It would increase resource, security, and maintenance cost without evidence of need.
Confidence: high
Scope-risk: broad
Directive: Future dependency additions must record license, maintenance, security model, resource cost, and removal path.
Tested: PROJECT-STATE.json validation, diff check, required document presence, and implementation evidence scan.
Not-tested: Runtime, package installation, IPC, database, frontend, security, and hardware qualification; no executable implementation exists.
