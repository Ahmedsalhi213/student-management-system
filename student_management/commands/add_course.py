"""US05 - create a course."""

from __future__ import annotations

from ..models import Course
from ..repository import JsonRepository
from ..services.courses import CourseService

NAME = "add-course"
HELP = "create a course"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.add_argument("--code", required=True, help="course code, for example GL301")
    parser.add_argument("--title", required=True)
    parser.add_argument("--credits", type=int, default=4)
    parser.add_argument("--teacher", default="")
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = CourseService(JsonRepository(args.db))
    course = service.add_course(
        Course(code=args.code, title=args.title, credits=args.credits, teacher=args.teacher)
    )
    print(f"Course {course.code} - {course.title} created ({course.credits} credits).")
