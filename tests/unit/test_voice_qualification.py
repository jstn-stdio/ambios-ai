import unittest

from core.intelligence.voice_qualification import (
    VoiceObservation,
    VoiceQualificationStatus,
    VoiceQualifier,
)


class VoiceQualifierTests(unittest.TestCase):
    def setUp(self) -> None:
        self.qualifier = VoiceQualifier()

    def observation(self, **changes: object) -> VoiceObservation:
        values = {
            "device_id": "microphone-001",
            "sample_rate_hz": 16_000,
            "channels": 1,
            "capture_seconds": 10.0,
            "round_trip_latency_ms": 220.0,
            "noise_floor_db": -48.0,
            "transcription_success_rate": 0.98,
        }
        values.update(changes)
        return VoiceObservation(**values)

    def test_accepts_measured_voice_path(self) -> None:
        self.assertEqual(
            self.qualifier.evaluate(self.observation()).status,
            VoiceQualificationStatus.QUALIFIED,
        )

    def test_rejects_latency_noise_and_transcription_failures(self) -> None:
        decision = self.qualifier.evaluate(
            self.observation(
                round_trip_latency_ms=700.0,
                noise_floor_db=-20.0,
                transcription_success_rate=0.8,
            )
        )
        self.assertEqual(decision.status, VoiceQualificationStatus.REJECTED)
        self.assertEqual(
            set(decision.reasons),
            {"latency_too_high", "noise_floor_too_high", "transcription_success_too_low"},
        )

    def test_marks_missing_capture_measurements_incomplete(self) -> None:
        decision = self.qualifier.evaluate(self.observation(device_id="", capture_seconds=0))
        self.assertEqual(decision.status, VoiceQualificationStatus.INCOMPLETE)
        self.assertIn("device_id", decision.reasons)


if __name__ == "__main__":
    unittest.main()
