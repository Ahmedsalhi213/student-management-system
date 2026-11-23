"""Command line interface of the Student Management System.

Every command lives in its own module under ``student_management.commands``.
The modules are discovered automatically, so adding a feature never requires
touching this file.
"""

from __future__ import annotations

import argparse
import importlib
import pkgutil
import sys

from . import commands as commands_package
from .errors import DomainError


def load_command_modules() -> list:
    modules = []
    for info in pkgutil.iter_modules(commands_package.__path__):
        if info.name.startswith("_"):
            continue
        modules.append(importlib.import_module(f"{__package__}.commands.{info.name}"))
    return sorted(modules, key=lambda module: module.NAME)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sms",
        description="Student Management System - academic year 2026/2027",
    )
    parser.add_argument("--db", default="data/db.json", help="path of the JSON database")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for module in load_command_modules():
        module.register(subparsers)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        args.handler(args)
    except DomainError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
