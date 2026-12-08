"""US04 - display the transcript of a student."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.grades import GradeService

NAME = "report"
HELP = "show the transcript of a student"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--student", required=True, help="student id")
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = GradeService(JsonRepository(args.db))
    report = service.get_report(args.student)
    student = report["student"]

    print(f"Transcript - {student.student_id} {student.full_name}")
    print("-" * 58)
    if not report["rows"]:
        print("No grade recorded yet.")
    for row in report["rows"]:
        print(f"{row['course_code']:<8} {row['course_title']:<34} {row['average']:>6.2f}/20")
    print("-" * 58)
    status = "ADMITTED" if report["admitted"] else "NOT ADMITTED"
    print(f"General average: {report['average']:.2f}/20   -> {status}")
