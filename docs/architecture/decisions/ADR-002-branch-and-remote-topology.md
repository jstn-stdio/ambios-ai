# ADR-002: Branch and remote topology

Status: Accepted for repository initialization

Date: 2026-12-26

## Decision

AMBIOS uses a three-tier branch flow:

```text
feature/* or hotfix/*
          |
          v
    development
          |
          v
   release/*  --->  main  --->  prod
```

- `development` is the integration branch for active implementation.
- `feature/<area>-<short-name>` branches start from `development` and merge back through pull requests.
- `release/<version>` branches are cut from `development` for qualification and merge into both `main` and `prod` after acceptance.
- `main` is the public integration and release-history branch.
- `prod` is the production promotion branch and must never receive direct feature work.
- `hotfix/<short-name>` branches start from `prod`; accepted hotfixes merge into `prod`, `main`, and `development`.

The current remote baseline has all three long-lived branches at the same scaffold commit. No release is implied by that equality.

## Remote topology

| Remote | Role | Change policy |
| --- | --- | --- |
| `origin` | Canonical AMBIOS AI repository | Owns contracts, core runtime, shared packages, docs, and qualification evidence |
| `assets` | Shared visual/media repository | Consumed by explicit asset updates; no runtime ownership |
| `cloud` | Cloud service repository | Owns deployable cloud services and cloud-specific infrastructure |
| `operations` | Operations repository | Owns environments, runbooks, observability, and operational automation |
| `security` | Restricted security repository | Owns private assessments and sensitive security material |

Satellite remotes remain separate repositories. They are not copied into the canonical source tree and must integrate through versioned contracts or documented release artifacts.

## Application assessment

The repository is currently a canonical scaffold, not a runnable application:

- `apps/`, `core/`, `packages/`, `providers/`, `runtimes/`, `tests/`, and qualification directories contain `.gitkeep` placeholders only.
- There is no package manifest, build entry point, executable source module, test implementation, or CI workflow.
- The substantive baseline is the RDEF documentation set, project-state metadata, directory contract, and historical evidence.

## Delivery strategy

1. Convert the accepted RDEF records into a traceable implementation backlog, starting with the unresolved release and security dependencies.
2. Define the canonical contracts before implementing adapters: identity, capability, assignment, runtime, evidence, and lifecycle boundaries.
3. Implement the smallest vertical slice around the canonical daemon, governance, durable assignment state, and evidence recording.
4. Add qualification and CI before promoting the first release branch.
5. Integrate providers, desktop/CLI interfaces, remote services, and packaging only behind the canonical contracts.

Until executable source, tests, and CI exist, the project remains in repository initialization and `release_decision` remains `HOLD`.

## Consequences

- All implementation work targets `development`, keeping `main` and `prod` releasable.
- Cross-repository coupling is explicit and reviewable.
- Empty directories remain intentionally tracked with `.gitkeep` until their first implementation files arrive.
- Branch creation does not qualify or release the application.
