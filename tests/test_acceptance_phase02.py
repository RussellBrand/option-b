import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class AcceptancePhase02Tests(unittest.TestCase):
    def test_phase02_scope_and_guardrails_cli_flow(self) -> None:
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
                    "Phase Two Demo",
                    "--roles",
                    "reviewer-admin",
                    "founder-builder",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            workspace = json.loads(create.stdout)

            subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "capture-intake",
                    "--workspace-id",
                    workspace["id"],
                    "--problem",
                    "Need scope before code",
                    "--target-user",
                    "Founders",
                    "--desired-outcome",
                    "Approved scope",
                    "--constraint",
                    "service-led",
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
                    "generate-prd",
                    "--workspace-id",
                    workspace["id"],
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
                    "approve-prd",
                    "--workspace-id",
                    workspace["id"],
                    "--reviewer",
                    "reviewer@example.com",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            requirement = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "add-requirement",
                    "--workspace-id",
                    workspace["id"],
                    "--title",
                    "Stable requirements",
                    "--summary",
                    "Keep IDs stable",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            requirement_data = json.loads(requirement.stdout)

            subprocess.run(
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
                    requirement_data["id"],
                    "--statement",
                    "Requirements link to acceptance criteria",
                    "--critical",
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
                    "record-architecture-decision",
                    "--workspace-id",
                    workspace["id"],
                    "--summary",
                    "Use Python CLI",
                    "--rationale",
                    "Smallest practical implementation",
                    "--tradeoff",
                    "No browser UI yet",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            guardrails = subprocess.run(
                [
                    "python3",
                    "-m",
                    "option_b.cli",
                    "--root",
                    str(root),
                    "generate-guardrails",
                    "--workspace-id",
                    workspace["id"],
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Stable requirements", guardrails.stdout)
            self.assertIn("Definition of done", guardrails.stdout)


if __name__ == "__main__":
    unittest.main()
