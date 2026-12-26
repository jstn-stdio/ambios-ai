"""Bounded sustained-operation monitoring for R069."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import StrEnum


class OperationStatus(StrEnum):
    HEALTHY = "healthy"
    STALE = "stale"
    CAPACITY_EXCEEDED = "capacity_exceeded"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class OperationSnapshot:
    assignment_id: str
    status: OperationStatus
    last_heartbeat: datetime | None
    active_assignments: int


class OperationMonitor:
    def __init__(self, *, max_active_assignments: int = 3, heartbeat_timeout_seconds: float = 30.0) -> None:
        if max_active_assignments < 1 or heartbeat_timeout_seconds <= 0:
            raise ValueError("operation limits must be positive")
        self._max_active = max_active_assignments
        self._timeout = timedelta(seconds=heartbeat_timeout_seconds)
        self._heartbeats: dict[str, datetime] = {}

    def heartbeat(self, assignment_id: str, *, at: datetime | None = None) -> None:
        if not assignment_id.strip():
            raise ValueError("assignment_id is required")
        self._heartbeats[assignment_id] = (at or datetime.now(timezone.utc)).astimezone(timezone.utc)

    def inspect(self, assignment_id: str, *, now: datetime | None = None) -> OperationSnapshot:
        current = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
        last = self._heartbeats.get(assignment_id)
        active = len(self._heartbeats)
        if last is None:
            status = OperationStatus.UNKNOWN
        elif active > self._max_active:
            status = OperationStatus.CAPACITY_EXCEEDED
        elif current - last > self._timeout:
            status = OperationStatus.STALE
        else:
            status = OperationStatus.HEALTHY
        return OperationSnapshot(assignment_id, status, last, active)

    def inspect_all(self, *, now: datetime | None = None) -> tuple[OperationSnapshot, ...]:
        return tuple(self.inspect(assignment_id, now=now) for assignment_id in sorted(self._heartbeats))
