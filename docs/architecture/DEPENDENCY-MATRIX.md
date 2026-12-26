# Dependency Matrix

No runtime dependency is currently installed by this repository: there is no `pyproject.toml`, `package.json`, `Cargo.toml`, lockfile, or executable source. The entries below are controlled adoption boundaries, not an installed dependency list.

| Boundary | Initial dependency | Version policy | Status | License / source record | Replacement or removal path |
|---|---|---|---|---|---|
| Python core | CPython | `>=3.12,<3.14` initially | REQUIRED | PSF; python.org | Keep protocol-independent modules portable; support newer Python after CI |
| Python packaging | `pyproject.toml` backend to be selected | Pin build backend after ADR | REQUIRED | Record backend license in ADR | Standard PEP 517 build can replace backend |
| IPC contract | JSON + JSON Schema validator | Version schemas explicitly | REQUIRED | Standards; validator license pending selection | Keep schema files authoritative; replace validator behind interface |
| State | SQLite with WAL and FTS5 | Use system/embedded version supporting required features | REQUIRED | Public domain SQLite | Migrations and repository interfaces isolate storage |
| Local model | llama.cpp adapter | Pin qualified revision/model separately | CANDIDATE | Verify upstream license at adoption | Provider interface permits replacement or removal |
| Remote model | OpenAI-compatible HTTP adapter | No provider SDK until justified | CANDIDATE | Record chosen client license at adoption | HTTP adapter boundary prevents core coupling |
| Policy | Cedar adapter | Version only after source qualification | CANDIDATE | Verify Apache-2.0/upstream source at adoption | Reference evaluator remains the fallback |
| Frontend | React, TypeScript, Vite, pnpm | Introduce together when desktop begins | PROPOSED | Record package licenses from lockfile | Tauri boundary keeps UI replaceable |
| Desktop shell | Tauri 2 | Pin major/minor through lockfiles | PROPOSED | Record upstream license at adoption | CLI and daemon remain usable without GUI |
| Python quality | Ruff | Pin in dev dependency group | REQUIRED | Record version/license in manifest | Replace only by ADR |
| Type checking | mypy or pyright | Select one after evaluation | CANDIDATE | Record selected tool/license | Type-checking is non-authoritative to runtime |
| Testing | stdlib `unittest`; Hypothesis candidate | Preserve historical compatibility | REQUIRED / CANDIDATE | Record licenses at adoption | No pytest migration without ADR |

## Adoption gate

Before adding any row as an installed dependency, record the problem, alternatives rejected, license, maintenance, security model, resource cost, and removal path in an ADR. Do not add cloud, database, queue, search, or observability infrastructure without demonstrated need.
