"""Student registration and consultation (US01)."""

from __future__ import annotations

from typing import List

from ..errors import (
    EMAIL_PATTERN,
    STUDENT_ID_PATTERN,
    DuplicateError,
    NotFoundError,
    ValidationError,
    require_text,
)
from ..models import Student
from ..repository import JsonRepository


class StudentService:
    """Create, read and search students."""

    def __init__(self, repository: JsonRepository) -> None:
        self.repository = repository

    # ------------------------------------------------------------------ helpers
    def _load(self) -> List[Student]:
        return [Student.from_dict(row) for row in self.repository.read()["students"]]

    def _save(self, students: List[Student]) -> None:
        data = self.repository.read()
        data["students"] = [student.to_dict() for student in students]
        self.repository.write(data)

    @staticmethod
    def _validate(student: Student) -> None:
        if not STUDENT_ID_PATTERN.match(student.student_id or ""):
            raise ValidationError(
                "Student id must follow the pattern S001 (letter S followed by at least 3 digits)."
            )
        require_text(student.first_name, "First name")
        require_text(student.last_name, "Last name")
        if not EMAIL_PATTERN.match(student.email or ""):
            raise ValidationError(f"Invalid e-mail address: {student.email!r}.")
        require_text(student.program, "Program")
        if not 1 <= int(student.academic_year) <= 5:
            raise ValidationError("Academic year must be between 1 and 5.")

    # ------------------------------------------------------------------- create
    def add_student(self, student: Student) -> Student:
        self._validate(student)
        students = self._load()
        if any(existing.student_id == student.student_id for existing in students):
            raise DuplicateError(f"Student id {student.student_id} already exists.")
        if any(existing.email.lower() == student.email.lower() for existing in students):
            raise DuplicateError(f"E-mail {student.email} is already used by another student.")
        students.append(student)
        self._save(students)
        return student

    # --------------------------------------------------------------------- read
    def get_student(self, student_id: str) -> Student:
        for student in self._load():
            if student.student_id == student_id:
                return student
        raise NotFoundError(f"No student found with id {student_id}.")

    def list_students(self) -> List[Student]:
        return sorted(self._load(), key=lambda s: s.student_id)
