"""Course management (US05)."""

from __future__ import annotations

from typing import List

from ..errors import COURSE_CODE_PATTERN, DuplicateError, NotFoundError, ValidationError, require_text
from ..models import Course
from ..repository import JsonRepository


class CourseService:
    """Create, update and list courses."""

    def __init__(self, repository: JsonRepository) -> None:
        self.repository = repository

    def _load(self) -> List[Course]:
        return [Course.from_dict(row) for row in self.repository.read()["courses"]]

    def _save(self, courses: List[Course]) -> None:
        data = self.repository.read()
        data["courses"] = [course.to_dict() for course in courses]
        self.repository.write(data)

    @staticmethod
    def _validate(course: Course) -> None:
        if not COURSE_CODE_PATTERN.match(course.code or ""):
            raise ValidationError(
                "Course code must look like GL301 (2 to 4 capital letters followed by 3 digits)."
            )
        require_text(course.title, "Course title")
        if not 1 <= int(course.credits) <= 10:
            raise ValidationError("Credits must be between 1 and 10.")

    def add_course(self, course: Course) -> Course:
        self._validate(course)
        courses = self._load()
        if any(existing.code == course.code for existing in courses):
            raise DuplicateError(f"Course code {course.code} already exists.")
        courses.append(course)
        self._save(courses)
        return course

    def update_course(self, code: str, **changes: object) -> Course:
        allowed = {"title", "credits", "teacher"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValidationError(f"Fields cannot be modified: {', '.join(sorted(unknown))}.")
        courses = self._load()
        target = next((c for c in courses if c.code == code), None)
        if target is None:
            raise NotFoundError(f"No course found with code {code}.")
        for field, value in changes.items():
            setattr(target, field, value)
        self._validate(target)
        self._save(courses)
        return target

    def get_course(self, code: str) -> Course:
        for course in self._load():
            if course.code == code:
                return course
        raise NotFoundError(f"No course found with code {code}.")

    def list_courses(self) -> List[Course]:
        return sorted(self._load(), key=lambda c: c.code)
