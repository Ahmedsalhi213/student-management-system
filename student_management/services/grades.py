"""Grade recording (US03)."""

from __future__ import annotations

from typing import Dict, List

from ..errors import MAX_SCORE, MIN_SCORE, NotFoundError, ValidationError
from ..models import Course, Student
from ..repository import JsonRepository


class GradeService:
    """Record marks for a student and a course."""

    def __init__(self, repository: JsonRepository) -> None:
        self.repository = repository

    def _students(self) -> List[Student]:
        return [Student.from_dict(row) for row in self.repository.read()["students"]]

    def _courses(self) -> List[Course]:
        return [Course.from_dict(row) for row in self.repository.read()["courses"]]

    def add_grade(self, student_id: str, course_code: str, score: float) -> Student:
        try:
            numeric = float(score)
        except (TypeError, ValueError):
            raise ValidationError(f"Score must be a number, got {score!r}.") from None
        if not MIN_SCORE <= numeric <= MAX_SCORE:
            raise ValidationError(
                f"Score must be between {MIN_SCORE:g} and {MAX_SCORE:g}, got {numeric:g}."
            )

        students = self._students()
        target = next((s for s in students if s.student_id == student_id), None)
        if target is None:
            raise NotFoundError(f"No student found with id {student_id}.")

        courses = self._courses()
        if not any(course.code == course_code for course in courses):
            raise NotFoundError(f"No course found with code {course_code}.")

        target.add_grade(course_code, numeric)

        data = self.repository.read()
        data["students"] = [student.to_dict() for student in students]
        self.repository.write(data)
        return target

    def get_report(self, student_id: str) -> Dict[str, object]:
        """Build the transcript of a student (course averages, general average)."""
        student = next((s for s in self._students() if s.student_id == student_id), None)
        if student is None:
            raise NotFoundError(f"No student found with id {student_id}.")

        titles = {course.code: course.title for course in self._courses()}
        rows = [
            {
                "course_code": code,
                "course_title": titles.get(code, "Unknown course"),
                "average": average,
            }
            for code, average in sorted(student.course_averages.items())
        ]
        return {
            "student": student,
            "rows": rows,
            "average": student.average,
            "admitted": student.is_admitted,
        }
