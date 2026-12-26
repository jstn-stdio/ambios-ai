import unittest

from core.intelligence.qualification import (
    QualificationStatus,
    WorkstationObservation,
    WorkstationQualifier,
)


class WorkstationQualifierTests(unittest.TestCase):
    def setUp(self) -> None:
        self.qualifier = WorkstationQualifier()

    def observation(self, **changes: object) -> WorkstationObservation:
        values = {
            "model_id": "local-test-model",
            "quantization": "Q4_K_M",
            "context_tokens": 4096,
            "generation_tokens": 128,
            "generation_seconds": 12.5,
            "system_ram_gib": 16.0,
            "available_ram_gib": 4.0,
        }
        values.update(changes)
        return WorkstationObservation(**values)

    def test_accepts_complete_observation_with_headroom(self) -> None:
        decision = self.qualifier.evaluate(self.observation())
        self.assertEqual(decision.status, QualificationStatus.QUALIFIED)

    def test_rejects_insufficient_headroom(self) -> None:
        decision = self.qualifier.evaluate(self.observation(available_ram_gib=1.5))
        self.assertEqual(decision.status, QualificationStatus.REJECTED)
        self.assertIn("insufficient_ram_headroom", decision.reasons)

    def test_rejects_unmeasured_declared_gpu(self) -> None:
        decision = self.qualifier.evaluate(self.observation(gpu_vram_gib=12.0))
        self.assertEqual(decision.status, QualificationStatus.REJECTED)
        self.assertIn("missing_measured_vram", decision.reasons)

    def test_marks_missing_measurements_incomplete(self) -> None:
        decision = self.qualifier.evaluate(self.observation(model_id="", generation_seconds=0))
        self.assertEqual(decision.status, QualificationStatus.INCOMPLETE)
        self.assertIn("model_id", decision.reasons)


if __name__ == "__main__":
    unittest.main()
