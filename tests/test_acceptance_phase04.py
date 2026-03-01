import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class AcceptancePhase04Tests(unittest.TestCase):
    def test_phase04_export_and_certificate_cli_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            create = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "create-workspace",
                    "--name",
                    "Phase Four Demo",
                    "--roles",
                    "reviewer-admin",
                    "founder-builder",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            workspace = json.loads(create.stdout)

            commands = [
                [
                    "capture-intake",
                    "--workspace-id",
                    workspace["id"],
                    "--problem",
                    "Need export and certificate",
                    "--target-user",
                    "Founders",
                    "--desired-outcome",
                    "Defensibility packet",
                    "--constraint",
                    "service-led",
                ],
                ["generate-prd", "--workspace-id", workspace["id"]],
                ["approve-prd", "--workspace-id", workspace["id"], "--reviewer", "qa@example.com"],
                [
                    "add-requirement",
                    "--workspace-id",
                    workspace["id"],
                    "--title",
                    "Certificate threshold",
                    "--summary",
                    "Critical flows need evidence",
                ],
                [
                    "add-acceptance-criterion",
                    "--workspace-id",
                    workspace["id"],
                    "--requirement-id",
                    "REQ-001",
                    "--statement",
                    "Critical flow has evidence and sign-off",
                    "--critical",
                ],
                [
                    "add-validation-finding",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    "AC-001",
                    "--status",
                    "pass",
                    "--notes",
                    "Reviewed by QA",
                ],
                [
                    "add-evidence-item",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    "AC-001",
                    "--evidence-type",
                    "manual-test",
                    "--reference",
                    "docs/evidence/manual-check.md",
                ],
                [
                    "sign-off-critical-flow",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    "AC-001",
                    "--reviewer",
                    "qa@example.com",
                ],
            ]

            for command in commands:
                subprocess.run(
                    ["python3", "-m", "option_b.cli", "--root", str(root), *command],
                    check=True,
                    capture_output=True,
                    text=True,
                )

            trace = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "build-traceability-links",
                    "--workspace-id",
                    workspace["id"],
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("REQ-001", trace.stdout)

            export = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "export-defensibility-packet",
                    "--workspace-id",
                    workspace["id"],
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertTrue(Path(export.stdout.strip()).exists())

            certificate = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "issue-certificate",
                    "--workspace-id",
                    workspace["id"],
                    "--reviewer",
                    "qa@example.com",
                    "--version",
                    "v0.4.0",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("\"status\": \"issued\"", certificate.stdout)


if __name__ == "__main__":
    unittest.main()
