# Existing record inventory

This inventory covers identifier-bearing records present in the checkout. A record is not treated as implementation evidence merely because it exists.

| Family | Observed records | Status |
| --- | --- | --- |
| `FV` | `FV-001` | Existing |
| `HYP` | `HYP-001` | Existing |
| `RQ` | `RQ-001` | Existing |
| `TR` | None | Missing; no `TR-*` files found |
| `MR` | `MR-001` | Existing |
| `LR` | `LR-001` | Existing |
| `CR` | `CR-001` | Existing |
| `SA` | `SA-001` through `SA-014` | Existing |
| `ADR` | `ADR-001`, `ADR-002` | Existing |
| `EXP` | None | Missing; no `EXP-*` files found |
| `FE` | `FE-002`, `FE-007`, `FE-009`, `FE-016`, `FE-017` | Existing, non-executable records |
| `PDR` | `PDR-001` | Existing |
| `MV` | `MV-001` | Existing |
| `VS` | `VS-001` | Existing |
| `WP` | `WP-001` through `WP-018` | Existing |
| `R` | `R001`–`R021`, selected `R023`–`R039`, `R051`–`R062` | Existing release records with gaps |
| `QA` | `QA-001` | Existing |
| `SEC` | `SEC-001` | Existing |
| `DEBT` | `DEBT-001` through `DEBT-015` | Existing |
| `RG` | `RG-001` | Existing |
| `PUB` | `PUB-001` | Existing |

## Reconciliation categories

- **EXISTING:** The identifier file is present in the expected canonical directory.
- **DUPLICATE:** `AMB-R046` and `AMB-R056` have explicitly named source variants; they require provenance review, not deletion.
- **OVERLAPPING:** Several debt records repeat the same R061/R062 planning material; semantic deduplication is not yet authorized.
- **MISSING:** No `TR-*`, `EXP-*`, or extended records are present beyond the observed set.
- **INCOMPLETE:** Records that describe implementation or qualification without local source/test evidence remain incomplete as local evidence.
- **BLOCKED:** R061 implementation reconciliation and any R062 implementation are blocked by absent executable baseline.
- **SUPERSEDED:** None established from repository evidence.
- **PROPOSED:** The follow-up prompt’s `TR-13+`, `SA-015+`, `ADR-EXT-*`, `WP-EXT-*`, and related families are backlog proposals, not existing records.
