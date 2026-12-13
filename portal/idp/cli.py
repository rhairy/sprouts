"""The `idp` command line: the front door to Sprouts.

Commands are grouped by the thing they act on:

    idp services list              list every service in the catalog
    idp service show <name>        show everything the catalog knows about one service
    idp catalog validate           check every catalog file and report problems

To add a command, write a `cmd_*` function that takes the parsed arguments and
returns an exit code (0 = success), then register it in `build_parser()`.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from idp.catalog import Catalog, find_catalog_dir, load_catalog, validate


def _load(args: argparse.Namespace) -> Catalog:
    catalog_dir = Path(args.catalog) if args.catalog else find_catalog_dir()
    return load_catalog(catalog_dir)


def cmd_services_list(args: argparse.Namespace) -> int:
    catalog = _load(args)
    if not catalog.services:
        print("The catalog is empty.")
        return 0
    rows = [("NAME", "OWNER", "LIFECYCLE", "ENVIRONMENTS")]
    for s in sorted(catalog.services, key=lambda s: s.name):
        rows.append((s.name, s.owner, s.lifecycle, ", ".join(s.environments) or "-"))
    _print_table(rows)
    return 0


def cmd_service_show(args: argparse.Namespace) -> int:
    catalog = _load(args)
    service = catalog.get(args.name)
    if service is None:
        print(f"No service named {args.name!r}. Try `idp services list`.", file=sys.stderr)
        return 1
    used_by = sorted(s.name for s in catalog.services if service.name in s.depends_on)
    fields = [
        ("Name", service.name),
        ("Description", service.description),
        ("Owner", service.owner),
        ("Lifecycle", service.lifecycle),
        ("Tags", ", ".join(service.tags)),
        ("Repo", service.repo),
        ("Template", service.template),
        ("Environments", ", ".join(service.environments)),
        ("Depends on", ", ".join(service.depends_on)),
        ("Used by", ", ".join(used_by)),
        *((f"Link: {k}", v) for k, v in service.links.items()),
        ("Catalog file", os.path.relpath(service.source) if service.source else ""),
    ]
    width = max(len(label) for label, _ in fields)
    for label, value in fields:
        print(f"{label + ':':<{width + 1}} {value or '-'}")
    return 0


def cmd_catalog_validate(args: argparse.Namespace) -> int:
    catalog = _load(args)
    problems = validate(catalog)
    for problem in problems:
        print(f"  ✗ {problem}")
    if problems:
        print(f"{len(problems)} problem(s) in the catalog.")
        return 1
    print(f"Catalog OK: {len(catalog.services)} service(s), no problems.")
    return 0


def _print_table(rows: list[tuple[str, ...]]) -> None:
    widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))]
    for row in rows:
        print("  ".join(cell.ljust(w) for cell, w in zip(row, widths)).rstrip())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="idp", description="Sprouts, a small local developer platform.")
    parser.add_argument("--catalog", help="path to the catalog folder (default: find catalog/ from here upward)")
    groups = parser.add_subparsers(dest="group", required=True, metavar="<command>")

    services = groups.add_parser("services", help="work with all services").add_subparsers(dest="action", required=True)
    services.add_parser("list", help="list every service").set_defaults(func=cmd_services_list)

    service = groups.add_parser("service", help="work with one service").add_subparsers(dest="action", required=True)
    show = service.add_parser("show", help="show one service's details")
    show.add_argument("name")
    show.set_defaults(func=cmd_service_show)

    catalog = groups.add_parser("catalog", help="work with the catalog itself").add_subparsers(dest="action", required=True)
    catalog.add_parser("validate", help="check catalog files for problems").set_defaults(func=cmd_catalog_validate)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as err:
        print(err, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
