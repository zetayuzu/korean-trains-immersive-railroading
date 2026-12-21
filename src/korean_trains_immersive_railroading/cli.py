"""Build and inspect Korean Trains Immersive Railroading."""

import argparse
from pathlib import Path

from .fleet import FAMILIES, select
from .pack import build, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="Show families and vehicle IDs")
    make = commands.add_parser("build", help="Build and validate an installable ZIP")
    make.add_argument("--font", type=Path, default=Path(".cache/KR.ttf"))
    make.add_argument("--out", type=Path, default=Path("dist"))
    check = commands.add_parser(
        "check", help="Check the complete archive or an explicit subset"
    )
    check.add_argument("archive", type=Path)
    for sub in (make, check):
        sub.add_argument(
            "--only", metavar="FAMILY_OR_ID", help="See 'list' for choices"
        )
    review = commands.add_parser(
        "review", help="Export a GLB per vehicle and fleet.json (studio extra)"
    )
    review.add_argument("archive", type=Path)
    review.add_argument("output", type=Path)
    yard = commands.add_parser(
        "yard", help="Print commands or camera positions in an isolated test world"
    )
    yard.add_argument("mode", choices=("views", "backdrop"))
    yard.add_argument(
        "--front",
        nargs=3,
        type=float,
        metavar=("X", "Y", "Z"),
        default=(0.5, -57.6317, 16),
    )
    args = parser.parse_args()
    if args.command == "list":
        for name, cars in FAMILIES.items():
            print(name, *(c.key for c in cars))
    elif args.command == "build":
        build(args.font, args.out, args.only)
    elif args.command == "check":
        validate(args.archive, select(args.only))
    elif args.command == "review":
        from importlib.util import find_spec

        if find_spec("trimesh") is None:
            parser.error(f"Use uv run --locked --extra studio {parser.prog} review …")
        from .review import export

        export(args.archive, args.output)
    elif args.command == "yard":
        from .yard import VIEWS, backdrop, camera

        if args.mode == "backdrop":
            print(*backdrop(), sep="\n")
        else:
            for view in VIEWS:
                print(view, *[round(v, 5) for v in camera(view, *args.front)])
