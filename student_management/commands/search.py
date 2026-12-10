"""US06 - search a student."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.students import StudentService

NAME = "search"
HELP = "search a student by id, name, e-mail or program"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("term", help="text to look for")
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = StudentService(JsonRepository(args.db))
    results = service.search(args.term)
    print(f"{len(results)} result(s) for {args.term!r}:")
    for student in results:
        print(
            f"{student.student_id}  {student.full_name:<28} "
            f"{student.email:<32} {student.program}"
        )
