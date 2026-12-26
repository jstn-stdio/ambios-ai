# AMBIOS Roadmap

## Now: recover the baseline

1. Locate or explicitly replace the missing R061 source archive and executable regression behavior.
2. Establish the first minimal Python package and test harness only after the baseline decision is recorded.
3. Implement the canonical daemon boundary and versioned protocol schemas.

## Dependency order

Governance → intelligence admission → workforce → memory/context → supervisor → verification → isolation → lifecycle → Python SDK → TypeScript SDK → Tauri desktop → CLI expansion → runtime/provider expansion.

The cloud platform and community registry remain deferred until the local architecture is stable and demand is evidenced.

## Guardrails

- `development` is the integration branch; `main` is production/release history.
- Candidates such as Cedar, llama.cpp, Rust, sandbox technologies, and supply-chain signing tools require qualification evidence and ADRs.
- Do not introduce cloud infrastructure or fashionable dependencies without a demonstrated need.
- Do not mark a component qualified from documentation alone.

## Current blocker

The missing R061 implementation/archive and absent executable test/build infrastructure prevent the next implementation claim. The technology setup is documented, but the stack is not yet established by execution.
