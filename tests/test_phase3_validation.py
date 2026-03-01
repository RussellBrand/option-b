import tempfile
import unittest
from pathlib import Path

from option_b.service import OptionBService


class Phase3ValidationTests(unittest.TestCase):
    def test_change_log_evidence_and_signoff_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            service = OptionBService(Path(tmp_dir))
            workspace = service.create_workspace(
                name="Phase Three Demo",
                roles=["reviewer-admin", "founder-builder"],
            )
            service.capture_intake(
                workspace["id"],
                {
                    "problem": "Need review workflow.",
                    "target_user": "Founders",
                    "desired_outcome": "Validated build",
                    "constraints": ["service-led"],
                },
            )
            service.generate_prd(workspace["id"])
            service.approve_prd(workspace["id"], reviewer="qa@example.com")
            requirement = service.add_requirement(
                workspace["id"],
                title="Critical flow review",
                summary="Critical flows need sign-off.",
            )
            criterion = service.add_acceptance_criterion(
                workspace["id"],
                requirement_id=requirement["id"],
                statement="Critical flows have evidence.",
                critical=True,
            )

            entry = service.add_change_log_entry(
                workspace["id"],
                summary="Builder changed the onboarding copy",
                reason="Improve clarity",
                impacted_ids=[requirement["id"]],
                material=False,
            )
            self.assertEqual(entry["id"], "CHG-001")

            finding = service.add_validation_finding(
                workspace["id"],
                criterion_id=criterion["id"],
                status="pass",
                notes="Reviewed by QA",
            )
            self.assertEqual(finding["id"], "FND-001")

            evidence = service.add_evidence_item(
                workspace["id"],
                criterion_id=criterion["id"],
                evidence_type="manual-test",
                reference="docs/evidence/manual-check.md",
            )
            self.assertEqual(evidence["id"], "EVD-001")

            signoff = service.sign_off_critical_flow(
                workspace["id"],
                criterion_id=criterion["id"],
                reviewer="qa@example.com",
            )
            self.assertEqual(signoff["status"], "approved")
            self.assertEqual(signoff["criterion_id"], criterion["id"])


if __name__ == "__main__":
    unittest.main()
