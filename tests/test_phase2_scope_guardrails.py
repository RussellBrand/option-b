import tempfile
import unittest
from pathlib import Path

from option_b.service import OptionBService


class Phase2ScopeGuardrailsTests(unittest.TestCase):
    def test_requirements_architecture_and_guardrails_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            service = OptionBService(Path(tmp_dir))
            workspace = service.create_workspace(
                name="Phase Two Demo",
                roles=["reviewer-admin", "founder-builder"],
            )
            service.capture_intake(
                workspace["id"],
                {
                    "problem": "Founders need structure.",
                    "target_user": "Founders",
                    "desired_outcome": "Approved scope",
                    "constraints": ["service-led"],
                },
            )
            service.generate_prd(workspace["id"])
            service.approve_prd(workspace["id"], reviewer="qa@example.com")

            requirement = service.add_requirement(
                workspace["id"],
                title="Create stable requirements",
                summary="Requirements must have stable IDs.",
            )
            self.assertEqual(requirement["id"], "REQ-001")

            criterion = service.add_acceptance_criterion(
                workspace["id"],
                requirement_id="REQ-001",
                statement="Requirements can be linked to acceptance criteria.",
                critical=True,
            )
            self.assertEqual(criterion["id"], "AC-001")
            self.assertTrue(criterion["critical"])

            decision = service.record_architecture_decision(
                workspace["id"],
                summary="Use Python CLI",
                rationale="Fastest path from empty repo",
                tradeoffs=["No browser UI yet"],
            )
            self.assertEqual(decision["id"], "ADR-001")

            guardrails = service.generate_guardrails_pack(workspace["id"])
            self.assertIn("Definition of done", guardrails)
            self.assertIn("REQ-001", guardrails)


if __name__ == "__main__":
    unittest.main()
