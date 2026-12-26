# Build and Runtime Plan

## Current evidence

The repository is a documentation scaffold. There is no executable daemon, package manifest, frontend, Rust workspace, test implementation, build entry point, or GitHub Actions workflow. Therefore the commands below are planned developer workflows, not verified setup instructions.

## Planned local workflow

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m unittest discover
```

When the desktop client exists:

```bash
pnpm install
pnpm test
pnpm build
```

The repository must not publish these as verified until the corresponding manifests and commands work in a clean checkout.

## Runtime topology

```text
apps/cli or apps/desktop
          │ versioned JSON over Unix socket
          ▼
       ambiosd
          ├── governance
          ├── intelligence gateway
          ├── workforce / context / memory / scheduler
          ├── supervisor -> runtime adapters
          ├── verification / lifecycle
          └── append-oriented audit + SQLite state
```

`ambiosd` is the source of truth. SQLite is local and WAL-enabled. A local provider is optional and cloud fallback is disabled unless explicitly configured. The daemon must remain usable without the GUI and uninstall must remain usable without the model.

## CI sequence

The future pull-request workflow is: format, lint, type check, unit tests, integration tests, security scans, property tests, build, qualification, and merge-queue protection. PR workflows receive no production credentials and must not execute untrusted fork code in privileged workflows.

## Qualification gate

No component is `QUALIFIED` until its actual initialization, tests, build, security checks, and relevant hardware/runtime evidence succeed. The missing R061 implementation and test archive currently block preservation and qualification work.
