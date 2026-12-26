import tempfile
import unittest
from pathlib import Path

from core.isolation.policy import ExecutionRequest, IsolationDecision, IsolationPolicy


class IsolationPolicyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        (self.root / "work").mkdir()
        self.policy = IsolationPolicy(allowed_executables={"python3"})

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def request(self, **changes: object) -> ExecutionRequest:
        values = {
            "executable": "python3",
            "arguments": ("-m", "unittest"),
            "working_directory": self.root / "work",
            "workspace_root": self.root,
        }
        values.update(changes)
        return ExecutionRequest(**values)

    def test_allows_bounded_local_request_inside_workspace(self) -> None:
        result = self.policy.evaluate(self.request())
        self.assertEqual(result.decision, IsolationDecision.ALLOWED)

    def test_denies_network_shell_and_unapproved_executable(self) -> None:
        result = self.policy.evaluate(
            self.request(executable="sh", arguments=("-c", "echo unsafe"), allow_network=True)
        )
        self.assertEqual(result.decision, IsolationDecision.DENIED)
        self.assertIn("executable_not_allowed", result.reasons)
        self.assertIn("shell_invocation_not_allowed", result.reasons)
        self.assertIn("network_not_allowed", result.reasons)

    def test_denies_cwd_outside_workspace_and_oversized_output(self) -> None:
        result = self.policy.evaluate(
            self.request(working_directory=self.root, max_output_bytes=65_537)
        )
        self.assertEqual(result.decision, IsolationDecision.DENIED)
        self.assertIn("output_limit_exceeded", result.reasons)


if __name__ == "__main__":
    unittest.main()
