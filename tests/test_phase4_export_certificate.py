import tempfile
import unittest
from pathlib import Path

from option_b.service import OptionBService


class Phase4ExportCertificateTests(unittest.TestCase):
    def test_traceability_export_and_certificate_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            service = OptionBService(Path(tmp_dir))
            workspace = service.create_workspace(
                name="Phase Four Demo",
                roles=["reviewer-admin", "founder-builder"],
            )
            service.capture_intake(
                workspace["id"],
                {
                    "problem": "Need defensibility outputs.",
                    "target_user": "Founders",
                    "desired_outcome": "Export and certificate",
                    "constraints": ["service-led"],
                },
            )
            service.generate_prd(workspace["id"])
            service.approve_prd(workspace["id"], reviewer="qa@example.com")
            requirement = service.add_requirement(
                workspace["id"],
                title="Certificate threshold",
                summary="Critical flows need linked evidence.",
            )
            criterion = service.add_acceptance_criterion(
                workspace["id"],
                requirement_id=requirement["id"],
                statement="Critical flow has evidence and sign-off.",
                critical=True,
            )
            service.add_validation_finding(
                workspace["id"],
                criterion_id=criterion["id"],
                status="pass",
                notes="Reviewed by QA",
            )
            service.add_evidence_item(
                workspace["id"],
                criterion_id=criterion["id"],
                evidence_type="manual-test",
                reference="docs/evidence/manual-check.md",
            )
            service.sign_off_critical_flow(
                workspace["id"],
                criterion_id=criterion["id"],
                reviewer="qa@example.com",
            )

            trace = service.build_traceability_links(workspace["id"])
            self.assertEqual(trace[0]["requirement_id"], requirement["id"])

            export_path = service.export_defensibility_packet(workspace["id"])
            self.assertTrue(export_path.exists())

            certificate = service.issue_certificate(
                workspace["id"],
                reviewer="qa@example.com",
                version="v0.4.0",
            )
            self.assertEqual(certificate["status"], "issued")
            self.assertEqual(certificate["version"], "v0.4.0")


if __name__ == "__main__":
    unittest.main()
