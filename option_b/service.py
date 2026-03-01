import json
import re
from datetime import UTC, datetime
from pathlib import Path


class OptionBService:
    def __init__(self, root: Path) -> None:
        self.root = Path(root)
        self.workspace_root = self.root / "workspaces"
        self.workspace_root.mkdir(parents=True, exist_ok=True)

    def create_workspace(self, name: str, roles: list[str]) -> dict:
        slug = _slugify(name)
        workspace_id = slug or "workspace"
        workspace_dir = self.workspace_root / workspace_id
        workspace_dir.mkdir(parents=True, exist_ok=True)
        data = {
            "id": workspace_id,
            "name": name,
            "roles": roles,
            "status": "workspace-created",
            "created_at": _timestamp(),
            "approved_by": None,
        }
        self._write_json(workspace_dir / "workspace.json", data)
        return data

    def capture_intake(self, workspace_id: str, intake: dict) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        self._write_json(workspace_dir / "intake.json", intake)
        workspace = self._read_json(workspace_dir / "workspace.json")
        workspace["status"] = "intake-captured"
        self._write_json(workspace_dir / "workspace.json", workspace)
        return intake

    def generate_prd(self, workspace_id: str) -> str:
        workspace_dir = self._workspace_dir(workspace_id)
        workspace = self._read_json(workspace_dir / "workspace.json")
        intake = self._read_json(workspace_dir / "intake.json")
        prd = "\n".join(
            [
                f"# PRD: {workspace['name']}",
                "",
                "## Problem",
                intake.get("problem", ""),
                "",
                "## Target User",
                intake.get("target_user", ""),
                "",
                "## Desired Outcome",
                intake.get("desired_outcome", ""),
                "",
                "## Constraints",
                *[f"- {item}" for item in intake.get("constraints", [])],
                "",
            ]
        )
        (workspace_dir / "prd.md").write_text(prd, encoding="utf-8")
        workspace["status"] = "prd-generated"
        self._write_json(workspace_dir / "workspace.json", workspace)
        return prd

    def approve_prd(self, workspace_id: str, reviewer: str) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        workspace = self._read_json(workspace_dir / "workspace.json")
        if not (workspace_dir / "prd.md").exists():
            raise FileNotFoundError("PRD must exist before approval.")
        workspace["status"] = "prd-approved"
        workspace["approved_by"] = reviewer
        workspace["approved_at"] = _timestamp()
        self._write_json(workspace_dir / "workspace.json", workspace)
        return workspace

    def _workspace_dir(self, workspace_id: str) -> Path:
        workspace_dir = self.workspace_root / workspace_id
        workspace_dir.mkdir(parents=True, exist_ok=True)
        return workspace_dir

    @staticmethod
    def _write_json(path: Path, data: dict) -> None:
        path.write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")

    @staticmethod
    def _read_json(path: Path) -> dict:
        return json.loads(path.read_text(encoding="utf-8"))


def _slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def _timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()
