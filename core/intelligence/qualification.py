"""Validation primitives for local model/workstation qualification (R064)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class QualificationStatus(StrEnum):
    QUALIFIED = "qualified"
    REJECTED = "rejected"
    INCOMPLETE = "incomplete"


@dataclass(frozen=True, slots=True)
class WorkstationObservation:
    model_id: str
    quantization: str
    context_tokens: int
    generation_tokens: int
    generation_seconds: float
    system_ram_gib: float
    available_ram_gib: float
    gpu_vram_gib: float | None = None
    measured_gpu_vram_gib: float | None = None
    cpu_fallback: bool = False


@dataclass(frozen=True, slots=True)
class QualificationDecision:
    status: QualificationStatus
    reasons: tuple[str, ...]


class WorkstationQualifier:
    """Apply explicit qualification gates to measured observations."""

    def __init__(self, *, min_ram_headroom_gib: float = 2.0) -> None:
        if min_ram_headroom_gib < 0:
            raise ValueError("min_ram_headroom_gib must not be negative")
        self._min_ram_headroom_gib = min_ram_headroom_gib

    def evaluate(self, observation: WorkstationObservation) -> QualificationDecision:
        missing = []
        if not observation.model_id.strip():
            missing.append("model_id")
        if not observation.quantization.strip():
            missing.append("quantization")
        if observation.context_tokens <= 0:
            missing.append("context_tokens")
        if observation.generation_tokens <= 0:
            missing.append("generation_tokens")
        if observation.generation_seconds <= 0:
            missing.append("generation_seconds")
        if observation.system_ram_gib <= 0 or observation.available_ram_gib < 0:
            missing.append("ram_measurement")
        if missing:
            return QualificationDecision(QualificationStatus.INCOMPLETE, tuple(sorted(missing)))

        reasons = []
        if observation.available_ram_gib < self._min_ram_headroom_gib:
            reasons.append("insufficient_ram_headroom")
        if observation.gpu_vram_gib is not None:
            if observation.measured_gpu_vram_gib is None:
                reasons.append("missing_measured_vram")
            elif observation.measured_gpu_vram_gib > observation.gpu_vram_gib:
                reasons.append("measured_vram_exceeds_declared_vram")
        if reasons:
            return QualificationDecision(QualificationStatus.REJECTED, tuple(reasons))
        return QualificationDecision(QualificationStatus.QUALIFIED, ("measured_observation_passed",))
