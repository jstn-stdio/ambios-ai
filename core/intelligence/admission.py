"""Deterministic admission boundary for managed intelligence requests.

This module decides whether a request may proceed to a provider. It does not
call models, execute tools, or grant provider permissions.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import StrEnum
from pathlib import Path
from typing import Iterable


class AdmissionStatus(StrEnum):
    APPROVED = "approved"
    DENIED = "denied"


@dataclass(frozen=True, slots=True)
class AdmissionRequest:
    request_id: str
    workspace_id: str
    capability: str
    provider: str
    model: str
    input_text: str
    remote: bool = False
    remote_approval: bool = False
    cancelled: bool = False


@dataclass(frozen=True, slots=True)
class AdmissionDecision:
    request_id: str
    status: AdmissionStatus
    reason: str
    receipt_id: str
    created_at: str


class AdmissionReceiptStore:
    """Append-only local receipt store for admission decisions."""

    def __init__(self, database: str | Path = ":memory:") -> None:
        self._connection = sqlite3.connect(str(database))
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS intelligence_admission_receipts (
                receipt_id TEXT PRIMARY KEY,
                request_id TEXT NOT NULL UNIQUE,
                workspace_id TEXT NOT NULL,
                capability TEXT NOT NULL,
                provider TEXT NOT NULL,
                model TEXT NOT NULL,
                request_digest TEXT NOT NULL,
                status TEXT NOT NULL CHECK (status IN ('approved', 'denied')),
                reason TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        self._connection.commit()

    def append(self, request: AdmissionRequest, status: AdmissionStatus, reason: str) -> str:
        created_at = datetime.now(timezone.utc).isoformat()
        request_digest = hashlib.sha256(
            json.dumps(asdict(request), sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        receipt_id = hashlib.sha256(
            f"{request.request_id}:{request_digest}:{created_at}".encode()
        ).hexdigest()
        self._connection.execute(
            """
            INSERT INTO intelligence_admission_receipts
                (receipt_id, request_id, workspace_id, capability, provider, model,
                 request_digest, status, reason, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                receipt_id,
                request.request_id,
                request.workspace_id,
                request.capability,
                request.provider,
                request.model,
                request_digest,
                status.value,
                reason,
                created_at,
            ),
        )
        self._connection.commit()
        return receipt_id

    def count(self) -> int:
        return int(self._connection.execute("SELECT COUNT(*) FROM intelligence_admission_receipts").fetchone()[0])

    def close(self) -> None:
        self._connection.close()


class AdmissionService:
    """Evaluate requests against a bounded, explicit admission contract."""

    def __init__(
        self,
        receipts: AdmissionReceiptStore,
        *,
        capabilities: Iterable[str],
        providers: Iterable[str],
        max_input_chars: int = 32_000,
    ) -> None:
        if max_input_chars < 1:
            raise ValueError("max_input_chars must be positive")
        self._receipts = receipts
        self._capabilities = frozenset(capabilities)
        self._providers = frozenset(providers)
        self._max_input_chars = max_input_chars

    def admit(self, request: AdmissionRequest) -> AdmissionDecision:
        reason = self._denial_reason(request)
        status = AdmissionStatus.DENIED if reason else AdmissionStatus.APPROVED
        receipt_id = self._receipts.append(request, status, reason or "admitted")
        return AdmissionDecision(
            request_id=request.request_id,
            status=status,
            reason=reason or "admitted",
            receipt_id=receipt_id,
            created_at=datetime.now(timezone.utc).isoformat(),
        )

    def _denial_reason(self, request: AdmissionRequest) -> str | None:
        fields = {
            "request_id": request.request_id,
            "workspace_id": request.workspace_id,
            "capability": request.capability,
            "provider": request.provider,
            "model": request.model,
        }
        for name, value in fields.items():
            if not value or not value.strip():
                return f"missing_{name}"
        if len(request.input_text) > self._max_input_chars:
            return "input_too_large"
        if request.capability not in self._capabilities:
            return "capability_not_registered"
        if request.provider not in self._providers:
            return "provider_not_registered"
        if request.cancelled:
            return "request_cancelled"
        if request.remote and not request.remote_approval:
            return "remote_approval_required"
        return None
