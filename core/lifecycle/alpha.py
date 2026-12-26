"""Evidence-based private-alpha release gate for R070."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Iterable


class AlphaDecision(StrEnum):
    READY = "ready"
    HOLD = "hold"


@dataclass(frozen=True, slots=True)
class AlphaAssessment:
    decision: AlphaDecision
    missing_releases: tuple[str, ...]
    blockers: tuple[str, ...]


class PrivateAlphaGate:
    """Require release evidence and explicit closure of release blockers."""

    def __init__(self, *, required_releases: Iterable[str] = ("R062", "R063", "R064", "R065", "R066", "R067", "R068", "R069")) -> None:
        self._required = tuple(required_releases)

    def assess(
        self,
        *,
        implemented_releases: Iterable[str],
        blockers: Iterable[str] = (),
        external_evidence_complete: bool = False,
    ) -> AlphaAssessment:
        implemented = frozenset(implemented_releases)
        missing = tuple(release for release in self._required if release not in implemented)
        active_blockers = list(blockers)
        if not external_evidence_complete:
            active_blockers.append("external_evidence_incomplete")
        if missing:
            active_blockers.append("required_release_missing")
        decision = AlphaDecision.READY if not active_blockers else AlphaDecision.HOLD
        return AlphaAssessment(decision, missing, tuple(active_blockers))
