"""US03 - record a mark."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.grades import GradeService

NAME = "add-grade"
HELP = "record a mark for a student"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--student", required=True, help="student id")
    parser.add_argument("--course", required=True, help="course code")
    parser.add_argument("--score", required=True, type=float, help="mark out of 20")
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = GradeService(JsonRepository(args.db))
    student = service.add_grade(args.student, args.course, args.score)
    print(
        f"Mark {args.score:g}/20 recorded for {student.full_name} "
        f"in {args.course}. New average: {student.average:.2f}/20."
    )
