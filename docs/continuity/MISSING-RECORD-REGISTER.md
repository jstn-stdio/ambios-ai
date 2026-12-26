# Missing Record Register

Status: continuity register; no record in this table is being created or claimed as historical evidence.

## Basis

This register compares the record ranges explicitly enumerated in the Desktop Tray conversation with the current repository file inventory. The conversation is not authoritative for record content, so every entry is `MISSING/UNVERIFIED` until recovered from the original archive or source project.

## Referenced gaps

| Family | Referenced range | Present locally | Missing / unverified | Required action |
|---|---|---|---|---|
| FV | FV-001..FV-009 | FV-001 | FV-002..FV-009 | Recover or mark missing |
| HYP | HYP-001..HYP-018 | HYP-001 | HYP-002..HYP-018 | Recover or mark missing |
| RQ | RQ-001..RQ-020 | RQ-001 | RQ-002..RQ-020 | Recover or mark missing |
| TR | TR-00..TR-12 | none | TR-00..TR-12 | Recover original technical research records |
| AMB-R | AMB-R001..AMB-R061 | AMB-R013..AMB-R061 | AMB-R001..AMB-R012 | Recover original research records |
| AMB-R | AMB-R062 proposed | none | AMB-R062 | Create only when research begins |
| FE | FE-001..FE-018 | FE-002, FE-007, FE-009, FE-016, FE-017 | FE-001, FE-003..FE-006, FE-008, FE-010..FE-015, FE-018 | Recover experiment records |
| WP | WP-001..WP-030 | WP-001..WP-018 | WP-019..WP-030 | Recover or formally propose |
| PDR | PDR-001..PDR-020 | PDR-001 | PDR-002..PDR-020 | Recover product records |
| VS | VS-001..VS-020 | VS-001 | VS-002..VS-020 | Recover validation records |
| SEC | SEC-001..SEC-020 | SEC-001 | SEC-002..SEC-020 | Recover security records |
| QA | QA-001..QA-020 | QA-001 | QA-002..QA-020 | Recover qualification records |
| RG | RG-001..RG-018 | RG-001 | RG-002..RG-018 | Recover release gates |
| PUB | PUB-001..PUB-017 | PUB-001 | PUB-002..PUB-017 | Recover publications |
| MR | MR-001..MR-020 | MR-001 | MR-002..MR-020 | Recover market research |
| LR | LR-001..LR-020 | LR-001 | LR-002..LR-020 | Recover literature reviews |
| R | R001..R062 | R001..R021, R023..R030, R032..R033, R035..R039, R051..R062 | R022, R031, R034, R040..R050 | Recover release records and artifacts |

## Not treated as missing

- `SA-001..SA-014` are present locally.
- `DEBT-001..DEBT-015` are present locally.
- `CR-001` is present locally.
- `ADR-001..ADR-003` are present locally.

## Safety rule

Do not create placeholder historical files for the gaps above. For each item, first search the authoritative R061 archive and original project sources. If no source is found, record the item as unavailable. New records may be created only when a current dependency requires them and the record is explicitly marked `PROPOSED` or `BLOCKED`.
