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

    def add_requirement(self, workspace_id: str, title: str, summary: str) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        requirements = self._read_collection(workspace_dir / "requirements.json")
        item = {
            "id": f"REQ-{len(requirements) + 1:03d}",
            "title": title,
            "summary": summary,
        }
        requirements.append(item)
        self._write_json(workspace_dir / "requirements.json", {"items": requirements})
        return item

    def add_acceptance_criterion(
        self,
        workspace_id: str,
        requirement_id: str,
        statement: str,
        critical: bool,
    ) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        criteria = self._read_collection(workspace_dir / "acceptance-criteria.json")
        item = {
            "id": f"AC-{len(criteria) + 1:03d}",
            "requirement_id": requirement_id,
            "statement": statement,
            "critical": critical,
        }
        criteria.append(item)
        self._write_json(workspace_dir / "acceptance-criteria.json", {"items": criteria})
        return item

    def record_architecture_decision(
        self,
        workspace_id: str,
        summary: str,
        rationale: str,
        tradeoffs: list[str],
    ) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        decisions = self._read_collection(workspace_dir / "architecture-decisions.json")
        item = {
            "id": f"ADR-{len(decisions) + 1:03d}",
            "summary": summary,
            "rationale": rationale,
            "tradeoffs": tradeoffs,
        }
        decisions.append(item)
        self._write_json(workspace_dir / "architecture-decisions.json", {"items": decisions})
        return item

    def generate_guardrails_pack(self, workspace_id: str) -> str:
        workspace_dir = self._workspace_dir(workspace_id)
        requirements = self._read_collection(workspace_dir / "requirements.json")
        criteria = self._read_collection(workspace_dir / "acceptance-criteria.json")
        decision = self._read_collection(workspace_dir / "architecture-decisions.json")
        lines = [
            "# Guardrails Pack",
            "",
            "## Coding conventions",
            "- keep implementation aligned to approved PRD scope",
            "- record material changes before review",
            "",
            "## Definition of done",
            "- approved PRD exists",
            "- requirement IDs exist for delivered scope",
            "- acceptance criteria exist for critical flows",
            "",
            "## Requirements",
        ]
        lines.extend([f"- {item['id']}: {item['title']}" for item in requirements])
        lines.append("")
        lines.append("## Acceptance Criteria")
        lines.extend([f"- {item['id']} -> {item['requirement_id']}: {item['statement']}" for item in criteria])
        lines.append("")
        lines.append("## Architecture Direction")
        lines.extend([f"- {item['id']}: {item['summary']}" for item in decision])
        content = "\n".join(lines) + "\n"
        (workspace_dir / "guardrails.md").write_text(content, encoding="utf-8")
        return content

    def add_change_log_entry(
        self,
        workspace_id: str,
        summary: str,
        reason: str,
        impacted_ids: list[str],
        material: bool,
    ) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        entries = self._read_collection(workspace_dir / "change-log.json")
        item = {
            "id": f"CHG-{len(entries) + 1:03d}",
            "summary": summary,
            "reason": reason,
            "impacted_ids": impacted_ids,
            "material": material,
        }
        entries.append(item)
        self._write_json(workspace_dir / "change-log.json", {"items": entries})
        return item

    def add_validation_finding(
        self,
        workspace_id: str,
        criterion_id: str,
        status: str,
        notes: str,
    ) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        findings = self._read_collection(workspace_dir / "validation-findings.json")
        item = {
            "id": f"FND-{len(findings) + 1:03d}",
            "criterion_id": criterion_id,
            "status": status,
            "notes": notes,
        }
        findings.append(item)
        self._write_json(workspace_dir / "validation-findings.json", {"items": findings})
        return item

    def add_evidence_item(
        self,
        workspace_id: str,
        criterion_id: str,
        evidence_type: str,
        reference: str,
    ) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        evidence = self._read_collection(workspace_dir / "evidence.json")
        item = {
            "id": f"EVD-{len(evidence) + 1:03d}",
            "criterion_id": criterion_id,
            "evidence_type": evidence_type,
            "reference": reference,
        }
        evidence.append(item)
        self._write_json(workspace_dir / "evidence.json", {"items": evidence})
        return item

    def sign_off_critical_flow(self, workspace_id: str, criterion_id: str, reviewer: str) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        signoffs = self._read_collection(workspace_dir / "critical-flow-signoffs.json")
        item = {
            "id": f"SIG-{len(signoffs) + 1:03d}",
            "criterion_id": criterion_id,
            "reviewer": reviewer,
            "status": "approved",
        }
        signoffs.append(item)
        self._write_json(workspace_dir / "critical-flow-signoffs.json", {"items": signoffs})
        return item

    def build_traceability_links(self, workspace_id: str) -> list[dict]:
        workspace_dir = self._workspace_dir(workspace_id)
        requirements = self._read_collection(workspace_dir / "requirements.json")
        criteria = self._read_collection(workspace_dir / "acceptance-criteria.json")
        findings = self._read_collection(workspace_dir / "validation-findings.json")
        evidence = self._read_collection(workspace_dir / "evidence.json")
        links = []
        for requirement in requirements:
            for criterion in [c for c in criteria if c["requirement_id"] == requirement["id"]]:
                links.append(
                    {
                        "requirement_id": requirement["id"],
                        "criterion_id": criterion["id"],
                        "finding_ids": [f["id"] for f in findings if f["criterion_id"] == criterion["id"]],
                        "evidence_ids": [e["id"] for e in evidence if e["criterion_id"] == criterion["id"]],
                    }
                )
        self._write_json(workspace_dir / "traceability-links.json", {"items": links})
        return links

    def export_defensibility_packet(self, workspace_id: str) -> Path:
        workspace_dir = self._workspace_dir(workspace_id)
        export_dir = workspace_dir / "exports"
        export_dir.mkdir(parents=True, exist_ok=True)
        traceability = self.build_traceability_links(workspace_id)
        lines = ["# Defensibility Packet", "", "## Traceability"]
        for item in traceability:
            lines.append(
                f"- {item['requirement_id']} -> {item['criterion_id']} | findings: {', '.join(item['finding_ids'])} | evidence: {', '.join(item['evidence_ids'])}"
            )
        export_path = export_dir / "defensibility-packet.md"
        export_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return export_path

    def issue_certificate(self, workspace_id: str, reviewer: str, version: str) -> dict:
        workspace_dir = self._workspace_dir(workspace_id)
        criteria = self._read_collection(workspace_dir / "acceptance-criteria.json")
        evidence = self._read_collection(workspace_dir / "evidence.json")
        signoffs = self._read_collection(workspace_dir / "critical-flow-signoffs.json")
        for criterion in [item for item in criteria if item["critical"]]:
            if not any(item["criterion_id"] == criterion["id"] for item in evidence):
                raise ValueError(f"Missing evidence for critical criterion {criterion['id']}")
            if not any(item["criterion_id"] == criterion["id"] for item in signoffs):
                raise ValueError(f"Missing sign-off for critical criterion {criterion['id']}")
        certificates = self._read_collection(workspace_dir / "certificates.json")
        item = {
            "id": f"CERT-{len(certificates) + 1:03d}",
            "reviewer": reviewer,
            "version": version,
            "status": "issued",
            "expires_at": _date_plus_days(30),
            "exclusions": [
                "not bug free",
                "not secure against all threats",
                "not guaranteed scalable",
                "not investment advice",
            ],
        }
        certificates.append(item)
        self._write_json(workspace_dir / "certificates.json", {"items": certificates})
        return item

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

    def _read_collection(self, path: Path) -> list[dict]:
        if not path.exists():
            return []
        return self._read_json(path)["items"]


def _slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def _timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def _date_plus_days(days: int) -> str:
    return datetime.now(UTC).date().fromordinal(datetime.now(UTC).date().toordinal() + days).isoformat()
