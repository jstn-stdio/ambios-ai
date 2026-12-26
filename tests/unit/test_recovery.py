import unittest

from core.lifecycle.recovery import CheckpointStatus, CheckpointStore, RecoveryCheckpoint


class CheckpointStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.store = CheckpointStore()

    def tearDown(self) -> None:
        self.store.close()

    def test_persists_latest_checkpoint(self) -> None:
        self.store.save(RecoveryCheckpoint("assignment-1", 1, CheckpointStatus.RUNNING, {"step": "one"}))
        self.store.save(
            RecoveryCheckpoint("assignment-1", 2, CheckpointStatus.COMPLETED, {"step": "two"})
        )
        checkpoint = self.store.get("assignment-1")
        self.assertIsNotNone(checkpoint)
        self.assertEqual(checkpoint.status, CheckpointStatus.COMPLETED)
        self.assertEqual(checkpoint.sequence, 2)

    def test_recovers_running_assignments_as_interrupted(self) -> None:
        self.store.save(RecoveryCheckpoint("assignment-1", 3, CheckpointStatus.RUNNING, {"attempt": 1}))
        recovered = self.store.recover_interrupted()
        self.assertEqual(len(recovered), 1)
        self.assertEqual(recovered[0].status, CheckpointStatus.INTERRUPTED)
        self.assertEqual(self.store.get("assignment-1").status, CheckpointStatus.INTERRUPTED)

    def test_rejects_backward_checkpoint_sequence(self) -> None:
        self.store.save(RecoveryCheckpoint("assignment-1", 2, CheckpointStatus.RUNNING, {}))
        with self.assertRaises(ValueError):
            self.store.save(RecoveryCheckpoint("assignment-1", 1, CheckpointStatus.COMPLETED, {}))


if __name__ == "__main__":
    unittest.main()
