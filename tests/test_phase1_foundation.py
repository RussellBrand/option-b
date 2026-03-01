import tempfile
import unittest
from pathlib import Path

from option_b.service import OptionBService


class Phase1FoundationTests(unittest.TestCase):
    def test_workspace_intake_prd_and_approval_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            service = OptionBService(Path(tmp_dir))
            workspace = service.create_workspace(
                name="Acme Founder",
                roles=["reviewer-admin", "founder-builder"],
            )

            self.assertEqual(workspace["status"], "workspace-created")
            self.assertEqual(workspace["roles"], ["reviewer-admin", "founder-builder"])

            intake = service.capture_intake(
                workspace["id"],
                {
                    "problem": "Founders start coding before the product is defined.",
                    "target_user": "Accelerator-backed founders",
                    "desired_outcome": "A human-validated product plan",
                    "constraints": ["Service-led MVP"],
                },
            )
            self.assertEqual(intake["target_user"], "Accelerator-backed founders")

            prd = service.generate_prd(workspace["id"])
            self.assertIn("Acme Founder", prd)
            self.assertIn("Accelerator-backed founders", prd)

            approved = service.approve_prd(workspace["id"], reviewer="qa@example.com")
            self.assertEqual(approved["status"], "prd-approved")
            self.assertEqual(approved["approved_by"], "qa@example.com")


if __name__ == "__main__":
    unittest.main()
