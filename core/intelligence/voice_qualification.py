"""Measured voice-path qualification gates for R065."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class VoiceQualificationStatus(StrEnum):
    QUALIFIED = "qualified"
    REJECTED = "rejected"
    INCOMPLETE = "incomplete"


@dataclass(frozen=True, slots=True)
class VoiceObservation:
    device_id: str
    sample_rate_hz: int
    channels: int
    capture_seconds: float
    round_trip_latency_ms: float
    noise_floor_db: float
    transcription_success_rate: float


@dataclass(frozen=True, slots=True)
class VoiceDecision:
    status: VoiceQualificationStatus
    reasons: tuple[str, ...]


class VoiceQualifier:
    def __init__(
        self,
        *,
        max_latency_ms: float = 500.0,
        max_noise_floor_db: float = -35.0,
        min_transcription_success_rate: float = 0.95,
    ) -> None:
        self._max_latency_ms = max_latency_ms
        self._max_noise_floor_db = max_noise_floor_db
        self._min_success = min_transcription_success_rate

    def evaluate(self, observation: VoiceObservation) -> VoiceDecision:
        missing = []
        if not observation.device_id.strip():
            missing.append("device_id")
        if observation.sample_rate_hz <= 0:
            missing.append("sample_rate_hz")
        if observation.channels <= 0:
            missing.append("channels")
        if observation.capture_seconds <= 0:
            missing.append("capture_seconds")
        if observation.round_trip_latency_ms < 0:
            missing.append("round_trip_latency_ms")
        if not 0 <= observation.transcription_success_rate <= 1:
            missing.append("transcription_success_rate")
        if missing:
            return VoiceDecision(VoiceQualificationStatus.INCOMPLETE, tuple(sorted(missing)))

        reasons = []
        if observation.round_trip_latency_ms > self._max_latency_ms:
            reasons.append("latency_too_high")
        if observation.noise_floor_db > self._max_noise_floor_db:
            reasons.append("noise_floor_too_high")
        if observation.transcription_success_rate < self._min_success:
            reasons.append("transcription_success_too_low")
        if reasons:
            return VoiceDecision(VoiceQualificationStatus.REJECTED, tuple(reasons))
        return VoiceDecision(VoiceQualificationStatus.QUALIFIED, ("measured_voice_path_passed",))
