"""List every registered student."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.students import StudentService

NAME = "list-students"
HELP = "list every student"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = StudentService(JsonRepository(args.db))
    for student in service.list_students():
        print(
            f"{student.student_id}  {student.full_name:<28} "
            f"{student.email:<32} {student.program}"
        )
