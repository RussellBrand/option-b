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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
