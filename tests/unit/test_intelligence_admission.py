import unittest

from core.intelligence.admission import (
    AdmissionReceiptStore,
    AdmissionRequest,
    AdmissionService,
    AdmissionStatus,
)


class AdmissionServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.store = AdmissionReceiptStore()
        self.service = AdmissionService(
            self.store,
            capabilities={"analysis"},
            providers={"local"},
            max_input_chars=20,
        )

    def tearDown(self) -> None:
        self.store.close()

    def request(self, **changes: object) -> AdmissionRequest:
        values = {
            "request_id": "req-001",
            "workspace_id": "workspace-001",
            "capability": "analysis",
            "provider": "local",
            "model": "test-model",
            "input_text": "inspect this",
        }
        values.update(changes)
        return AdmissionRequest(**values)

    def test_admits_registered_local_request_and_records_receipt(self) -> None:
        decision = self.service.admit(self.request())
        self.assertEqual(decision.status, AdmissionStatus.APPROVED)
        self.assertEqual(decision.reason, "admitted")
        self.assertEqual(self.store.count(), 1)

    def test_denies_unregistered_capability(self) -> None:
        decision = self.service.admit(self.request(capability="shell"))
        self.assertEqual(decision.status, AdmissionStatus.DENIED)
        self.assertEqual(decision.reason, "capability_not_registered")

    def test_requires_explicit_approval_for_remote_request(self) -> None:
        decision = self.service.admit(self.request(provider="remote", remote=True))
        self.assertEqual(decision.status, AdmissionStatus.DENIED)
        self.assertEqual(decision.reason, "provider_not_registered")

    def test_allows_registered_remote_request_only_with_approval(self) -> None:
        service = AdmissionService(
            self.store,
            capabilities={"analysis"},
            providers={"remote"},
        )
        denied = service.admit(self.request(provider="remote", remote=True))
        approved = service.admit(
            self.request(request_id="req-002", provider="remote", remote=True, remote_approval=True)
        )
        self.assertEqual(denied.reason, "remote_approval_required")
        self.assertEqual(approved.status, AdmissionStatus.APPROVED)

    def test_denies_cancelled_and_oversized_requests(self) -> None:
        self.assertEqual(self.service.admit(self.request(cancelled=True)).reason, "request_cancelled")
        self.assertEqual(
            self.service.admit(self.request(request_id="req-002", input_text="x" * 21)).reason,
            "input_too_large",
        )

    def test_rejects_missing_identity(self) -> None:
        decision = self.service.admit(self.request(workspace_id=""))
        self.assertEqual(decision.reason, "missing_workspace_id")


if __name__ == "__main__":
    unittest.main()
