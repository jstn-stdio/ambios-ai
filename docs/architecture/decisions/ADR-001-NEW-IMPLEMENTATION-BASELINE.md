# ADR-001: Establish a new implementation baseline after historical source recovery failure

Status: Accepted
Date: 2026-12-26

## Decision

AMBIOS will implement R062–R070 as a new, verified baseline in this repository. The unavailable R061 archive remains historical evidence only and will not be reconstructed from incomplete chat snippets.

## Constraints

- The R061 archive and executable source are unavailable.
- The linked conversation contains plans, examples, and partial snippets but no complete filename-identifiable application baseline.
- New work must be attributable to this repository, tested locally, and recorded by release.

## Consequences

- The new releases must not be described as recovered R061 implementation.
- Each release must add executable source, focused tests, evidence, and explicit limitations.
- R062 is the first implementation step and must not depend on an unimplemented GUI, model provider, or remote service.
