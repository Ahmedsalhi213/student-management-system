"""US02 - modify student information."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.students import StudentService

NAME = "update-student"
HELP = "modify student information"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--id", required=True, help="student id")
    parser.add_argument("--email")
    parser.add_argument("--program")
    parser.add_argument("--year", type=int, help="academic year (1 to 5)")
    parser.set_defaults(handler=run)


def run(args) -> None:
    changes = {}
    if args.email:
        changes["email"] = args.email
    if args.program:
        changes["program"] = args.program
    if args.year:
        changes["academic_year"] = args.year
    service = StudentService(JsonRepository(args.db))
    student = service.update_student(args.id, **changes)
    print(f"Student {student.student_id} updated: {student.email}, {student.program}.")
