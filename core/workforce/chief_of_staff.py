"""Operational Chief of Staff planning for R063.

The planner creates bounded, reviewable proposals. It never executes work or
turns a model response into authority without passing the R062 admission gate.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Iterable
from uuid import uuid4

from core.intelligence.admission import AdmissionDecision, AdmissionRequest, AdmissionService


class ProposalStatus(StrEnum):
    ADMITTED = "admitted"
    DENIED = "denied"


@dataclass(frozen=True, slots=True)
class Objective:
    objective_id: str
    workspace_id: str
    requester_id: str
    description: str
    steps: tuple[str, ...]

    @classmethod
    def from_steps(
        cls,
        description: str,
        *,
        workspace_id: str,
        requester_id: str,
        steps: Iterable[str],
        objective_id: str | None = None,
    ) -> "Objective":
        cleaned = tuple(step.strip() for step in steps if step.strip())
        if not description.strip():
            raise ValueError("objective description must not be empty")
        if not cleaned:
            raise ValueError("objective requires at least one step")
        return cls(
            objective_id=objective_id or f"obj-{uuid4().hex}",
            workspace_id=workspace_id,
            requester_id=requester_id,
            description=description.strip(),
            steps=cleaned,
        )


@dataclass(frozen=True, slots=True)
class DelegationProposal:
    proposal_id: str
    objective_id: str
    step: str
    admission: AdmissionDecision
    status: ProposalStatus


class ChiefOfStaff:
    """Build and gate deterministic delegation proposals."""

    def __init__(self, admission: AdmissionService) -> None:
        self._admission = admission

    def propose(
        self,
        objective: Objective,
        *,
        capability: str,
        provider: str,
        model: str,
        remote: bool = False,
        remote_approval: bool = False,
    ) -> tuple[DelegationProposal, ...]:
        proposals = []
        for number, step in enumerate(objective.steps, start=1):
            request = AdmissionRequest(
                request_id=f"{objective.objective_id}:step-{number}",
                workspace_id=objective.workspace_id,
                capability=capability,
                provider=provider,
                model=model,
                input_text=step,
                remote=remote,
                remote_approval=remote_approval,
            )
            decision = self._admission.admit(request)
            proposals.append(
                DelegationProposal(
                    proposal_id=f"proposal-{objective.objective_id}-{number}",
                    objective_id=objective.objective_id,
                    step=step,
                    admission=decision,
                    status=(
                        ProposalStatus.ADMITTED
                        if decision.status.value == "approved"
                        else ProposalStatus.DENIED
                    ),
                )
            )
        return tuple(proposals)
