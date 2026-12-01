"""List every course."""

from __future__ import annotations

from ..repository import JsonRepository
from ..services.courses import CourseService

NAME = "list-courses"
HELP = "list every course"


def register(subparsers) -> None:
    parser = subparsers.add_parser(NAME, help=HELP)
    parser.set_defaults(handler=run)


def run(args) -> None:
    service = CourseService(JsonRepository(args.db))
    for course in service.list_courses():
        print(f"{course.code:<8} {course.title:<38} {course.credits} credits  {course.teacher}")
