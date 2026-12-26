# Source Recovery Blocker

## Finding

The repository contains historical R061 records but no R061 source archive, executable modules, tests, or execution logs. The linked Desktop Tray conversation claims an `ambios-r061.zip` existed and lists 333 paths, but the actual archive is unavailable from the conversation attachments and absent from `/home/justine`.

## Impact

- The historical application code cannot be copied into `apps/desktop`, `apps/cli`, or `core` with integrity.
- R061 regression behavior cannot be re-executed locally.
- R062 continuation cannot be honestly marked implemented.
- Generated conversation code/path descriptions cannot serve as source evidence.

## Exit conditions

This blocker exits when either:

1. The authoritative R061 archive/source is added and verified; or
2. An ADR explicitly replaces the unavailable historical baseline and defines a new implementation baseline.

Until then, continuity records and architecture documentation may advance, but source reconstruction and qualification must remain on hold.
