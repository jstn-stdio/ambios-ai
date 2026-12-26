"""Durable checkpoint and interrupted-work recovery primitives for R068."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from enum import StrEnum
from typing import Any


class CheckpointStatus(StrEnum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    INTERRUPTED = "interrupted"


@dataclass(frozen=True, slots=True)
class RecoveryCheckpoint:
    assignment_id: str
    sequence: int
    status: CheckpointStatus
    payload: dict[str, Any]


class CheckpointStore:
    """Persist the latest checkpoint per assignment and recover active work."""

    def __init__(self, database: str = ":memory:") -> None:
        self._connection = sqlite3.connect(database)
        self._connection.row_factory = sqlite3.Row
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS assignment_checkpoints (
                assignment_id TEXT PRIMARY KEY,
                sequence INTEGER NOT NULL,
                status TEXT NOT NULL,
                payload TEXT NOT NULL
            )
            """
        )
        self._connection.commit()

    def save(self, checkpoint: RecoveryCheckpoint) -> None:
        if not checkpoint.assignment_id.strip() or checkpoint.sequence < 0:
            raise ValueError("checkpoint identity and sequence are required")
        existing = self._connection.execute(
            "SELECT sequence FROM assignment_checkpoints WHERE assignment_id = ?",
            (checkpoint.assignment_id,),
        ).fetchone()
        if existing is not None and checkpoint.sequence < existing[0]:
            raise ValueError("checkpoint sequence cannot move backward")
        self._connection.execute(
            """
            INSERT INTO assignment_checkpoints (assignment_id, sequence, status, payload)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(assignment_id) DO UPDATE SET
                sequence = excluded.sequence,
                status = excluded.status,
                payload = excluded.payload
            """,
            (
                checkpoint.assignment_id,
                checkpoint.sequence,
                checkpoint.status.value,
                json.dumps(checkpoint.payload, sort_keys=True),
            ),
        )
        self._connection.commit()

    def get(self, assignment_id: str) -> RecoveryCheckpoint | None:
        row = self._connection.execute(
            "SELECT * FROM assignment_checkpoints WHERE assignment_id = ?", (assignment_id,)
        ).fetchone()
        if row is None:
            return None
        return RecoveryCheckpoint(
            assignment_id=row["assignment_id"],
            sequence=row["sequence"],
            status=CheckpointStatus(row["status"]),
            payload=json.loads(row["payload"]),
        )

    def recover_interrupted(self) -> tuple[RecoveryCheckpoint, ...]:
        rows = self._connection.execute(
            "SELECT assignment_id FROM assignment_checkpoints WHERE status = ?",
            (CheckpointStatus.RUNNING.value,),
        ).fetchall()
        recovered = []
        for row in rows:
            checkpoint = self.get(row["assignment_id"])
            assert checkpoint is not None
            interrupted = RecoveryCheckpoint(
                assignment_id=checkpoint.assignment_id,
                sequence=checkpoint.sequence,
                status=CheckpointStatus.INTERRUPTED,
                payload={**checkpoint.payload, "recovered_from": CheckpointStatus.RUNNING.value},
            )
            self.save(interrupted)
            recovered.append(interrupted)
        return tuple(recovered)

    def close(self) -> None:
        self._connection.close()
