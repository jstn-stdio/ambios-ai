import unittest

from core.intelligence.admission import AdmissionReceiptStore, AdmissionService
from core.workforce.chief_of_staff import ChiefOfStaff, Objective, ProposalStatus


class ChiefOfStaffTests(unittest.TestCase):
    def setUp(self) -> None:
        self.store = AdmissionReceiptStore()
        self.admission = AdmissionService(
            self.store,
            capabilities={"research"},
            providers={"local", "remote"},
        )
        self.chief = ChiefOfStaff(self.admission)

    def tearDown(self) -> None:
        self.store.close()

    def objective(self) -> Objective:
        return Objective.from_steps(
            "Prepare a source-grounded report",
            workspace_id="workspace-001",
            requester_id="human-001",
            steps=("collect sources", "draft report"),
            objective_id="obj-001",
        )

    def test_creates_one_admitted_proposal_per_step(self) -> None:
        proposals = self.chief.propose(
            self.objective(), capability="research", provider="local", model="local-test"
        )
        self.assertEqual(len(proposals), 2)
        self.assertTrue(all(item.status is ProposalStatus.ADMITTED for item in proposals))
        self.assertEqual(self.store.count(), 2)

    def test_remote_proposals_require_explicit_approval(self) -> None:
        proposals = self.chief.propose(
            self.objective(),
            capability="research",
            provider="remote",
            model="remote-test",
            remote=True,
        )
        self.assertTrue(all(item.status is ProposalStatus.DENIED for item in proposals))
        self.assertTrue(all(item.admission.reason == "remote_approval_required" for item in proposals))

    def test_empty_objective_is_rejected_before_planning(self) -> None:
        with self.assertRaises(ValueError):
            Objective.from_steps(
                " ",
                workspace_id="workspace-001",
                requester_id="human-001",
                steps=("draft",),
            )


if __name__ == "__main__":
    unittest.main()
