"""Admission policy for restricted execution (R067).

This module validates execution requests but deliberately does not spawn a
process. A future supervisor must enforce the returned policy at the OS layer.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path


class IsolationDecision(StrEnum):
    ALLOWED = "allowed"
    DENIED = "denied"


@dataclass(frozen=True, slots=True)
class ExecutionRequest:
    executable: str
    arguments: tuple[str, ...]
    working_directory: Path
    workspace_root: Path
    allow_network: bool = False
    max_output_bytes: int = 65_536


@dataclass(frozen=True, slots=True)
class IsolationResult:
    decision: IsolationDecision
    reasons: tuple[str, ...]


class IsolationPolicy:
    def __init__(self, *, allowed_executables: set[str], max_output_bytes: int = 65_536) -> None:
        if max_output_bytes <= 0:
            raise ValueError("max_output_bytes must be positive")
        self._allowed = frozenset(allowed_executables)
        self._max_output_bytes = max_output_bytes

    def evaluate(self, request: ExecutionRequest) -> IsolationResult:
        reasons = []
        if request.executable not in self._allowed:
            reasons.append("executable_not_allowed")
        if not request.executable or "/" in request.executable or "\\" in request.executable:
            reasons.append("executable_must_be_bare_name")
        if any(argument.startswith("--shell") or argument in {"-c", "--command"} for argument in request.arguments):
            reasons.append("shell_invocation_not_allowed")
        try:
            root = request.workspace_root.resolve(strict=True)
            cwd = request.working_directory.resolve(strict=True)
            cwd.relative_to(root)
        except (FileNotFoundError, ValueError):
            reasons.append("working_directory_outside_workspace")
        if request.allow_network:
            reasons.append("network_not_allowed")
        if request.max_output_bytes <= 0 or request.max_output_bytes > self._max_output_bytes:
            reasons.append("output_limit_exceeded")
        if reasons:
            return IsolationResult(IsolationDecision.DENIED, tuple(reasons))
        return IsolationResult(IsolationDecision.ALLOWED, ("request_passed_policy",))
