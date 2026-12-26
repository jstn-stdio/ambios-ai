# AMBIOS Context

AMBIOS is a local-first, model-independent, governed autonomy system. Human authority is preserved by placing applications and SDKs above a canonical daemon, and by keeping governance, capability enforcement, supervision, verification, and audit outside model control.

## Current repository truth

This checkout is a documentation scaffold, not an implemented R061 runtime. No executable source, package manifest, test suite, build entry point, or CI workflow is present. R061 remains a historical documented baseline whose source archive and regression behavior have not been recovered. R062 and later work are not implemented or qualified.

## Canonical boundaries

The target monorepo uses Python for the core, SQLite/WAL/FTS5 for local state and memory, Unix domain sockets with versioned JSON/JSON Schema for local IPC, adapter boundaries for providers and runtimes, and Tauri 2/React/TypeScript as a future desktop client. The daemon is `ambiosd`; it is the source of truth and the GUI is replaceable.

See [the technology stack](docs/architecture/TECHNOLOGY-STACK.md), [the interface map](docs/architecture/INTERFACE-MAP.md), and [the repository reconciliation](docs/architecture/REPOSITORY-RECONCILIATION.md) for evidence and constraints.

## Development posture

Use the `development` branch for implementation. Release history is promoted to `main`; there is no duplicate `prod` branch. Do not claim implementation, qualification, or production readiness without executable evidence.
