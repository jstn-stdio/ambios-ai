import unittest
from datetime import datetime, timedelta, timezone

from core.supervisor.sustained import OperationMonitor, OperationStatus


class OperationMonitorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = datetime(2026, 12, 26, tzinfo=timezone.utc)
        self.monitor = OperationMonitor(max_active_assignments=2, heartbeat_timeout_seconds=30)

    def test_heartbeat_is_healthy(self) -> None:
        self.monitor.heartbeat("assignment-1", at=self.now)
        snapshot = self.monitor.inspect("assignment-1", now=self.now + timedelta(seconds=10))
        self.assertEqual(snapshot.status, OperationStatus.HEALTHY)

    def test_missing_heartbeat_is_unknown_and_old_heartbeat_is_stale(self) -> None:
        self.assertEqual(self.monitor.inspect("missing", now=self.now).status, OperationStatus.UNKNOWN)
        self.monitor.heartbeat("assignment-1", at=self.now)
        snapshot = self.monitor.inspect("assignment-1", now=self.now + timedelta(seconds=31))
        self.assertEqual(snapshot.status, OperationStatus.STALE)

    def test_active_capacity_is_bounded(self) -> None:
        self.monitor.heartbeat("assignment-1", at=self.now)
        self.monitor.heartbeat("assignment-2", at=self.now)
        self.monitor.heartbeat("assignment-3", at=self.now)
        self.assertEqual(
            self.monitor.inspect("assignment-3", now=self.now).status,
            OperationStatus.CAPACITY_EXCEEDED,
        )


if __name__ == "__main__":
    unittest.main()
