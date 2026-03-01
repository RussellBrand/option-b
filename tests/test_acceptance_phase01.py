import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class AcceptancePhase01Tests(unittest.TestCase):
    def test_phase01_foundation_cli_flow(self) -> None:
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
                    "Phase One Demo",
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
                    "Founders build before definition",
                    "--target-user",
                    "Founders",
                    "--desired-outcome",
                    "A reliable PRD",
                    "--constraint",
                    "service-led",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            prd = subprocess.run(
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
            self.assertIn("A reliable PRD", prd.stdout)

            approved = subprocess.run(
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
            result = json.loads(approved.stdout)
            self.assertEqual(result["status"], "prd-approved")


if __name__ == "__main__":
    unittest.main()
