import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class AcceptancePhase03Tests(unittest.TestCase):
    def test_phase03_validation_cli_flow(self) -> None:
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
                    "Phase Three Demo",
                    "--roles",
                    "reviewer-admin",
                    "founder-builder",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            workspace = json.loads(create.stdout)

            setup_commands = [
                [
                    "capture-intake",
                    "--workspace-id",
                    workspace["id"],
                    "--problem",
                    "Need validation workflow",
                    "--target-user",
                    "Founders",
                    "--desired-outcome",
                    "Validated critical flow",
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
                    "Critical flow review",
                    "--summary",
                    "Need review evidence",
                ],
            ]

            for command in setup_commands:
                subprocess.run(
                    ["python3", "-m", "option_b.cli", "--root", str(root), *command],
                    check=True,
                    capture_output=True,
                    text=True,
                )

            criterion = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "add-acceptance-criterion",
                    "--workspace-id",
                    workspace["id"],
                    "--requirement-id",
                    "REQ-001",
                    "--statement",
                    "Critical flow has evidence",
                    "--critical",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            criterion_data = json.loads(criterion.stdout)

            subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "add-change-log-entry",
                    "--workspace-id",
                    workspace["id"],
                    "--summary",
                    "Adjusted review wording",
                    "--reason",
                    "clarity",
                    "--impacted-id",
                    "REQ-001",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "add-validation-finding",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    criterion_data["id"],
                    "--status",
                    "pass",
                    "--notes",
                    "Reviewed by QA",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "add-evidence-item",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    criterion_data["id"],
                    "--evidence-type",
                    "manual-test",
                    "--reference",
                    "docs/evidence/manual-check.md",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            signoff = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "sign-off-critical-flow",
                    "--workspace-id",
                    workspace["id"],
                    "--criterion-id",
                    criterion_data["id"],
                    "--reviewer",
                    "qa@example.com",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            signoff_data = json.loads(signoff.stdout)
            self.assertEqual(signoff_data["status"], "approved")


if __name__ == "__main__":
    unittest.main()
