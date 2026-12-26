import unittest

from core.lifecycle.alpha import AlphaDecision, PrivateAlphaGate


class PrivateAlphaGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.gate = PrivateAlphaGate()

    def test_holds_when_required_release_is_missing(self) -> None:
        assessment = self.gate.assess(implemented_releases=("R062", "R063"))
        self.assertEqual(assessment.decision, AlphaDecision.HOLD)
        self.assertIn("R064", assessment.missing_releases)

    def test_holds_when_external_evidence_is_incomplete(self) -> None:
        releases = ("R062", "R063", "R064", "R065", "R066", "R067", "R068", "R069")
        assessment = self.gate.assess(implemented_releases=releases)
        self.assertEqual(assessment.decision, AlphaDecision.HOLD)
        self.assertIn("external_evidence_incomplete", assessment.blockers)

    def test_ready_requires_complete_releases_and_evidence(self) -> None:
        releases = ("R062", "R063", "R064", "R065", "R066", "R067", "R068", "R069")
        assessment = self.gate.assess(
            implemented_releases=releases,
            external_evidence_complete=True,
        )
        self.assertEqual(assessment.decision, AlphaDecision.READY)
        self.assertEqual(assessment.blockers, ())


if __name__ == "__main__":
    unittest.main()
