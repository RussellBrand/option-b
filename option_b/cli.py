import argparse
import json
from pathlib import Path

from option_b.service import OptionBService


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="option-b")
    parser.add_argument("--root", default="var/data")
    subparsers = parser.add_subparsers(dest="command", required=True)

    create = subparsers.add_parser("create-workspace")
    create.add_argument("--name", required=True)
    create.add_argument("--roles", nargs="+", required=True)

    intake = subparsers.add_parser("capture-intake")
    intake.add_argument("--workspace-id", required=True)
    intake.add_argument("--problem", required=True)
    intake.add_argument("--target-user", required=True)
    intake.add_argument("--desired-outcome", required=True)
    intake.add_argument("--constraint", action="append", default=[])

    prd = subparsers.add_parser("generate-prd")
    prd.add_argument("--workspace-id", required=True)

    approve = subparsers.add_parser("approve-prd")
    approve.add_argument("--workspace-id", required=True)
    approve.add_argument("--reviewer", required=True)

    requirement = subparsers.add_parser("add-requirement")
    requirement.add_argument("--workspace-id", required=True)
    requirement.add_argument("--title", required=True)
    requirement.add_argument("--summary", required=True)

    criterion = subparsers.add_parser("add-acceptance-criterion")
    criterion.add_argument("--workspace-id", required=True)
    criterion.add_argument("--requirement-id", required=True)
    criterion.add_argument("--statement", required=True)
    criterion.add_argument("--critical", action="store_true")

    architecture = subparsers.add_parser("record-architecture-decision")
    architecture.add_argument("--workspace-id", required=True)
    architecture.add_argument("--summary", required=True)
    architecture.add_argument("--rationale", required=True)
    architecture.add_argument("--tradeoff", action="append", default=[])

    guardrails = subparsers.add_parser("generate-guardrails")
    guardrails.add_argument("--workspace-id", required=True)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    service = OptionBService(Path(args.root))
    if args.command == "create-workspace":
        print(json.dumps(service.create_workspace(args.name, args.roles), indent=2))
    elif args.command == "capture-intake":
        print(
            json.dumps(
                service.capture_intake(
                    args.workspace_id,
                    {
                        "problem": args.problem,
                        "target_user": args.target_user,
                        "desired_outcome": args.desired_outcome,
                        "constraints": args.constraint,
                    },
                ),
                indent=2,
            )
        )
    elif args.command == "generate-prd":
        print(service.generate_prd(args.workspace_id))
    elif args.command == "approve-prd":
        print(json.dumps(service.approve_prd(args.workspace_id, args.reviewer), indent=2))
    elif args.command == "add-requirement":
        print(json.dumps(service.add_requirement(args.workspace_id, args.title, args.summary), indent=2))
    elif args.command == "add-acceptance-criterion":
        print(
            json.dumps(
                service.add_acceptance_criterion(
                    args.workspace_id,
                    args.requirement_id,
                    args.statement,
                    args.critical,
                ),
                indent=2,
            )
        )
    elif args.command == "record-architecture-decision":
        print(
            json.dumps(
                service.record_architecture_decision(
                    args.workspace_id,
                    args.summary,
                    args.rationale,
                    args.tradeoff,
                ),
                indent=2,
            )
        )
    elif args.command == "generate-guardrails":
        print(service.generate_guardrails_pack(args.workspace_id))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
