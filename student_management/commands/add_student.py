"""US01 - register a student."""

from __future__ import annotations

from ..models import Student
from ..repository import JsonRepository
from ..services.students import StudentService

NAME = "add-student"
HELP = "register a new student"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--id", required=True, help="student id, for example S001")
    parser.add_argument("--first-name", required=True)
    parser.add_argument("--last-name", required=True)
    parser.add_argument("--email", required=True, help="university e-mail address")
    parser.add_argument("--program", default="Software Engineering")
    parser.add_argument("--year", type=int, default=4, help="academic year (1 to 5)")
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = StudentService(JsonRepository(args.db))
    student = service.add_student(
        Student(
            student_id=args.id,
            first_name=args.first_name,
            last_name=args.last_name,
            email=args.email,
            program=args.program,
            academic_year=args.year,
        )
    )
    print(f"Student {student.student_id} ({student.full_name}) registered.")
